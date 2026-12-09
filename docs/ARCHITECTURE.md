# Architecture

## Purpose

The Command Centre is the governance and coordination layer for a zero-budget, guarded-autonomy workflow scoped to this repository.

## Logical layers

1. **Command layer** — task intake, priorities, scope, budgets, and approval decisions.
2. **Specification layer** — documented roles, inputs, outputs, constraints, and escalation rules.
3. **Execution layer** — repository work performed on feature branches and bounded GitHub Actions checks.
4. **Verification layer** — read-only integrity checks, safe tests, review, and evidence capture.
5. **Reporting layer** — daily summaries, decisions, risks, and next actions.

## Trust boundaries

- GitHub is the source of truth for versioned plans and code in this repository.
- The authorised scope does not extend to other repositories or connected accounts.
- A written agent role is not an active autonomous agent.
- A GitHub Actions workflow is not a persistent AI agent; it executes only on its declared events.
- No external account is considered connected merely because its name appears in a plan.
- Credentials must never be committed. The current audit workflow uses no secrets.
- External publishing, payments, deployments, account changes, destructive operations, and recurring unattended automation remain approval-gated.

## Implemented guarded automation

The guarded audit workflow is limited to `pull_request` events targeting `main` and manual `workflow_dispatch`.

- It requests only `contents: read`.
- It uses a Python standard-library audit script.
- It has a five-minute job timeout.
- It has no schedule trigger, write token, secrets, deployment, or external API calls.
- It checks required repository files and local Markdown links.
- It does not modify repository data.

The workflow is proposed in the current feature branch. Its actual execution status must be verified in GitHub after the branch update; configuration alone is not evidence of a successful run.

## Workflow

`Intake → Scope & budget check → Audit → Plan → Prepare on branch → Validate → Human review → Explicit approval at gated action → Report`

If approval is absent, stop before the gated action.

## Daily reporting

Daily reports record completed work, evidence, pending reviews, blockers, risks, budget impact, and next actions. Do not fabricate activity for days with no work; record `No execution` instead. Reporting remains manual until a recurring schedule is separately approved and configured.

## Non-goals

- No self-modifying agent.
- No always-on AI agent or background worker.
- No scheduled daily workflow.
- No unattended publishing.
- No automatic purchases or paid API usage.
- No deployment or production credential access.
- No automatic merge to `main`.
