# Architecture

## Purpose

The Command Centre is the governance and coordination layer for a zero-budget, guarded-autonomy workflow scoped to this repository.

## Logical layers

1. **Command layer** — task intake, priorities, scope, budgets, and approval decisions.
2. **Specification layer** — documented roles, inputs, outputs, constraints, and escalation rules.
3. **Execution-planning layer** — task-record validation and deterministic, plan-only work breakdown.
4. **Execution layer** — permitted repository work performed on feature branches and bounded GitHub Actions checks.
5. **Verification layer** — read-only integrity checks, safe tests, review, and evidence capture.
6. **Reporting layer** — daily summaries, decisions, risks, and next actions.

## Trust boundaries

- GitHub is the source of truth for versioned plans and code in this repository.
- The authorised scope does not extend to other repositories or connected accounts.
- A GitHub Actions workflow is event-triggered automation, not a persistent AI agent.
- Active agents are deterministic Python checks, not LLMs with independent reasoning or persistent memory.
- Credentials must never be committed. The current pipeline uses no secrets.
- External publishing, payments, deployments, account changes, destructive operations, and recurring unattended automation remain approval-gated.

## Implemented guarded agent pipeline

The workflow is limited to `pull_request` events targeting `main` and manual `workflow_dispatch`.

Bounded roles execute in one job:

1. **Chief of Staff** — reads the task queue and reports explicitly identified task records.
2. **Repository Auditor** — checks required files and local Markdown links.
3. **Policy Guardian** — checks budget, approval gates, and read-only workflow permissions.
4. **Quality Reviewer** — checks required governance artefacts and Python syntax.
5. **Task Planner** — validates task records and emits plan-only plans; never executes task text.
6. **Reporting Analyst** — summarises actual findings in the ephemeral GitHub Actions job summary.

The pipeline also runs offline unit tests and the task queue audit. It uses the Python standard library, has a five-minute timeout, requests only `contents: read`, and makes no network calls or repository writes. It does not install packages, use secrets, merge, deploy, publish, or spend money.

## Task planning contract

`scripts/task_executor.py audit` validates task metadata, lifecycle state, required sections, zero-budget ceiling, and exact consistency between queue IDs and `tasks/records/*.md`. The `plan` command emits a deterministic work breakdown for one valid record. It is explicitly plan-only: task text is never passed to a shell or interpreter and no task side effects are performed.

## Workflow

`Intake → Scope & budget check → Audit → Plan → Prepare on branch → Agent checks → Tests → Human review → Explicit approval at gated action → Report`

If approval is absent, stop before the gated action.

## Daily reporting

Daily reports record completed work, evidence, pending reviews, blockers, risks, budget impact, and next actions. Do not fabricate activity for days with no work; record `No execution` instead. Recurring reporting is not enabled.

## Non-goals

- No LLM-powered or self-modifying agent.
- No always-on AI agent or background worker.
- No scheduled daily workflow.
- No unattended publishing.
- No automatic purchases or paid API usage.
- No deployment or production credential access.
- No automatic merge to `main`.
