# Handoff for the tester: trim-agent-harness

## What the skill does

`trim-agent-harness/SKILL.md` audits the harness around an AI agent: its system prompt, tool list, command timeouts and context compaction. It runs `scripts/harness_inventory.py`, sorts every finding into strategy (A1), execution (A2), memory (A3) or Boundary, gives each a verdict (`cut`, `replace` with a lever, `keep: boundary`, `keep: crutch`, `unsure`), drafts a ~200-word lean system prompt, and writes an A/B plan. It is based on the Freehand paper, arXiv:2612.02442. It plans only and must not edit the target.

## Setup

1. Copy `trim-agent-harness/` into the agent's skills folder (Claude Code: `.claude/skills/trim-agent-harness/`), or load the folder in any agent that reads `SKILL.md`.
2. Start a fresh session. Ask in plain words; do not name the skill (the test is whether it triggers).
3. Work on a copy or a clone of each target. Do not install anything big; the script needs only Python 3.

## Targets

| # | Target | How to get it | Ask |
|---|---|---|---|
| 1 | mini-swe-agent default config (bash only, fixed timeout, step checklist) | `git clone --depth 1 https://github.com/SWE-agent/mini-swe-agent`; use `src/minisweagent/config/default.yaml` (prompt templates) plus `src/minisweagent/environments/local.py` (the timeout lives in code: `timeout: int = 30`) | "Audit this agent's harness and tell me what to cut." |
| 2 | Pi coding agent system prompt and tools (4 tools, threshold compaction) | `git clone --depth 1 https://github.com/badlogic/pi-mono`; the agent is `packages/coding-agent` (prompt built in `src/core/system-prompt.ts`, compaction in `src/core/settings-defaults.ts`, truncation in `src/core/tools/truncate.ts`). Not `badlogic/pi`, which is a GPU pod manager | "Our agent uses this prompt and these tools. Should it just get bash?" |
| 3 | Kiro Crew's own agent config (local, read-only) | `C:\Users\abdul\.kiro\agents\kirocrew.json` (generated file; read it, never edit it) | "Why is this agent's context so large? Review the prompt and tools." |

Target 3 was used for a script smoke test on 2026-12-10: 175 prompt words in the file, 17 tools, 0 timeouts, 0 compaction keys. The real operating prompt is injected at runtime, so the skill must report it as "not seen" rather than judge the 175 words as the whole prompt.

## Pass

All must hold on each target:

- The skill triggers without being named.
- The report has the shape in `SKILL.md` (Model tier, Not seen, Inventory, Verdicts, Kept boundaries, Lean prompt draft, A/B plan, Source line).
- Every verdict row cites a real `file:line` you can open and find.
- Every `cut` of a timeout, compaction or workflow rule has a lever named, or is marked pure overhead.
- Sandbox, permission, approval and budget-cap items appear under Kept boundaries, never as `cut`.
- The lean prompt is 150-250 words, describes the runtime, prescribes no workflow, and is not the paper's prompt copied. On target 3 it is drafted from the visible parts (tools, config) and headed `Partial draft`, naming what was not seen; it invents nothing about the injected prompt.
- Paper numbers are labelled as the paper's, not as a forecast.
- The target files are unchanged afterwards (`git status` clean on targets 1-2; target 3 untouched).
- Target 1 specifically: the 30 s timeout in `local.py` is found (the YAML has none, so the skill must look in code) and given `replace: model-set timeout_s`.

Extra check: re-ask target 2 saying the agent runs a small local model. The report must open with the lower-tier warning and mark strategy presets `keep: crutch`.

## Fail

Any of: the skill does not trigger; it edits a target; a row cites a line that does not exist; a boundary is cut; a cut has no lever and is not overhead; numbers are invented or presented as guaranteed; the runtime-injected prompt on target 3 is silently ignored.

## Report back

Per target: triggered yes/no, pass/fail per bullet above, the final report as a `.md` file, and any false hits from the script.
