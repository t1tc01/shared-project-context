# AI-Assisted Development Workflow

## Understand
Read the agent contract, project index, relevant requirements/module/architecture/ADR/current-state docs, and inspect source/tests/migrations/config. Summarize scope, constraints, acceptance criteria, and unknowns.

## Plan
State scope/non-goals, likely files, API/data/compatibility impact, security/privacy/performance/operational concerns, test plan, and documentation impact. Scale plan to task size.

## Implement
Follow existing patterns; avoid unrelated refactors; add/update tests; explain new dependencies; never fabricate evidence or test results.

## Verify
Run relevant checks. Report exact commands and outcomes; explain anything that could not run.

## Synchronize knowledge
Update durable requirements, module/API/data/architecture docs, ADRs, runbooks, setup guides, or current state when affected. Avoid duplicating transient implementation details.

## Handoff
Summarize implementation, tests, docs, risks, assumptions, and open questions.
