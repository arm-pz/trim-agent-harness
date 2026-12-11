# Fix notes: trim-agent-harness 0.1.1

Fixes for the findings in [FINAL-REPORT.md](FINAL-REPORT.md) (tester run at `1499ade`). Real-target audits were not re-run here; a separate tester does that next.

Tests: `python -m unittest discover -s tests -v` -> 8 run, 8 pass (was 2).
Validators: tune-skill `check_skill.py trim-agent-harness` -> 0 fail, 0 warn (915 description chars, 67 body lines). skill-creator `quick_validate.py trim-agent-harness` -> "Skill is valid!".

## Script findings (`trim-agent-harness/scripts/harness_inventory.py`)

| Report finding | Fix | Test (`tests/test_harness_inventory.py`) |
|---|---|---|
| T1: `timeout: int = 30` in `local.py:16` missed (regex wanted a digit right after `:`) | `TIMEOUT_RE` allows an optional type between key and value (`_TYPE`) | `test_typed_timeout_found` on `fixtures/typed_timeout.py`; also checks `timeout: int \| None = None` is not a hit |
| T2 false hit: `MAX_TIMEOUT_MS = 2_147_483_647` read as `= 2` and counted as a fixed timeout | Numbers accept `_` separators; `MAX_*` keys go to a separate "timeout ceilings (upper bounds, not presets)" list | `test_max_timeout_is_ceiling_not_preset` on `fixtures/ceiling_and_compaction.ts` |
| T2: `reserveTokens`, `keepRecentTokens`, 2,000 lines / 50 KB truncation missed | `COMPACT_RE` adds `reserve`, `keep_?recent`, `max_?lines`, `max_?bytes`, `max_?tokens`, with the same optional type | `test_history_trimming_keys_found` (4 hits; `maxRetries` not a hit) |
| T1: 10,000-char truncation as Jinja `length < 10000` missed | New `LENGTH_CMP_RE` counts `length <` / `length <=` tests as truncation | `test_yaml_templates_read_as_prompt` asserts `length < 10000` |
| T2: 4 tool-preference rules ("Use read to ... instead of cat") missed | `RULE_RE` adds `use \w+ (instead of\|only for\|for\|to)` | `test_tool_preference_rules_found` on `fixtures/tool_rules.md` (4 hits, the plain style line is not) |
| T1: YAML `--config` gave 0 prompt words | YAML files: `system_template`, `instance_template`, `system_prompt`, `prompt`, `instructions` values (inline or `\|`/`>` blocks) are read as prompt | `test_yaml_templates_read_as_prompt` on `fixtures/templates.yaml` |
| T3: "schema size ~59 tokens" was the name list; 5 `@server` entries hid many tools | Says "names only, no schemas given" when the tool list is plain names; lists `@server` entries as "not counted" | `test_names_only_tools_and_mcp_servers_flagged` on `fixtures/names_only_agent.json` |

The old `test_heavy_fixture` still passes unchanged, so the earlier counts did not move.

## Skill text and handoff findings

| Report finding | Fix | Proof |
|---|---|---|
| HANDOFF target 2 URL `badlogic/pi` is a GPU pod manager | `HANDOFF.md` now points at `badlogic/pi-mono`, `packages/coding-agent`, with the prompt, compaction and truncation files | text change; no test |
| No path for prompts not seen (kirocrew.json); 150-250 word bullet could not pass | `SKILL.md` step 5: when the prompt is not seen, still draft from what is visible, head it `Partial draft: built from ...; not seen: ...`, invent nothing, say what to collect. Report shape shows the label. `HANDOFF.md` word-count bullet says the same for target 3 | text change; the next tester's target 3 run checks it |
| No path for prompts built in code (pi) | `SKILL.md` step 1: rebuild the default prompt into a file, quote the source lines, pass that as `--prompt`, not the raw source | text change |
| Step 2 did not say source files can be scanned | `SKILL.md` step 2 names the new script behaviour (YAML prompts, typed fields, ceilings, names-only, `@server`) and still asks for a manual grep | text change; validator run above |
| "Zhao et al." first author is wrong | `references/freehand.md:3` and `README.md:52` cite by title only | text change |

## Not done

- Trigger test in a fresh session (report fix 9): not run; a separate tester does the next run.
- YAML reading is line-based, not a full parser (`shortcut:` comment in `yaml_prompts`).
