# Publish plan: arm-pz/trim-agent-harness

Nothing here has been run. No GitHub repo exists yet. Run these only after the owner says go.

## Repo

- **Name:** `arm-pz/trim-agent-harness` (checked 2026-12-10: `gh repo view` says it does not exist; `in:name` search count 0).
- **Why not "agent-harness-audit":** at least 5 public repos already use that name (JuHyang, InstructorBixby, liao-zhizhi, kwerensel, ivan-jovanovic). "freehand" alone would compete with the paper's own project.
- **Visibility:** public. **Homepage:** https://skillsmith.tech. **License:** MIT (`LICENSE`, holder "arm-pz"; change it if the owner wants a different holder).

## Listing copy (findable)

**About** (237 chars, limit 350):

> Agent skill that audits an AI agent harness (system prompt, tools, timeouts, context compaction) and writes a trim plan from the Freehand paper: one shell, memory as a file, a meter. For Claude Code, Codex, Cursor and any SKILL.md agent.

**Topics** (8). Repo counts from `gh api search/repositories?q=topic:<t>` on 2026-12-10:

| Topic | Repos |
|---|---|
| agent-skills | 56,928 |
| coding-agents | 11,894 |
| llm-agents | 11,039 |
| context-engineering | 5,213 |
| claude-code-skills | 3,279 |
| agent-harness | 2,556 |
| system-prompt | 650 |
| ai-agents | 468,329 |

**Target queries** a stranger would type (none need the repo name): "agent harness audit", "reduce coding agent system prompt", "too many tools coding agent", "agent stuck polling timeout", "agent context compaction cost", "bitter lesson agent harness". Baseline today: 0 of 6 (repo not public). Re-check the same queries 2-3 weeks after publishing; indexing lags, so a next-day check proves nothing.

**README opening:** names the job first ("audit and slim an AI agent harness"), then the symptom a stranger has (slow, expensive, polling), then the paper.

## Release state

- Version 0.1.0 in `CHANGELOG.md`. No zip built (repo only was asked for).
- Validator: 0 fail, 0 warn. Script tests: 2/2 pass. Trigger cases: 10 reviewed-only, 0 executed live. See `HANDOFF.md` for the live test.
- skill-to-mod: KEEP_SKILL, judged by hand (checker not installed here). Nothing in the skill happens at a fixed moment, so there is nothing for a mod to hook.

## Commands (PowerShell, run from the repo root)

```powershell
Set-Location "C:\Users\abdul\.kiro\crew\workspace-member-mate\freehand-harness-skill"

gh repo create arm-pz/trim-agent-harness --public --description "Agent skill that audits an AI agent harness (system prompt, tools, timeouts, context compaction) and writes a trim plan from the Freehand paper: one shell, memory as a file, a meter. For Claude Code, Codex, Cursor and any SKILL.md agent." --homepage "https://skillsmith.tech"

gh repo edit arm-pz/trim-agent-harness --add-topic agent-skills
gh repo edit arm-pz/trim-agent-harness --add-topic agent-harness
gh repo edit arm-pz/trim-agent-harness --add-topic claude-code-skills
gh repo edit arm-pz/trim-agent-harness --add-topic coding-agents
gh repo edit arm-pz/trim-agent-harness --add-topic llm-agents
gh repo edit arm-pz/trim-agent-harness --add-topic context-engineering
gh repo edit arm-pz/trim-agent-harness --add-topic system-prompt
gh repo edit arm-pz/trim-agent-harness --add-topic ai-agents

git remote add origin https://github.com/arm-pz/trim-agent-harness.git
git branch -M main
git push -u origin main
```

Optional, after the live test in `HANDOFF.md` passes:

```powershell
git tag v0.1.0
git push origin v0.1.0
gh release create v0.1.0 --repo arm-pz/trim-agent-harness --title "v0.1.0" --notes-file CHANGELOG.md
```

Undo if needed: `gh repo delete arm-pz/trim-agent-harness` (asks for confirmation; deletes the remote only).
