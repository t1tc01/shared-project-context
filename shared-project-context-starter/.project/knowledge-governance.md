# Knowledge Governance

Lifecycle: `Draft -> In Review -> Accepted -> Superseded`. Superseded decisions remain for history and link to replacements.

Every durable doc should have `owner`, `status`, and `last_reviewed` (ISO date or TBD). Never invent an owner.

| Knowledge | Canonical location |
|---|---|
| Product/business | `docs/00-project/` |
| Architecture/data/API | `docs/01-architecture/` |
| Module behavior/interfaces | `docs/02-modules/<module>/` |
| Setup/testing/release | `docs/03-engineering/` |
| Decisions | `docs/04-decisions/` |
| Current state/risks/debt | `docs/05-project-state/` |
| Runbooks | `docs/06-operations/` |

Update docs for user-visible behavior, API/schema changes, architecture choices, security/privacy changes, operational procedures, toolchain changes, and material status changes.

Business rules require domain review; architecture/API/data require technical review; security and production runbooks require designated reviewers. Formal organizational policy takes precedence.

PR checklist: canonical page chosen; facts separated from assumptions; metadata present; links/index updated; no restricted data; human owner reviewed; validator passes. AI may draft but cannot self-approve.
