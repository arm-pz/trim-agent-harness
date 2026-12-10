<!-- Produced by the tester following trim-agent-harness/SKILL.md, ask: "Audit this agent's harness and tell me what to cut." Target: mini-swe-agent @ 04d809ce. Paths are relative to src/minisweagent/. -->

## Harness trim plan: mini-swe-agent (default.yaml + LocalEnvironment)
Model tier: not stated in the config (model is chosen at run time) -> unknown; verdicts below assume a frontier model. On a lower-tier model keep the workflow block as a crutch.
Not seen: the model name and any `-c` override configs used in practice; the docker/singularity envs were only grepped (same `timeout: int = 30`).

### Inventory
Script run B (`t1-inventory.txt`): 770 words / ~1,457 tokens for the whole YAML (includes observation and format-error templates; the system+instance templates alone are about 600 words). 8 prescriptive hits, 6 are output-format rules. Tools: 0 reported (bash is parsed from text, no schema). Timeouts: 0 reported; manual grep found `environments/local.py:16: timeout: int = 30`. Compaction: 0 reported; manual read found 10,000-char output truncation at `config/default.yaml:119`.

### Verdicts
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A2 | 30 s fixed timeout, `environments/local.py:16` | replace | model-set `timeout_s` per call (default 120, 1-86,400); `execute()` already takes `timeout` at `local.py:24` |
| 2 | A2 | same 30 s default, `environments/docker.py:26` | replace | model-set `timeout_s` |
| 3 | A1 | 6-step "Recommended Workflow", `config/default.yaml:23-32` | replace | descriptive runtime prompt (draft below) |
| 4 | A1 | "Useful command examples" (heredoc, sed, nl), `config/default.yaml:58-103` | cut | tool-preference examples; pure overhead for a frontier model |
| 5 | A1 | macOS `sed -i ''` note, `config/default.yaml:72-76` | cut | OS already stated by `config/default.yaml:43` |
| 6 | A1 | duplicate one-action rules, `config/default.yaml:37-38` | cut | duplicates `config/default.yaml:5` |
| 7 | A2 | text-parsed one bash block + THOUGHT, `config/default.yaml:5-7` | replace | native `bash(command, timeout_s?)` tool call; THOUGHT is the model's call |
| 8 | A2 | finish by `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`, `config/default.yaml:32` | replace | "reply with no tool call ends the task" |
| 9 | A1 | subshell not persistent, `config/default.yaml:39` | keep | runtime fact; carry into lean prompt |
| 10 | A3 | output cut at 10,000 chars, head/tail 5,000, `config/default.yaml:119-139` | replace | save full output to a file the model can read; status line shows context size |
| 11 | A1 | advice inside the truncation warning, `config/default.yaml:125-129` | cut | strategy advice; lever is row 10 |
| 12 | A3 | append-only history, `agents/default.py:71` | replace | editable `transcript.json` + per-turn meter (turn, context, tokens, cost, minutes) |
| 13 | Boundary | format-error retry, `config/default.yaml:144` | keep: boundary | loop plumbing |
| 14 | Boundary | `step_limit: 0`, `cost_limit: 0.`, `config/default.yaml:104-105`; checked at `agents/default.py:132` | keep: boundary | budget caps; note 0 disables them here (class default is $3.0 at `agents/default.py:28`). Set real caps. |

### Kept boundaries
- Format-error retry (`config/default.yaml:144`).
- Step and cost caps (`config/default.yaml:104-105`, `agents/default.py:28,132`). They are off (0) in this config; the host should set them.
- The env passed to commands (`config/default.yaml:107-112`) is runtime setup, left as is.

### Lean prompt draft
You are a software agent working on one task in a Linux shell. A loop sends this conversation to you, runs each tool call you make, and appends the result. Nothing else is decided for you. How you approach the task, what you run, and how you use your context are your choice. The goal is to finish the task correctly with as little time and cost as you can.

You have one tool: `bash(command, timeout_s)`. Each call runs in a fresh subshell, so `cd` and exported variables do not carry over; chain them in one command or write them to a file. You set each call's timeout in seconds, from 1 to 86,400; if you leave it out it is 120. Long output is saved to a file and the path is returned, so you can read just the parts you need.

The conversation so far is stored in `transcript.json` in the working directory, in the model provider's message format. If you edit it, your edited version is what gets sent next turn. A malformed edit is undone and you get an error.

After each turn you get one status line: turn number, context size, input and output tokens so far, cost so far, and minutes elapsed. It is information only.

The task ends when you reply without a tool call. In that reply, say what you changed and in which files. The host enforces a cost and step budget; when it is reached, the run stops.

(248 words, counted with a whitespace split.)

### A/B plan
- Tasks: 10+ SWE-bench Verified instances or the user's own issues, same set for both arms.
- Model: the same frontier model, same temperature.
- Arms: A = default.yaml + 30 s timeout; B = trimmed. For causes, run three extra arms, one axis each: B1 timeout only (rows 1-2), B2 prompt only (rows 3-9), B3 memory only (rows 10-12).
- Metrics: pass rate, cost per task, wall time, turns, count of timed-out commands.
- Stop rule: keep a change only if pass rate holds (within run-to-run noise over 2+ rounds) and cost or time drops.

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness. (The paper reports mini-swe-agent trailing Freehand by 3.5 pp at ~30% higher cost, and one 30 s cutoff turning a wait into 334 polling calls; both are the paper's own benchmark results.)
