# Shared Project Context

Git-backed, tool-neutral project knowledge for humans and AI coding agents. This is a reusable template, not a description of a real project. Replace placeholders with verified facts.

## Quick start
1. Fill `docs/00-project/project-overview.md`, `business-context.md`, and `project-index.md`.
2. Map real components and data flows in `docs/01-architecture/`.
3. Create one directory per module under `docs/02-modules/`.
4. Document local setup, tests, review, and release in `docs/03-engineering/`.
5. Record accepted technical decisions in `docs/04-decisions/`.
6. Keep `docs/05-project-state/current-state.md` factual and current.
7. Run `python scripts/validate_context.py`.

## Rules
- Git is shared durable memory; private AI memory/chat history is non-authoritative.
- One canonical home per fact; link rather than duplicate.
- Code/config/tests describe implemented behavior; approved requirements describe intent; ADRs record accepted decisions.
- Mark unknowns `TBD`; never guess.
- AI drafts; humans review and merge.
- Never commit secrets, credentials, production dumps, or unapproved personal/customer data.

Root `AGENTS.md` is canonical. Configure Codex, Claude Code, Cursor, and other agents to read it.
