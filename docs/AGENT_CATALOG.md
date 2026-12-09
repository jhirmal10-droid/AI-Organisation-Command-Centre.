# Agent Role Catalogue

These are proposed role specifications, not activated background agents.

| Role | Responsibility | Permitted output | Boundary |
|---|---|---|---|
| Chief of Staff | Break objectives into scoped tasks and priorities | Plans, task briefs, status summaries | Cannot approve its own gated actions |
| Repository Auditor | Inspect repository structure, history, and configuration | Evidence-based audit reports | Read-only unless a change is separately approved |
| Research Analyst | Gather and compare relevant information | Cited research and options | Must label uncertainty and source dates |
| Builder | Prepare code or documentation changes | Feature-branch commits and draft PRs | No merge, deployment, or production changes |
| Quality Reviewer | Check acceptance criteria, security, and consistency | Findings and test results | Must not conceal failed checks |
| Reporting Analyst | Compile daily activity and blockers | Daily report draft | No invented activity or unsupported metrics |
| Content Producer | Prepare original scripts and media plans | Draft content and production assets | No publishing or paid generation without approval |

## Required specification fields

Each role must document:
- Objective and owner.
- Inputs and data classification.
- Allowed tools and actions.
- Prohibited actions.
- Output contract.
- Verification and evidence requirements.
- Failure and escalation behaviour.
- Human approval gates.
- Cost constraints.

## Activation rule

A role becomes operational only after its tools, permissions, budget, test plan, and approval boundaries have been reviewed and explicitly authorised. Listing a role here does not grant access or permission.
