# AI-Organisation-Command-Centre.

A zero-budget, guarded-autonomy command centre for planning, coordinating, auditing, and reporting AI-assisted work.

## Operating commitments

- **Autonomy:** Guarded mode is authorised for this repository only.
- **Budget:** AED 0. No paid APIs, credits, subscriptions, or external services are assumed.
- **Independent work:** Audit, research, documentation, code changes on feature branches, safe tests, routine reversible fixes, and draft pull requests may proceed without repeated approval.
- **Approval gates:** Explicit approval is required before merging, deployment, spending, publishing, changing permissions or secrets, sending external messages, or destructive actions.
- **Safety:** No secrets, access tokens, passwords, or private personal data belong in this repository.
- **Change management:** Preserve the `main` baseline. Prepare reviewable changes on feature branches.
- **Reporting:** Maintain evidence-based daily reports. Never claim work, tests, schedules, or agents ran without evidence.

## Current implementation

- A read-only guarded repository audit runs on pull requests to `main` and can be started manually with GitHub Actions.
- The audit uses Python's standard library, has a five-minute timeout, and requests only `contents: read`.
- The workflow does not use secrets, paid APIs, external services, or scheduled triggers.
- Daily reports remain manually prepared; recurring reporting has not been enabled.
- Agent roles remain documented roles, not continuously running background agents.

## Repository map

- `docs/ARCHITECTURE.md` — system boundaries and operating model.
- `docs/OPERATING_POLICY.md` — permissions, approvals, and safety rules.
- `docs/AUTONOMY_POLICY.md` — guarded autonomy scope and action boundaries.
- `docs/AGENT_CATALOG.md` — proposed agent roles and their limits.
- `docs/ROADMAP.md` — staged implementation plan.
- `reports/` — daily reporting format and verified reports.
- `agents/` — agent specification conventions.
- `tasks/` — task queue, task template, and lifecycle.
- `orchestration/` — supervised workflow, handoff contract, and approval matrix.
- `scripts/guarded_audit.py` — dependency-free repository integrity checks.
- `.github/workflows/guarded-audit.yml` — read-only pull-request/manual audit workflow.
- `dashboard/` — self-contained static dashboard (manual snapshot; not live-connected).

## Operating workflow

1. Capture a bounded objective, scope, budget, and acceptance criteria.
2. Audit the relevant repository state before editing.
3. Perform permitted work on a feature branch.
4. Run available validation and preserve evidence.
5. Prepare a draft pull request for review.
6. Stop at approval gates.
7. Record verified outcomes, blockers, and next steps.

## Current status

**Autonomy policy:** Guarded, repository-only.  
**Audit workflow:** Implemented in this branch; requires GitHub Actions execution to validate in GitHub.  
**Scheduled reporting:** Not enabled.  
**Agent runtime:** Not implemented; role catalogue is specifications only.  
**Publishing/deployment:** Not enabled.  
**Budget:** AED 0.
