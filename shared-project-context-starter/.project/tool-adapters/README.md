# Tool adapters

Root `AGENTS.md` and `.project/` are canonical.
- Codex/AGENTS.md-compatible agents: read root `AGENTS.md`.
- Claude Code: add root `CLAUDE.md` pointing to `AGENTS.md`.
- Cursor: add `.cursor/rules/project-context.mdc` with an always-applied pointer.
- Other agents: configure their project instructions to read `AGENTS.md`.

Keep adapters thin to avoid policy drift.
