# Architecture

## Purpose

The Command Centre is the governance layer for a small, zero-budget AI-assisted organisation. It coordinates work through documented task specifications, repository changes, review gates, and daily reports.

## Logical layers

1. **Command layer** — task intake, priorities, scope, budgets, and approval decisions.
2. **Agent specification layer** — documented roles, inputs, outputs, constraints, and escalation rules.
3. **Execution layer** — approved work performed through existing free tools and repositories.
4. **Verification layer** — checks that outputs meet acceptance criteria and that claims are evidence-based.
5. **Reporting layer** — daily summaries, decisions, risks, and next actions.

## Trust boundaries

- GitHub is the source of truth for versioned plans and code in this repository.
- A written agent role is not an active autonomous agent.
- No external account is considered connected merely because its name appears in a plan.
- Credentials must be stored only in an approved secrets manager when a future integration is explicitly authorised. Never commit credentials.
- External publishing, payments, deployments, account changes, and destructive operations remain human-controlled.

## Workflow

`Intake → Scope & budget check → Audit → Plan → Prepare on branch → Validate → Human review → Explicit approval → Execute → Report`

If approval is absent, stop before the gated action.

## Daily reporting

A daily report records completed work, evidence, pending reviews, blockers, risks, budget impact, and the next planned action. Do not fabricate activity for days with no work; record "No execution" instead.

## Non-goals for this foundation

- No self-modifying agent.
- No unattended publishing.
- No automatic purchases or paid API usage.
- No deployment or production credential access.
- No scheduled workflow or background job.
