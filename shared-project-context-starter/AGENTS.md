# Agent Operating Contract

Before every task:
1. Read `.project/ai-workflow.md`.
2. Read `docs/00-project/project-index.md`.
3. Read relevant requirements, module docs, architecture, ADRs, engineering guides, and project state.
4. Inspect actual source code, configuration, migrations, and tests.

Source-of-truth order:
- Implemented behavior: source, config, migrations, tests, runtime evidence.
- Intended behavior: approved requirements/business rules.
- Architecture choices: accepted ADRs.
- Delivery status: `docs/05-project-state/`.
- Chat history/private agent memory: hints only.

Never invent requirements, APIs, schema fields, owners, SLAs, or runbooks. Label claims Verified, Documented but not code-verified, Assumption, Proposal, or Open question. Cite repository-relative paths. Report conflicts rather than guessing. Do not expose or commit secrets or restricted data. Do not deploy, run destructive operations, or change access controls without explicit authorization.

When durable behavior/architecture/API/data/security/operations/setup/status changes: identify canonical docs, draft focused updates, update links/index, run `python scripts/validate_context.py`, and summarize changes/questions. Human review and merge are mandatory.

Completion report: changes, exact tests/results, docs updated (or why not), assumptions, risks, open questions.
