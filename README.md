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
- Six deterministic governance agents run in GitHub Actions: Chief of Staff, Repository Auditor, Policy Guardian, Quality Reviewer, Task Planner, and Reporting Analyst.
- The GitHub Actions pipeline uses Python's standard library, no secrets, no network calls, and `contents: read` only.
- The pipeline runs repository integrity checks, task validation, and offline unit tests, then writes findings to the ephemeral Actions job summary.
- An optional hardware-adaptive local Ollama runtime adds LLM Task Planner, Code Builder, and Reviewer passes. It profiles OS, architecture, CPU cores, and RAM, and chooses a conservative installed model. It is on-demand and runs on the user's computer, not in GitHub Actions.
- The local runtime uses no API key or paid inference. It supports deterministic-only operation on low-memory devices and writes reviewable proposals outside the repository; it never applies generated code automatically.
- Generated Python is syntax-checked without execution. Full tests run in GitHub Actions only after a human reviews and applies a proposal.
- The five-minute GitHub Actions job remains read-only. There is no recurring schedule, always-on worker, hosted LLM API, deployment, publishing, or repository write permission.
- Daily reporting remains manually prepared; recurring reporting has not been enabled.

## Local LLM setup

See [docs/LOCAL_LLM_RUNTIME.md](docs/LOCAL_LLM_RUNTIME.md). Run `python3 scripts/hardware_profile.py` to inspect the device and model recommendations. LLM inference is optional; deterministic features remain available on older or unsupported machines.

## Repository map

- `docs/ARCHITECTURE.md` — system boundaries and operating model.
- `docs/OPERATING_POLICY.md` — permissions, approvals, and safety rules.
- `docs/AUTONOMY_POLICY.md` — guarded autonomy scope and action boundaries.
- `docs/AGENT_CATALOG.md` — deterministic and optional local LLM roles.
- `docs/LOCAL_LLM_RUNTIME.md` — Ollama setup and local agent instructions.
- `docs/ROADMAP.md` — staged implementation plan.
- `reports/` — daily reporting format and verified reports.
- `agents/` — agent operating contract.
- `tasks/` — task queue, task template, and lifecycle.
- `orchestration/` — supervised workflow, handoff contract, and approval matrix.
- `scripts/guarded_audit.py` — dependency-free repository integrity checks.
- `scripts/agent_team.py` — bounded deterministic agent runner.
- `scripts/local_agent.py` — optional adaptive local Ollama planner, code builder, and reviewer.
- `scripts/hardware_profile.py` — dependency-free cross-platform hardware detection and model selection.
- `tests/` — offline tests for deterministic and local-agent safety behaviour.
- `.github/workflows/guarded-audit.yml` — pull-request/manual guarded agent pipeline.
- `dashboard/` — self-contained static dashboard (manual snapshot; not live-connected).

## Operating workflow

1. Capture a bounded objective, scope, budget, and acceptance criteria.
2. Audit the relevant repository state before editing.
3. Perform permitted work on a feature branch.
4. Run the deterministic agent team and available validation.
5. For local LLM work, generate a plan, code proposal, static checks, and reviewer report with Ollama.
6. Human-review and manually apply accepted proposals; then run GitHub Actions tests.
7. Prepare a draft pull request for review and stop at approval gates.
8. Record verified outcomes, blockers, and next steps.

## Current status

**Autonomy policy:** Guarded, repository-only.  
**GitHub agent pipeline:** Six deterministic agents; latest completed workflow evidence is recorded in the PR.  
**Local LLM roles:** Implemented but not yet connected to an installed Ollama model on the Mac.  
**Scheduled reporting:** Not enabled.  
**Always-on AI workers:** Not implemented.  
**Publishing/deployment:** Not enabled.  
**Budget:** AED 0.
