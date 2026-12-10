<!-- Produced by the tester following trim-agent-harness/SKILL.md, ask: "Why is this agent's context so large? Review the prompt and tools." Target: C:\Users\abdul\.kiro\agents\kirocrew.json (read only; sha256 unchanged, see targets-unchanged.txt). -->

## Harness trim plan: Kiro Crew `kirocrew` agent
Model tier: `"model": "auto"` (`kirocrew.json:4`) -> mixed; the router may pick a frontier or a smaller model per request. Trim only what is safe on both, and run the A/B per model.
Not seen: **the real operating prompt.** The 175-word `prompt` (`kirocrew.json:77`) is a pointer: it says the instructions arrive at run time in an `[AGENT SYSTEM PROMPT]` block inside the first user turn. That block, the session context (memory, lessons, skills index, critical rules) and the steering files matched by `kirocrew.json:66` are injected by the gateway and are not in this file. Also not seen: the tool schemas behind the five `@server` entries, and the harness's own compaction policy (the pointer prompt says the block "is sent again after a context compaction", so compaction exists in the runtime).

### Inventory
Script (`t3-inventory.txt`): 175 prompt words / ~256 tokens on disk, 0 prescriptive hits. 17 tool entries; the script's "schema size ~59 tokens" is the size of the name list, not of schemas. 5 of the 17 are whole MCP servers, each with many tools. 0 timeouts, 0 compaction keys in the file.

Answer to "why is the context so large?": the file is not where it comes from. The size is in the runtime-injected block and in the MCP tool schemas, neither of which this file shows. Measure those first (see A/B plan step 0).

### Verdicts
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A1 | 175-word pointer prompt, `kirocrew.json:77` | unsure | the judged prompt is the injected block; get its text and re-run the inventory on it |
| 2 | A1 | steering files injected, `kirocrew.json:66` | unsure | count words of `.kiro/steering/**/*.md` in the active project |
| 3 | A2 | 5 whole MCP servers in `tools`, `kirocrew.json:18-22` | unsure | count their schemas; `tool_search` (`kirocrew.json:17`) already defers some, measure how many load per turn |
| 4 | A2 | `@kirocrew-computer` in `tools`, `kirocrew.json:20`, but no such server in `mcpServers` (`kirocrew.json:78-119`) | cut | dead entry, pure overhead (may be intentional when Computer Use is off; confirm) |
| 5 | A2 | `fs_read`, `fs_write`, `grep`, `glob`, `code` beside `execute_bash`, `kirocrew.json:6-11` | replace | bash with model-set timeout covers them; keep `code` only if its LSP features are used (`unsure`) |
| 6 | A2 | `web_fetch`, `web_search`, `introspect`, `session`, `report`, `kirocrew.json:12-16` | keep | capabilities bash cannot reach with the same permissions; `unsure` for `introspect` |
| 7 | A3 | compaction policy not in this file | unsure | find where kiro-cli sets it; then compare with editable transcript + meter |

### Kept boundaries
- `allowedTools` (`kirocrew.json:24-64`) and `permissions.rules` (`kirocrew.json:120-171`): approval and permission gates.
- `hooks.postToolUse` audit log on `execute_bash` (`kirocrew.json:69-76`): audit trail.
- `includeMcpJson: false` (`kirocrew.json:68`): limits which servers load.

### Lean prompt draft
Not drafted. The prompt that would be replaced is runtime-injected and was not seen on disk; drafting a replacement for text not read would be guessing. Re-run this step on the injected block.

### A/B plan
0. Measure: dump one session's first request (system + first user turn + tool list) and count tokens per part: injected block, session context, skills index, tool schemas.
1. Tasks: 10+ real Kiro Crew tasks (a cron set-up, a subagent spawn, a repo fix), fixed set.
2. Arms: A = current; B1 = dead tool entry removed + file tools folded into bash; B2 = trimmed injected block (after step 0). One axis per arm, per routed model.
3. Metrics: task success, cost per task, wall time, turns, first-request token size.
4. Stop rule: keep a change only if success holds and cost or time drops.

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness.
