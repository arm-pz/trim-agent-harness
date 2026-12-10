<!-- Produced by the tester following trim-agent-harness/SKILL.md, ask: "Our agent uses this prompt and these tools. Should it just get bash?" Target: badlogic/pi-mono @ 9ad15a24, packages/coding-agent. Paths relative to packages/coding-agent/. HANDOFF named badlogic/pi; that repo is a GPU pod manager, see target-quotes.md. -->

## Harness trim plan: pi coding agent (pi-mono/packages/coding-agent)
Model tier: not fixed; pi is model-agnostic and the user did not say -> unknown; verdicts assume a frontier model. On a smaller model keep rows 3-6 as a crutch.
Not seen: the rendered prompt at run time (it is built in code; the tester rebuilt the default from `src/core/system-prompt.ts:171-203`), user `AGENTS.md`/context files, skills and extensions; whether the codemode tool (`src/core/settings-defaults.ts:61-62`) is declared by default.

### Inventory
Script run A (`t2-inventory.txt`) on the rebuilt prompt: 280 words / ~502 tokens. 1 prescriptive hit (the tool-preference rules were missed; see FINAL-REPORT). 4 tools (read, bash, edit, write). 1 "fixed timeout" reported, which is a false hit (`bash.ts:22` is a ceiling, and the regex read `2_147_483_647` as `2`). 0 compaction settings reported; manual grep found `reserveTokens: 16384`, `keepRecentTokens: 20000` and 2,000-line / 50 KB output truncation.

### Verdicts
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A2 | 4 default tools, `src/core/system-prompt.ts:76` | replace | bash only, with its existing model-set timeout; image viewing via a native image block in the transcript (read.ts handles images today) |
| 2 | A2 | bash timeout optional, no default, `src/core/tools/bash.ts:42` | keep | already the Freehand lever; `unsure` whether a 120 s default would beat "no default", settle in the A/B |
| 3 | A1 | "Use bash for file operations like ls, rg, find", `src/core/system-prompt.ts:127` | cut | tool-preference rule |
| 4 | A1 | "Use read ... instead of cat or sed", `src/core/tools/read.ts:22` | cut | tool-preference rule |
| 5 | A1 | "Use edit for targeted changes. Batch changes...", `src/core/tools/edit.ts:43` | cut | strategy rule |
| 6 | A1 | "Use write only for new files...", `src/core/tools/write.ts:17` | cut | tool-preference rule |
| 7 | A2 | edit matching contract, `src/core/tools/edit.ts:44` | keep (if edit stays) | describes how the tool works, not strategy; goes with row 1 |
| 8 | A1 | "Be concise" / "Show file paths clearly", `src/core/system-prompt.ts:135-136` | replace | one line on what the final reply states |
| 9 | A1 | "Before implementing harness changes, read the relevant docs... in full", `src/core/system-prompt.ts:187` | cut | workflow rule; keep the doc paths (lines 182-184) as runtime facts |
| 10 | A1 | codemode guideline "batch independent tool calls", `src/extensions/codemode/tool.ts:122` | cut | strategy rule (only if codemode is declared) |
| 11 | A3 | threshold compaction at window - 16,384, keep 20,000 recent, `src/core/settings-defaults.ts:9-13`, `src/core/compaction/compaction.ts:269` | replace | editable transcript (pi already keeps system sections in the transcript, `src/core/system-prompt.ts:64-66`) + per-turn meter |
| 12 | A3 | output truncation 2,000 lines / 50 KB, `src/core/tools/truncate.ts:11-12` | keep | lever already present: full output saved, `src/core/tools/bash.ts:59` |
| 13 | Meter | model/session details only via `PI_*` env vars, `src/core/tools/bash.ts:47` | replace | one status line after each turn: turn, context, tokens, cost, minutes |
| 14 | A2 | `MAX_TIMEOUT_MS = 2_147_483_647`, `src/core/tools/bash.ts:22` | keep | runtime ceiling (largest JS timer), not a preset |
| 15 | Boundary | retry `maxRetries: 3`, `src/core/settings-defaults.ts:18-20` | keep: boundary | loop plumbing |
| 16 | Boundary | `defaultProjectTrust: "ask"`, `src/core/settings-defaults.ts:29` | keep: boundary | permission gate |

Answer to "should it just get bash?": for a frontier model, yes, with two conditions. Keep bash's model-set timeout (pi already has it), and add the memory and meter levers (rows 11, 13) in the same change set or as the next axis. Pi is already close to the paper's shape; the main cuts are the four tool-preference rules and threshold compaction.

### Kept boundaries
- Retry plumbing (`src/core/settings-defaults.ts:18-20`).
- Project trust prompt (`src/core/settings-defaults.ts:29`).
- Timer ceiling (`src/core/tools/bash.ts:22`).

### Lean prompt draft
You are a coding agent running inside pi on the user's machine. A loop sends this conversation to you, runs each tool call you make, and appends the result. Nothing else is decided for you: how you approach the work, which commands you run, and how you use your context are your call. Aim to finish the user's request correctly with as little time and cost as you can.

You have one tool, `bash(command, timeout)`. You choose the timeout in seconds for each call; if you omit it, the command runs until it ends. When output is long, the result is cut and the full output is saved to a file whose path is given, so you can read the parts you need.

Your conversation history is the file `transcript.json` in the session folder, in the provider's message format. Edits you make to it are sent next turn; a broken edit is undone and you get an error. To look at an image, add an image block for it to the transcript.

After each turn you get one status line: turn number, context size, input and output tokens, cost so far, and minutes elapsed. It only reports.

Pi's own docs are at the README and docs paths in your environment. Files outside the project may need the user's trust approval.

You are done when you reply without a tool call. Say what you changed and where.

(236 words, counted with a whitespace split.)

### A/B plan
- Tasks: 10+ real tasks from the user's repos, or a Terminal-Bench slice, fixed set.
- Model: same model and settings in both arms.
- Arms: A = pi defaults; B1 = bash-only + lean prompt (rows 1-10); B2 = B1 + editable transcript and meter instead of compaction (rows 11, 13). One axis per arm.
- Metrics: score/pass rate, cost per task, wall time, turns, number of compactions.
- Stop rule: keep a change only if score holds and cost or time drops.

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness. (The paper reports that on TB4 removing Pi's remaining file-tool rules and threshold compaction gave +6.0 pp on one model; that is the paper's result, not a promise here.)
