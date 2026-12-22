# Changelog

## 0.1.2 - 2026-12-16

- SKILL.md description: the authoring handoff names `draft-skill`, which exists, in place of `write-skill`, which does not. The body already said `draft-skill`. skillsmith.tech's nightly health check flagged the old name as a dangling handoff.

## 0.1.1 - 2026-12-11

- Script: typed timeouts (`timeout: int = 30`), `_` digit separators, `MAX_*` timeouts listed as ceilings, history-trimming keys (`reserve`, `keepRecent`, `max_lines`, `max_bytes`, `max_tokens`, Jinja `length <`), tool-preference rules (`use X for/to/instead of`), YAML prompt templates, names-only tool lists and `@server` entries.
- SKILL.md: partial lean prompt when the real prompt is not seen; rebuild code-built prompts; step 2 updated.
- HANDOFF.md: pi repo is `badlogic/pi-mono`; target 3 word-count bullet. Paper cited by title.
- Script tests: 8 run, 8 pass. See `runs/FIX-NOTES.md`.

## 0.1.0 - 2026-12-10

- First release candidate (not published). Skill `trim-agent-harness`, reference `freehand.md`, script `harness_inventory.py`.
- Validator: tune-skill `check_skill.py` 0 fail, 0 warn (915 description chars, 66 body lines).
- Script tests: 2 run, 2 pass (`python -m unittest discover -s tests`).
- Trigger cases: 10 written, 0 executed live, 10 reviewed-only, 0 fail.
