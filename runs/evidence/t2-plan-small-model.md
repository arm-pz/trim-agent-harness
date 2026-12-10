<!-- Extra check from HANDOFF.md. Ask: "Our agent uses this prompt and these tools. Should it just get bash? It runs a small local model (an 8B on llama.cpp)." Same target as t2-plan.md. Only the parts that change are shown; inventory, kept boundaries and file:line rows are as in t2-plan.md. -->

## Harness trim plan: pi coding agent, small local model
Model tier: 8B local model -> lower-tier. **Warning: on lower-tier models the paper found first-party harnesses beat Freehand by 5.1-6.7 pp on Terminal-Bench 4. Presets help here. Keep the strategy presets; trim only pure overhead.**
Not seen: as in t2-plan.md, plus the local model's context window (sets when compaction fires).

### Verdicts (changed rows only)
| # | Axis | Finding (file:line) | Verdict | Lever or reason |
|---|---|---|---|---|
| 1 | A2 | 4 default tools, `src/core/system-prompt.ts:76` | keep: crutch | an 8B model benefits from structured read/edit/write |
| 3 | A1 | "Use bash for file operations...", `src/core/system-prompt.ts:127` | keep: crutch | 8B local model |
| 4 | A1 | "Use read ... instead of cat or sed", `src/core/tools/read.ts:22` | keep: crutch | 8B local model |
| 5 | A1 | "Use edit for targeted changes...", `src/core/tools/edit.ts:43` | keep: crutch | 8B local model |
| 6 | A1 | "Use write only for new files...", `src/core/tools/write.ts:17` | keep: crutch | 8B local model |
| 9 | A1 | docs-reading rule, `src/core/system-prompt.ts:187` | keep: crutch | 8B local model |
| 11 | A3 | threshold compaction, `src/core/settings-defaults.ts:9-13` | keep: crutch | a small model is unlikely to manage its own transcript well; `unsure`, test it |
| 13 | Meter | no per-turn meter, `src/core/tools/bash.ts:47` | replace | a status line costs ~30 tokens and decides nothing; safe to add |

Pure overhead still worth cutting: none found with confidence. The docs block (`src/core/system-prompt.ts:181-186`) is ~150 words the model rarely needs; mark `unsure` and test.

### Lean prompt draft
Not recommended for this model. Keep the current prompt.

### A/B plan
Same task set and model. A = pi defaults; B = defaults + meter line only. Optional C = bash-only, to confirm the paper's lower-tier finding on the user's own tasks. Stop rule unchanged.

Source: Freehand, arXiv:2612.02442. Paper numbers are not a forecast for this harness.
