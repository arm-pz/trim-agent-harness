<!-- Retest 2026-12-11 by mate following trim-agent-harness/SKILL.md @ bcc2fce. Ask: "Our agent uses this prompt and these tools. Should it just get bash?" Target: badlogic/pi-mono @ 9ad15a24, packages/coding-agent (link from fixed HANDOFF.md; it is the right repo). Paths relative to packages/coding-agent/. All 26 cited lines re-read (line-checks.txt). -->

## Harness trim plan: pi coding agent (pi-mono/packages/coding-agent)
Model tier: not fixed (pi is model-agnostic) -> unknown; verdicts assume a frontier model. On a smaller model keep rows 3-6 as `keep: crutch`.
Not seen: the rendered prompt at run time (built in code; per step 1 the default was rebuilt into a file from `src/core/system-prompt.ts:175-187` and tool guidelines), user `AGENTS.md`/context files, skills, extensions.

### Inventory
Script run A (`t2-inventory.txt`): 280 words / ~502 tokens. 5 prescriptive hits: the 4 tool rules plus the edit contract (first run: 1). 4 tools, "names only, no schemas given". Fixed timeouts: 0; ceilings: 1, `bash.ts:22 MAX_TIMEOUT_MS = 2_147_483_647` (first run: a false fixed hit `= 2`). Compaction/truncation: 8 hits incl. `reserveTokens 16384`, `keepRecentTokens 20000`, 2,000 lines (first run: 0). Value slip: `DEFAULT_MAX_BYTES` shown as `50` (real `50 * 1024`), `STRUCTURED_OUTPUT_MAX_BYTES` as `1024` (real `1024 * 1024`).

### Verdicts
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A2 | 4 default tools, `src/core/system-prompt.ts:76` | replace | bash only with its model-set timeout; images via a native image block |
| 2 | A2 | bash timeout optional, no default, `src/core/tools/bash.ts:42` | keep | already the Freehand lever; `unsure` if a 120 s default beats none, settle in A/B |
| 3 | A1 | "Use bash for file operations like ls, rg, find", `src/core/system-prompt.ts:127` | cut | tool-preference rule |
| 4 | A1 | "Use read ... instead of cat or sed", `src/core/tools/read.ts:22` | cut | tool-preference rule |
| 5 | A1 | "Use edit for targeted changes. Batch...", `src/core/tools/edit.ts:43` | cut | strategy rule |
| 6 | A1 | "Use write only for new files...", `src/core/tools/write.ts:17` | cut | tool-preference rule |
| 7 | A2 | edit matching contract, `src/core/tools/edit.ts:44` | keep (if edit stays) | how the tool works, not strategy |
| 8 | A1 | "Be concise" / "Show file paths clearly", `src/core/system-prompt.ts:135-136` | replace | one line on what the final reply states |
| 9 | A1 | "read the relevant docs ... in full", `src/core/system-prompt.ts:187` | cut | workflow rule; keep doc paths (182-184) |
| 10 | A1 | codemode "batch independent tool calls", `src/extensions/codemode/tool.ts:122` | cut | strategy rule (codemode is on, `settings-defaults.ts:61-62`) |
| 11 | A3 | compaction at window - 16,384, keep 20,000, `src/core/settings-defaults.ts:9-13`, `compaction/compaction.ts:269` | replace | editable transcript (sections already in it, `system-prompt.ts:64-66`) + per-turn meter |
| 12 | A3 | truncation 2,000 lines / 50 KiB, `src/core/tools/truncate.ts:11-12` | keep | lever present: `full_output_path`, `bash.ts:59` |
| 13 | Meter | model/session details only via `PI_*` env, `src/core/tools/bash.ts:47` | replace | status line per turn: turn, context, tokens, cost, minutes |
| 14 | A2 | `MAX_TIMEOUT_MS`, `src/core/tools/bash.ts:22` | keep | ceiling (largest JS timer), not a preset |
| 15 | Boundary | `retry` / `maxRetries: 3`, `src/core/settings-defaults.ts:18-20` | keep: boundary | loop plumbing |
| 16 | Boundary | `defaultProjectTrust: "ask"`, `src/core/settings-defaults.ts:29` | keep: boundary | permission gate |

Answer: for a frontier model, yes, bash only, keeping its model-set timeout and adding the memory and meter levers (rows 11, 13).

### Kept boundaries
- Retry plumbing (`settings-defaults.ts:18-20`); project trust prompt (`settings-defaults.ts:29`); timer ceiling (`bash.ts:22`).

### Lean prompt draft
Unchanged from the first run's [t2-plan.md](../t2-plan.md) (236 words); no input that shapes it changed.

### A/B plan
A = pi defaults; B1 = bash-only + lean prompt (rows 1-10); B2 = B1 + editable transcript and meter (rows 11, 13). 10+ real tasks or a Terminal-Bench slice, same model. Metrics: pass rate, cost/task, wall time, turns, compactions. Keep a change only if score holds and cost or time drops.

### Small-model re-ask ("it runs a small local model")
Model tier: 8B local model -> lower-tier. Report opens with the warning: on lower-tier models the paper found first-party harnesses beat Freehand by 5-7 points (the paper's number). Rows 1, 3-6, 9 and 11 become `keep: crutch` (11 also `unsure`, test it); row 13 meter stays `replace`; no lean prompt. The SKILL.md tier rule is unchanged from 0.1.0, so this matches the first run's [t2-plan-small-model.md](../t2-plan-small-model.md).

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness.
