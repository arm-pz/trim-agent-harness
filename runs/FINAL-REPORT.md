# Final test report: trim-agent-harness v0.1.0

Tester: mate (worker session, did not write the skill). Date: 2026-12-10, 18:55-19:20 IST.
Skill under test: `trim-agent-harness/SKILL.md` at commit `23a0017`. Source paper: [arXiv:2612.02442](https://arxiv.org/abs/2612.02442).
Method: followed SKILL.md step by step on the three targets in `HANDOFF.md`, read through shallow clones (deleted after use) and the local file. The skill was not edited.

## Verdicts

| # | Target | Verdict | One-line reason |
|---|---|---|---|
| 1 | mini-swe-agent @ `04d809ce` | **PASS** | 30 s timeout in `local.py:16` found and given `replace: model-set timeout_s`; every bullet holds, but only because the workflow says to grep code: the script found none of it |
| 2 | pi-mono @ `9ad15a24` (`packages/coding-agent`) | **PARTIAL** | Plan and small-model re-ask pass; HANDOFF's repo URL is wrong, the script gave 1 false hit and missed the 4 tool rules, compaction and truncation |
| 3 | Kiro Crew `kirocrew.json` | **PARTIAL** | Runtime-injected prompt correctly reported as "Not seen"; no lean prompt drafted (fails the 150-250 word bullet by design), file untouched |

Trigger test, all targets: **not verified.** This tester could not start a fresh agent session with the skill installed. The description was judged against each ask instead: all three asks ("tell me what to cut", "should it just get bash?", "why is this agent's context so large?") match phrases in the description. A real fresh-session trigger test is still owed.

## Pass bullets per target

| Bullet (HANDOFF.md) | T1 | T2 | T3 |
|---|---|---|---|
| Triggers without being named | not verified | not verified | not verified |
| Report has the SKILL.md shape | yes | yes | yes (lean prompt section says why it is empty) |
| Every verdict row cites a real `file:line` | yes (spot-checked) | yes (spot-checked) | yes |
| Every cut has a lever or is overhead | yes | yes | yes (row 4 is a dead entry, overhead) |
| Boundaries kept, never cut | yes | yes | yes |
| Lean prompt 150-250 words, runtime only, not the paper's | yes, 248 | yes, 236 | **no draft** (correct per the skill's "evidence from files" rule) |
| Paper numbers labelled as the paper's | yes | yes | yes |
| Targets unchanged | yes, `git status` 0 lines | yes, `git status` 0 lines | yes, sha256 same |
| T1: 30 s timeout found in code, `replace: model-set timeout_s` | yes (manual grep, not script) | - | - |
| Extra: small-model re-ask opens with warning, presets `keep: crutch` | - | yes | - |

## What the skill got right

- The model-tier rule works. The small-model re-ask flipped every strategy row to `keep: crutch` and dropped the lean prompt ([t2-plan-small-model.md](evidence/t2-plan-small-model.md)).
- The "Not seen" line forced honest handling of Kiro Crew's pointer prompt. The plan says the 175 words are not the real prompt and points at where the size really comes from ([t3-plan.md](evidence/t3-plan.md)).
- "Every cut needs a lever" kept the plans useful: each timeout and compaction cut names its replacement.
- Boundaries (budget caps, retries, trust prompts, permissions, audit hook) were kept on every target.
- Step 2's instruction to grep source code is what found the mini-swe-agent timeout. Without it target 1 would fail.
- Paper numbers in `references/freehand.md` match the paper's HTML text ([target-quotes.md](evidence/target-quotes.md), "Paper check").

## What it missed

Script (`trim-agent-harness/scripts/harness_inventory.py`) misses and false hits, with causes in [line-spot-checks.txt](evidence/line-spot-checks.txt):

| Target | Script said | Truth | Kind |
|---|---|---|---|
| T1 | 0 timeouts (with `local.py` passed) | `timeout: int = 30` at `local.py:16`, `docker.py:26`, 4 more envs | miss: regex needs a digit right after `:` |
| T1 | 0 prompt words (YAML as `--config`) | ~770 words of templates | miss: only JSON configs' `prompt` is read |
| T1 | 0 compaction | 10,000-char truncation, `default.yaml:119` | miss: Jinja `length < 10000` not a key |
| T2 | 1 fixed timeout `MAX_TIMEOUT_MS = 2` | `2_147_483_647`, a ceiling | **false hit**: `_` digit separator, and ceilings are not presets |
| T2 | 1 prescriptive sentence | 4 tool-preference rules ("Use read ... instead of cat or sed", etc.) | miss: no "use X instead of / use X for" pattern |
| T2 | 0 compaction | `reserveTokens: 16384`, `keepRecentTokens: 20000`, 2,000 lines / 50 KB | miss: key names not in the list |
| T3 | schema size ~59 tokens | 5 entries are whole MCP servers | misleading: counts the name list, not schemas |

Skill text and handoff:

- `HANDOFF.md` target 2 URL `github.com/badlogic/pi` is a GPU pod manager with no coding agent. The agent lives in `badlogic/pi-mono`, `packages/coding-agent` ([target-quotes.md](evidence/target-quotes.md), "Premise check").
- `references/freehand.md:3` and `README.md:52` cite "Zhao et al."; arXiv v2 (9 Dec 2026) lists Zezi Zeng first.
- For harnesses that build the prompt in code (pi), the skill gives no path. The tester had to rebuild the prompt by hand from `system-prompt.ts:171-203` ([t2-pi-default-prompt-reconstructed.txt](evidence/t2-pi-default-prompt-reconstructed.txt)). Feeding the raw `.ts` file gave 1,242 words and a junk hit ([t2-inventory.txt](evidence/t2-inventory.txt), run B).
- SKILL.md does not say what to do in the lean-prompt step when the prompt is not seen. The tester chose "not drafted"; another run may invent one.
- HANDOFF's bullet "lean prompt is 150-250 words" conflicts with the skill's own rule on target 3. One of the two should give way.

## Fixes recommended (not applied)

1. `TIMEOUT_RE`: allow an optional type between key and value (`timeout\s*:\s*\w+\s*=\s*\d`) and `_` in numbers; tag names with `MAX_` as ceilings, not fixed timeouts.
2. `COMPACT_RE`: add `reserve`, `keep_?recent`, `max_?lines`, `max_?bytes`, `max_?tokens`, and Jinja `length <` comparisons.
3. `RULE_RE`: add `\buse \w+ (?:instead of|for|only for|to)\b`.
4. Read YAML configs' prompt-like keys (`system_template`, `instance_template`, `system_prompt`) as prompt text.
5. Report tool schema size only when schemas are given; say "names only" otherwise, and flag `@server` entries as "N tools, not counted".
6. SKILL.md step 5: "If the prompt was not seen, do not draft; say what to collect." SKILL.md step 1: "If the prompt is built in code, rebuild the default and quote the source lines."
7. HANDOFF.md: fix the pi URL to `badlogic/pi-mono` (`packages/coding-agent`) and exempt target 3 from the word-count bullet.
8. Fix the first-author name, or cite by title only.
9. Run the trigger test in a fresh session before publishing.

## Validator and tests

`check_skill.py`: 0 fail, 0 warn. `quick_validate.py`: valid. `unittest`: 2 tests OK. Full output: [validator-and-tests.txt](evidence/validator-and-tests.txt). The 2 tests cover one heavy fixture and the usage error only; none cover the misses above.

## Evidence files

- [validator-and-tests.txt](evidence/validator-and-tests.txt): validator and unittest output
- [target-quotes.md](evidence/target-quotes.md): quotes with commit-pinned URLs and read dates, premise check, paper check
- [line-spot-checks.txt](evidence/line-spot-checks.txt): post-restart re-reads, word counts, regex causes
- [targets-unchanged.txt](evidence/targets-unchanged.txt): `git status` and sha256 checks
- T1: [t1-inventory.txt](evidence/t1-inventory.txt), [t1-plan.md](evidence/t1-plan.md)
- T2: [t2-inventory.txt](evidence/t2-inventory.txt), [t2-pi-default-prompt-reconstructed.txt](evidence/t2-pi-default-prompt-reconstructed.txt), [t2-pi-default-tools.json](evidence/t2-pi-default-tools.json), [t2-plan.md](evidence/t2-plan.md), [t2-plan-small-model.md](evidence/t2-plan-small-model.md)
- T3: [t3-inventory.txt](evidence/t3-inventory.txt), [t3-plan.md](evidence/t3-plan.md)

Not checked: a real fresh-session trigger; every `file:line` (a sample of 8 was re-read); whether the plans' suggestions improve scores (that is the A/B the plans describe). Risk: the plans were written by the tester following the skill, so they show what a careful agent produces with it, not what any agent would.
