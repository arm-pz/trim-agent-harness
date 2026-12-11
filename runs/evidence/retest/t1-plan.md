<!-- Retest 2026-12-11 by mate following trim-agent-harness/SKILL.md @ bcc2fce. Ask: "Audit this agent's harness and tell me what to cut." Target: mini-swe-agent @ 04d809ce, raw files. Paths relative to src/minisweagent/. Every cited line re-read in this run (see line-checks.txt). -->

## Harness trim plan: mini-swe-agent (default.yaml + LocalEnvironment)
Model tier: not in the config (chosen at run time) -> unknown; verdicts assume a frontier model. On a lower-tier model keep rows 3-6 as `keep: crutch`.
Not seen: the model name and any `-c` override configs; docker/singularity envs read only for their `timeout` line.

### Inventory
Script run B (`t1-inventory.txt`): 438 prompt words / ~744 tokens from `system_template` (80) + `instance_template` (358); `observation_template` and `format_error_template` (under `model:`) are not read. 6 prescriptive sentences, cited block-relative (`#instance_template:12` = file line 30). Tools: 0 (bash is parsed from text). Timeouts: 1, `environments/local.py:16: timeout: int = 30` (script found it). Compaction: 1, `config/default.yaml:119: length < 10000` (script found it). Manual grep still needed for `docker.py:26` and 4 other envs (same 30 s) and the budget caps.

### Verdicts
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A2 | 30 s fixed timeout, `environments/local.py:16` | replace | model-set `timeout_s` per call; `execute()` already takes `timeout` (`local.py:24`) but the agent never passes it (`agents/default.py:156`) |
| 2 | A2 | same 30 s, `environments/docker.py:26` | replace | model-set `timeout_s` |
| 3 | A1 | 6-step "Recommended Workflow", `config/default.yaml:23-32` | replace | descriptive runtime prompt (draft below) |
| 4 | A1 | "Useful command examples", `config/default.yaml:58-103` | cut | tool-usage examples; overhead for a frontier model |
| 5 | A1 | macOS `sed -i ''` note, `config/default.yaml:72-76` | cut | OS already given at `config/default.yaml:43` |
| 6 | A1 | duplicate one-action rules, `config/default.yaml:37-38` | cut | repeats `config/default.yaml:5` |
| 7 | A2 | one bash block + THOUGHT parsed from text, `config/default.yaml:5-6` | replace | native `bash(command, timeout_s?)` tool call |
| 8 | A2 | finish by echo sentinel, `config/default.yaml:32` | replace | "a reply with no tool call ends the task" |
| 9 | A1 | fresh subshell per action, `config/default.yaml:39` | keep | runtime fact; kept in the lean prompt |
| 10 | A3 | output cut at 10,000 chars, head/tail 5,000, `config/default.yaml:119-139` | replace | full output saved to a file; status line shows context size |
| 11 | A1 | advice in truncation warning, `config/default.yaml:125-129` | cut | strategy advice; lever is row 10 |
| 12 | A3 | append-only history, `agents/default.py:71` | replace | editable `transcript.json` + per-turn meter |
| 13 | Boundary | format-error retry, `config/default.yaml:144` | keep: boundary | loop plumbing |
| 14 | Boundary | `step_limit: 0`, `cost_limit: 0.`, `config/default.yaml:104-105`; checked `agents/default.py:132` | keep: boundary | budget caps; 0 turns them off here (class default $3.0, `agents/default.py:28`) |

### Kept boundaries
- Format-error retry (`config/default.yaml:144`).
- Step and cost caps (`config/default.yaml:104-105`, `agents/default.py:28,132`); off (0) in this config.
- Command env (`config/default.yaml:107-112`), runtime setup.

### Lean prompt draft
You are a software agent working on one task in a Linux shell. A loop sends this conversation to you, runs each tool call you make, and appends the result. Nothing else is decided for you. How you approach the task, what you run, and how you use your context are your choice. The goal is to finish the task correctly with as little time and cost as you can.

You have one tool: `bash(command, timeout_s)`. Each call runs in a fresh subshell, so `cd` and exported variables do not carry over; chain them in one command or write them to a file. You set each call's timeout in seconds, from 1 to 86,400; if you leave it out it is 120. Long output is saved to a file and the path is returned, so you can read just the parts you need.

The conversation so far is stored in `transcript.json` in the working directory, in the model provider's message format. If you edit it, your edited version is what gets sent next turn. A malformed edit is undone and you get an error.

After each turn you get one status line: turn number, context size, input and output tokens so far, cost so far, and minutes elapsed. It is information only.

The task ends when you reply without a tool call. In that reply, say what you changed and in which files. The host enforces a cost and step budget; when it is reached, the run stops.

(Same draft as the first run; 248 words by whitespace split.)

### A/B plan
- Tasks: 10+ SWE-bench Verified instances or the user's own issues, same set both arms.
- Model: same frontier model, same temperature.
- Arms: A = default.yaml + 30 s; B = trimmed. For causes: B1 timeout only (rows 1-2), B2 prompt only (rows 3-9), B3 memory only (rows 10-12).
- Metrics: pass rate, cost per task, wall time, turns, timed-out commands.
- Stop rule: keep a change only if pass rate holds over 2+ rounds and cost or time drops.

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness.
