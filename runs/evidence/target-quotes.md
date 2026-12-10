# Target quotes (read 2026-12-10, 18:56-19:01 IST)

Short quotes from shallow clones, pinned to the commit that was read. Clones were deleted after use (see `targets-unchanged.txt`).

## Premise check: target 2 repo

HANDOFF.md says `git clone https://github.com/badlogic/pi` (formerly `pi-mono`). That clone (HEAD `812b1f413b567db596334b3b285cbeedca7d84f2`, 2025-08-05) holds only `pi.js`, `pod_setup.sh`, `vllm_manager.py`; its README opens "# GPU Pod Manager". It has no coding agent. The coding agent is in [badlogic/pi-mono](https://github.com/badlogic/pi-mono), `packages/coding-agent`. The tester used pi-mono.

## T1 mini-swe-agent @ 04d809ceab9df28f9adaed044884180159172930

Base: https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/

| File:line | Quote |
|---|---|
| src/minisweagent/config/default.yaml:3 | `You are a helpful assistant that can interact with a computer.` |
| src/minisweagent/config/default.yaml:5 | `Your response must contain exactly ONE bash code block with ONE command` |
| src/minisweagent/config/default.yaml:23 | `## Recommended Workflow` |
| src/minisweagent/config/default.yaml:27-32 | steps 1-6: analyze, reproduce script, edit, verify, edge cases, submit |
| src/minisweagent/config/default.yaml:32 | `` `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` `` |
| src/minisweagent/config/default.yaml:37-38 | `Every response must contain exactly one action` / `The action must be enclosed in triple backticks` |
| src/minisweagent/config/default.yaml:39 | `Every action is executed in a new subshell.` |
| src/minisweagent/config/default.yaml:58-103 | `## Useful command examples` (heredoc, sed, nl) |
| src/minisweagent/config/default.yaml:104-105 | `step_limit: 0` / `cost_limit: 0.` |
| src/minisweagent/config/default.yaml:119 | `{% if output.output \| length < 10000 -%}` |
| src/minisweagent/config/default.yaml:133,139 | `output.output[:5000]` / `output.output[-5000:]` |
| src/minisweagent/config/default.yaml:144 | `format_error_template: \|` |
| src/minisweagent/environments/local.py:16 | `timeout: int = 30` |
| src/minisweagent/environments/local.py:24 | `def execute(self, action: dict, cwd: str = "", *, timeout: int \| None = None)` |
| src/minisweagent/environments/docker.py:26 | `timeout: int = 30` |
| src/minisweagent/agents/default.py:28 | `cost_limit: float = 3.0` |
| src/minisweagent/agents/default.py:71 | `self.messages.extend(messages)` |
| src/minisweagent/agents/default.py:132 | `if 0 < self.config.step_limit <= self.n_calls or 0 < self.config.cost_limit <= self.cost:` |

## T2 pi-mono @ 9ad15a24fc34a5516b20041c388ee638dc461d75 (packages/coding-agent)

Base: https://github.com/badlogic/pi-mono/blob/9ad15a24fc34a5516b20041c388ee638dc461d75/packages/coding-agent/

| File:line | Quote |
|---|---|
| src/core/system-prompt.ts:76 | `selectedTools: [...(input.selectedTools ?? ["read", "bash", "edit", "write"])]` |
| src/core/system-prompt.ts:127 | `addRule("Use bash for file operations like ls, rg, find");` |
| src/core/system-prompt.ts:135-136 | `"Be concise in your responses"` / `"Show file paths clearly when working with files"` |
| src/core/system-prompt.ts:175 | `You are a coding assistant running inside pi, a coding agent harness.` |
| src/core/system-prompt.ts:187 | `Before implementing harness changes, read the relevant docs and examples in full` |
| src/core/tools/read.ts:22 | `"Use read to examine files instead of cat or sed."` |
| src/core/tools/edit.ts:43 | `"Use edit for targeted changes. Batch changes to one file in a single call."` |
| src/core/tools/edit.ts:44 | `"Each edits[].oldText must exactly and uniquely match the original file. ..."` |
| src/core/tools/write.ts:17 | `"Use write only for new files or complete rewrites."` |
| src/core/tools/bash.ts:22 | `const MAX_TIMEOUT_MS = 2_147_483_647;` |
| src/core/tools/bash.ts:42 | `timeout: Type.Optional(Type.Number({ description: "Timeout in seconds (optional, no default timeout)" }))` |
| src/core/tools/bash.ts:47 | `"You can inspect PI_* environment variables for current model and session details."` |
| src/core/tools/bash.ts:59 | `full_output_path: Type.Optional(Type.String({ description: "Full output, when truncated" }))` |
| src/core/tools/truncate.ts:11-12 | `DEFAULT_MAX_LINES = 2000;` / `DEFAULT_MAX_BYTES = 50 * 1024;` |
| src/core/settings-defaults.ts:9-13 | `compaction: { enabled: true, reserveTokens: 16384, keepRecentTokens: 20000 }` |
| src/core/settings-defaults.ts:18-20 | `retry: { enabled: true, maxRetries: 3,` |
| src/core/settings-defaults.ts:29 | `defaultProjectTrust: "ask",` |
| src/core/settings-defaults.ts:61-62 | `codemode: { mode: "on",` |
| src/core/compaction/compaction.ts:269 | `return contextTokens > contextWindow - settings.reserveTokens;` |
| src/extensions/codemode/tool.ts:122 | `"Use codemode to batch independent tool calls (Promise.allSettled), chain them, ..."` |

## T3 C:\Users\abdul\.kiro\agents\kirocrew.json (local, sha256 4BDBB740...80BC8, mtime 2026-12-10T18:44:51+05:30)

| Line | Content |
|---|---|
| 4 | `"model": "auto",` |
| 5-22 | `tools`: 12 built-ins + 5 whole MCP servers (`@kirocrew-cron`, `@kirocrew-core`, `@kirocrew-computer`, `@kirocrew-guide`, `@kirocrew-mate`) |
| 17 | `"tool_search",` |
| 20 | `"@kirocrew-computer",` (no `kirocrew-computer` entry under `mcpServers`, lines 78-119) |
| 24-64 | `allowedTools` list |
| 66 | `"file://.kiro/steering/**/*.md"` (resources) |
| 69-76 | `hooks.postToolUse` on `execute_bash`: appends each command to `audit.log` |
| 77 | `prompt`: 175 words, a pointer: "Your operating instructions are provided at the top of the session context, wrapped in [AGENT SYSTEM PROMPT]" |
| 78-119 | `mcpServers`: kirocrew-cron, kirocrew-core, kirocrew-guide, kirocrew-mate (no timeout keys) |
| 120-171 | `permissions.rules`: mcp allow list, web_fetch allow, web_search allow |

## Paper check (fetched 2026-12-10)

- [arXiv abs 2612.02442](https://arxiv.org/abs/2612.02442): title matches. v2 (9 Dec 2026) lists **Zezi Zeng** as first author; the [HTML](https://arxiv.org/html/2612.02442) author block starts at Yuke Zhao. The skill cites "Zhao et al.".
- HTML text confirms, paraphrased: a 30-second cutoff turned one Terminal-Bench 4 wait into 334 polling calls at over ten times the cost; mini-swe-agent trails by 3.5 pp ($3.34 vs $4.33); lower-tier first-party harnesses lead by 5.1-6.7 pp on TB4; Pi auto-summarizes at window minus 16,384; Pi's prompt tells the model to use read instead of cat or sed. All match `references/freehand.md`. Content was rephrased for compliance with licensing restrictions.
