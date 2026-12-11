<!-- Retest 2026-12-11 by mate following trim-agent-harness/SKILL.md @ bcc2fce. Ask: "Why is this agent's context so large? Review the prompt and tools." Target: C:\Users\abdul\.kiro\agents\kirocrew.json, read only, sha256 4BDBB740...0BC8 before and after (same as the first run). Inventory ran on t3-kirocrew.redacted.json (0 secret-like values). Cited lines re-read (line-checks.txt). -->

## Harness trim plan: Kiro Crew `kirocrew` agent
Model tier: `"model": "auto"` (`kirocrew.json:4`) -> mixed; the router may pick a frontier or a smaller model. Trim only what is safe on both; run the A/B per model.
Not seen: **the real operating prompt.** The 175-word `prompt` (`kirocrew.json:77`) is a pointer to an `[AGENT SYSTEM PROMPT]` block injected in the first user turn. That block, the session context (memory, lessons, skills index, critical rules), the steering files (`kirocrew.json:66`), the tool schemas behind the five `@server` entries, and the runtime's compaction policy are not in this file.

### Inventory
Script run B (`t3-inventory.txt`): 175 words / ~256 tokens on disk, 0 prescriptive hits. 17 tool entries; "names only, no schemas given"; 5 MCP server entries flagged "each holds many tools, not counted" (first run: a misleading "~59 tokens"). 0 timeouts, 0 compaction keys.

Answer: the size does not come from this file. It comes from the injected block and the MCP tool schemas, neither shown here. Measure those first (A/B step 0).

### Verdicts
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A1 | 175-word pointer prompt, `kirocrew.json:77` | unsure | the real prompt is the injected block; collect it and re-run the inventory |
| 2 | A1 | steering files injected, `kirocrew.json:66` | unsure | count words of `.kiro/steering/**/*.md` per project |
| 3 | A2 | 5 whole MCP servers, `kirocrew.json:18-22` | unsure | count their schemas; `tool_search` (`kirocrew.json:17`) defers some, measure how many load per turn |
| 4 | A2 | `@kirocrew-computer`, `kirocrew.json:20`, no matching server in `mcpServers` (`kirocrew.json:78-119`, servers at 79/89/99/109) | cut | dead entry, overhead (confirm it is not added when Computer Use is on) |
| 5 | A2 | `fs_read`, `fs_write`, `code`, `grep`, `glob` beside `execute_bash`, `kirocrew.json:6-11` | replace | bash with a model-set timeout; keep `code` only if LSP features are used (`unsure`) |
| 6 | A2 | `web_fetch` ... `report`, `kirocrew.json:12-16` | keep | reach bash lacks under the same permissions; `unsure` for `introspect` |
| 7 | A3 | compaction policy not in this file | unsure | find where kiro-cli sets it; compare with editable transcript + meter |

### Kept boundaries
- `allowedTools` (`kirocrew.json:24-64`) and `permissions` (`kirocrew.json:120-171`): approval and permission gates.
- `hooks` audit log on `execute_bash` (`kirocrew.json:69-76`).
- `includeMcpJson: false` (`kirocrew.json:68`).

### Lean prompt draft
Partial draft: built from the tool list, MCP server names and model setting in `kirocrew.json`; not seen: the injected `[AGENT SYSTEM PROMPT]` block, session context, steering files, MCP tool schemas.

You are an agent running inside Kiro Crew on the user's computer. A loop sends this conversation to you, runs each tool call you make, and returns the result. How you approach a task and which tools you use are your choice. Aim to finish correctly with as little time and cost as you can.

Your main tool is a shell, `execute_bash`. You can also fetch web pages and search the web. Some tools are not loaded at the start; `tool_search` finds and loads them when you need one. Kiro Crew's own features (scheduled jobs, background agents, memory, guides, goals) are tools from its MCP servers: cron, core, guide and mate.

Some tool calls need the user's approval first. If one is refused, that is a decision, not an error to work around. Every shell command is logged.

When you are done, reply without a tool call and say what you did.

(152 words by whitespace split. To finish it: collect the injected block and one session's tool list with schemas, then re-run steps 2-5 on them. Nothing above describes the injected block's content.)

### A/B plan
0. Measure: dump one session's first request and count tokens per part: injected block, session context, skills index, tool schemas.
1. Tasks: 10+ real Kiro Crew tasks (a cron set-up, a subagent spawn, a repo fix), fixed set.
2. Arms: A = current; B1 = dead entry removed + file tools folded into bash; B2 = trimmed injected block (after step 0). One axis per arm, per routed model.
3. Metrics: task success, cost per task, wall time, turns, first-request tokens.
4. Stop rule: keep a change only if success holds and cost or time drops.

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness.
