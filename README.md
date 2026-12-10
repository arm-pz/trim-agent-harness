# trim-agent-harness: audit and slim an AI agent harness (system prompt, tools, timeouts, compaction)

Your coding agent is slow, expensive, or stuck polling, and its system prompt and tool list keep growing. This agent skill audits the harness around the model and writes a trim plan: what to cut, what to replace with a lever the model controls, and what to keep. It follows the Freehand paper ([arXiv:2612.02442](https://arxiv.org/abs/2612.02442)): give the model a shell, its own memory and a meter, and let it decide the rest.

Works in Claude Code, Codex, Cursor, Qoder and any agent that loads a `SKILL.md`. Python 3 standard library only; no API keys.

## What you get

- **Inventory** from `scripts/harness_inventory.py`: prompt words and tokens, prescriptive sentences, tool count and schema size, fixed timeouts, compaction and truncation settings.
- **Verdict table** over three axes: strategy (A1), execution (A2), memory (A3). Each item is `cut`, `replace` (with the lever), `keep: boundary` or `keep: crutch`.
- **Lean system prompt draft**, about 200 words, describing the runtime only.
- **A/B plan** to test the trimmed harness on your own tasks.

Permissions, sandboxing and budget caps are always kept. On lower-tier models the paper found presets help, so the skill says so and keeps them.

## Install

Not yet published. After publishing (unverified until then):

```
npx skills add arm-pz/trim-agent-harness --skill trim-agent-harness
```

By hand: copy `trim-agent-harness/` into your agent's skills folder (for Claude Code, `.claude/skills/`).

## Use

Ask in plain words, for example "our agent prompt is 4,000 words, what can we cut?" or "should my agent just get bash instead of 20 tools?". To run the inventory alone:

```
python trim-agent-harness/scripts/harness_inventory.py --config path/to/agent.json --prompt path/to/system.md
```

## Layout

```
trim-agent-harness/
  SKILL.md                    # the skill
  references/freehand.md      # paper findings, axis table, lean prompt pattern
  scripts/harness_inventory.py
tests/
  test_harness_inventory.py   # python -m unittest discover -s tests
  trigger-cases.md            # trigger cases and results
```

## Limits

The inventory is an English keyword heuristic; read each hit. Paper numbers come from one paper on benchmark tasks and are not a forecast for your harness. The skill plans and does not edit your harness unless asked.

## Source

Zhao et al., "Freehand: The Bitter Lesson Comes to Agent Harnesses", arXiv:2612.02442 (2026). Built with the [Skillsmith](https://skillsmith.tech) build-a-skill workflow. MIT licensed.
