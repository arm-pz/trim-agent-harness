# Retest report: trim-agent-harness 0.1.1

Tester: mate (worker session; did not write the skill or the fixes). Date: 2026-12-11, 16:28-16:45 IST.
Skill under test: `trim-agent-harness/` at commit `bcc2fce` (main). First test: [FINAL-REPORT.md](FINAL-REPORT.md) at `23a0017`. Fixes claimed: [FIX-NOTES.md](FIX-NOTES.md).
Method: same 3 targets at the same pins, read as raw files (no clones). Followed SKILL.md steps 1-6. Skill not edited. Every cited `file:line` in the three plans was re-read ([line-checks.txt](evidence/retest/line-checks.txt)).

## Before / after

| # | Target | Old verdict | New verdict | Why |
|---|---|---|---|---|
| 1 | mini-swe-agent @ `04d809ce` | PASS (script found nothing; manual grep saved it) | **PASS** | script now finds `local.py:16 timeout: int = 30` and `default.yaml:119 length < 10000`, and reads the YAML templates |
| 2 | pi-mono @ `9ad15a24` | PARTIAL | **PASS** | HANDOFF link fixed; script finds all 4 tool rules, the `MAX_TIMEOUT_MS` ceiling (no false hit), 8 compaction/truncation keys |
| 3 | `kirocrew.json` | PARTIAL (no lean prompt) | **PASS, with one script bug** | names-only and `@server` flags correct; step 5 now yields a `Partial draft` (152 words); a BOM-prefixed copy silently gave all zeros |

Trigger test: **still not verified.** This worker cannot open a fresh session with the skill installed. FIX-NOTES also left it undone.

## Script results, old vs new

| Target | Finding | First run (0.1.0) | Retest (0.1.1) | Real file |
|---|---|---|---|---|
| T1 | 30 s timeout | 0 | 1, `local.py:16` | `timeout: int = 30` ✓ |
| T1 | YAML prompt words | 0 | 438 (system + instance templates) | ✓ for those two; `observation_template`, `format_error_template` not read |
| T1 | truncation | 0 | 1, `default.yaml:119` | `length < 10000` ✓ |
| T2 | fixed timeout | 1 false (`= 2`) | 0 fixed, 1 ceiling `2_147_483_647` | ✓ |
| T2 | tool rules | 1 | 5 (4 rules + edit contract) | ✓ |
| T2 | compaction / truncation | 0 | 8 | keys ✓; 2 values wrong, see below |
| T3 | schema size | "~59 tokens" | "names only"; 5 `@server` entries "not counted" | ✓ |

Validator and tests ([validator-and-tests.txt](evidence/retest/validator-and-tests.txt)): `check_skill.py` 0 fail, 0 warn; `quick_validate.py` valid; `unittest` 8 run, 8 OK.

## HANDOFF pass bullets

| Bullet | T1 | T2 | T3 |
|---|---|---|---|
| Triggers without being named | not verified | not verified | not verified |
| Report shape | yes | yes | yes |
| Every row cites a real `file:line` | yes (all re-read) | yes (all re-read) | yes (all re-read) |
| Every cut has a lever or is overhead | yes | yes | yes |
| Boundaries kept | yes | yes | yes |
| Lean prompt 150-250 words, runtime only | yes, 248 | yes, 236 (unchanged) | yes, 152, headed `Partial draft` |
| Paper numbers labelled | yes | yes | yes |
| Targets unchanged | raw files, nothing written | raw files, nothing written | sha256 same before/after |
| T1 timeout found, `replace: model-set timeout_s` | yes, by the script now | - | - |
| Small-model re-ask | - | yes, warning + `keep: crutch` | - |

## Still wrong

1. **BOM makes JSON configs read as empty.** A copy saved by Windows PowerShell 5.1 (`Set-Content -Encoding utf8`) starts with a BOM. The script then reports 0 words and 0 tools, exit 0, no warning: `json.loads` fails and `harness_inventory.py:138-139` swallows it. Fix: open with `utf-8-sig`, or warn on a parse failure. ([t3-inventory.txt](evidence/retest/t3-inventory.txt), run A vs run B.)
2. **Multiplied constants lose the multiplier.** `DEFAULT_MAX_BYTES = 50 * 1024` prints as `= 50`; `STRUCTURED_OUTPUT_MAX_BYTES = 1024 * 1024` prints as `= 1024`. Keys are right, values are 1024x too small. ([t2-inventory.txt](evidence/retest/t2-inventory.txt))
3. **YAML prompt lines are block-relative.** `#instance_template:12` is file line 30. A reader opening the file at line 12 finds the wrong text. Rows in the plans used file lines after a manual check.
4. **YAML templates under `model:` are skipped.** `observation_template` (`default.yaml:114`) and `format_error_template` (`:144`) are not read, so 438 words, not the ~770 in the file. The two format-error prescriptive lines (146, 156) the first run listed are now missing.
5. **No fresh-session trigger test** in either run.
6. Not new: the script still needs a manual grep for the other env files (`docker.py:26` etc.); SKILL.md step 2 says so.

None of 1-4 changed a verdict on these targets; each would mislead a less careful run.

## Held-out check

The fixture tests mirror the target lines, so the script was also run on text it was not tuned on ([heldout.txt](evidence/retest/heldout.txt)): the same 12-line probe written for the freehand-harness retest ([probe2-input.txt](evidence/retest/probe2-input.txt)), and next.js `AGENTS.md`.

- Probe: 6 of the 7 lines this script is meant to list were found (timeouts Q1, Q12; compaction Q4; rules Q2, Q3, Q10). Missed: Q9 "Use the Edit tool rather than sed". It has no meter or `keep` tagging; SKILL.md leaves sorting to the agent.
- next.js: 47 prescriptive sentences, but only 25 are printed ("... 22 more"), so 451 and 461 cannot be seen in the output. The 25 shown include workflow lines 45, 74, 76, 108; many others are coding conventions, so step 3 sorting does the real work. The hidden tail is a small gap: an agent must re-grep to see it.

## Evidence

- [validator-and-tests.txt](evidence/retest/validator-and-tests.txt)
- [line-checks.txt](evidence/retest/line-checks.txt): every cited line re-read, plus notes on bugs 2-4
- T1: [t1-inventory.txt](evidence/retest/t1-inventory.txt), [t1-plan.md](evidence/retest/t1-plan.md)
- T2: [t2-inventory.txt](evidence/retest/t2-inventory.txt), [t2-plan.md](evidence/retest/t2-plan.md) (with small-model re-ask)
- T3: [t3-inventory.txt](evidence/retest/t3-inventory.txt), [t3-plan.md](evidence/retest/t3-plan.md), [t3-kirocrew.redacted.json](evidence/retest/t3-kirocrew.redacted.json)

Not checked: a real trigger; whether the plans' cuts improve scores (that is the A/B). T2 reused the first run's rebuilt default prompt; its source lines were re-read and still match. Risk: plans were written by the tester following the skill, so they show what a careful agent produces.
