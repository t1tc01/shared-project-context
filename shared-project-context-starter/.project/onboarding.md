# Project Onboarding

## Human setup
1. Obtain access to source repos and this knowledge repo; clone both.
2. Read `README.md`, `AGENTS.md`, and `docs/00-project/project-index.md`.
3. Follow `docs/03-engineering/local-development.md`.
4. Obtain credentials only through the approved secret manager. Never paste them into AI chat or commit them.
5. Run documented health checks/tests and confirm open questions with owners.

## AI reading order
`AGENTS.md` → `.project/ai-workflow.md` → project index → project overview → business context → glossary → system context → component map → local development → testing strategy → current state → relevant module docs and accepted ADRs.

The agent must inspect source code before claiming implementation facts.

## Project Understanding Report
Include product/users/value; core workflows/rules; components/boundaries/dependencies; important data stores; local setup/run/test/debug/review/release; current work/risks/debt; key decisions; missing/stale/conflicting knowledge; and evidence paths for every material claim.

Label claims Verified / Documented but not code-verified / Assumption / Open question. Do not edit files during initial onboarding. Do not invent facts. Start with a small low-risk task after a human reviews the plan.
