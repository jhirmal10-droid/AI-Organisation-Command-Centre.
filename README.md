# AI-Organisation-Command-Centre.

A zero-budget, guarded-autonomy command centre for planning, coordinating, auditing, and reporting AI-assisted work.

## Operating commitments

- **Autonomy:** Guarded mode is authorised for this repository only.
- **Budget:** AED 0. No paid APIs, credits, subscriptions, or external services are assumed.
- **Independent work:** Audit, research, documentation, code changes on feature branches, safe tests, routine reversible fixes, and draft pull requests may proceed without repeated approval.
- **Approval gates:** Explicit approval is required before merging, deployment, spending, publishing, changing permissions or secrets, sending external messages, or destructive actions.
- **Safety:** No secrets, access tokens, passwords, or private personal data belong in this repository.
- **Change management:** Preserve the `main` baseline. Prepare reviewable changes on feature branches.
- **Reporting:** Maintain evidence-based reports. Never claim work, tests, schedules, or agents ran without evidence.

## Current implementation

- A guarded GitHub Actions pipeline runs on pull requests targeting `main` and manual dispatch.
- Five deterministic agents run: Chief of Staff, Repository Auditor, Policy Guardian, Quality Reviewer, and Reporting Analyst.
- Agents use Python's standard library, no secrets, no network calls, and `contents: read` only.
- The pipeline runs a repository integrity audit and offline unit tests, then writes findings to the ephemeral Actions job summary.
- The job has a five-minute timeout. There is no recurring schedule, always-on worker, LLM API, paid service, deployment, publishing, or repository write permission.
- Daily reporting remains manually prepared; recurring reporting has not been enabled.
- Research Analyst, Builder, and Content Producer remain inactive specialist roles.

## Repository map

- `docs/ARCHITECTURE.md` — system boundaries and operating model.
- `docs/OPERATING_POLICY.md` — permissions, approvals, and safety rules.
- `docs/AUTONOMY_POLICY.md` — guarded autonomy scope and action boundaries.
- `docs/AGENT_CATALOG.md` — active deterministic agents and inactive specialist roles.
- `docs/ROADMAP.md` — staged implementation plan.
- `reports/` — daily reporting format and verified reports.
- `agents/` — agent operating contract.
- `tasks/` — task queue, task template, and lifecycle.
- `orchestration/` — supervised workflow, handoff contract, and approval matrix.
- `scripts/guarded_audit.py` — dependency-free repository integrity checks.
- `scripts/agent_team.py` — bounded deterministic agent runner.
- `tests/test_agent_team.py` — offline tests for agent behaviour.
- `.github/workflows/guarded-audit.yml` — pull-request/manual guarded agent pipeline.
- `dashboard/` — self-contained static dashboard (manual snapshot; not live-connected).

## Operating workflow

1. Capture a bounded objective, scope, budget, and acceptance criteria.
2. Audit the relevant repository state before editing.
3. Perform permitted work on a feature branch.
4. Run the agent team and available validation.
5. Prepare a draft pull request for review.
6. Stop at approval gates.
7. Record verified outcomes, blockers, and next steps.

## Current status

**Autonomy policy:** Guarded, repository-only.  
**Agent pipeline:** Five deterministic agents; latest workflow run passed.  
**Scheduled reporting:** Not enabled.  
**Persistent AI agents:** Not implemented; no LLM runtime or background worker.  
**Publishing/deployment:** Not enabled.  
**Budget:** AED 0.
