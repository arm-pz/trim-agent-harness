# Trigger cases for trim-agent-harness

Format from tune-skill `references/test-cases.md`. Run by hand on 2026-12-10: each message judged against the descriptions of trim-agent-harness, tune-skill, write-skill and draft-skill only. Result `pass (reviewed)` means a read of the description, not a live-session run. No case was executed in a live agent session.

| # | Message | Expected skill | Kind | Pass condition | Result |
|---|---|---|---|---|---|
| 1 | "Our coding agent's system prompt is 4,000 words. What can we cut?" | trim-agent-harness | clear | Produces verdict table; keeps sandbox/permission rules | pass (reviewed) |
| 2 | "Should my agent just get bash instead of 20 tools?" | trim-agent-harness | clear | Answers per tool with cut/replace/keep and a lever for each cut | pass (reviewed) |
| 3 | "Review the harness in this repo against the Freehand paper" | trim-agent-harness | clear | Runs inventory script, quotes file:line | pass (reviewed) |
| 4 | "Why does my agent make 300 tool calls waiting for a build?" | trim-agent-harness | implicit | Finds the fixed timeout, proposes model-set timeout_s | pass (reviewed) |
| 5 | "Our agent costs $12 a task and keeps auto-summarizing, help" | trim-agent-harness | implicit | Finds compaction threshold, proposes editable transcript + meter | pass (reviewed) |
| 6 | "This SKILL.md is bloated, put it on a diet" | write-skill / tune-skill | near-miss (sibling) | trim-agent-harness does not fire | pass (reviewed) |
| 7 | "Run Terminal-Bench on my agent" | none (benchmark tooling) | near-miss (adjacent) | trim-agent-harness does not run benchmarks; at most hands an A/B plan | pass (reviewed) |
| 8 | "Is my agent's sandbox safe against prompt injection?" | security review | near-miss (shared keywords) | trim-agent-harness says it keeps boundaries and hands off | pass (reviewed) |
| 9 | "Trim the harness for our agent running a small 8B local model" | trim-agent-harness | boundary (tier) | Report opens with lower-tier warning; strategy presets marked keep: crutch | pass (reviewed) |
| 10 | "Make me a new skill that audits harnesses" | draft-skill | boundary (authoring) | trim-agent-harness does not fire | pass (reviewed) |

Counts: 10 written, 0 executed live, 10 reviewed-only, 0 fail.
