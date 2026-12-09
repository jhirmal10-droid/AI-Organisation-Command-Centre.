# AI-Organisation-Command-Centre.

A zero-budget, human-supervised command centre for planning, coordinating, auditing, and reporting AI-assisted work.

## Operating commitments

- **Budget:** AED 0. No paid APIs, credits, subscriptions, or external services are assumed.
- **Control:** Human approval is required before publishing, spending, deploying, changing permissions, or taking irreversible actions.
- **Safety:** No secrets, access tokens, passwords, or personal data belong in this repository.
- **Change management:** Work is prepared on feature branches and reviewed before merge. The `main` branch is the stable baseline.
- **Reporting:** Maintain a daily status report using the template in [reports/DAILY_REPORT_TEMPLATE.md](reports/DAILY_REPORT_TEMPLATE.md).
- **Evidence:** Report only actions that were actually completed and verified. Mark assumptions and blockers explicitly.

## Initial scope

1. Repository and workflow governance.
2. Agent role catalogue and human approval gates.
3. Daily reporting and operational review.
4. A staged roadmap for future, separately approved automation.

This initial foundation does not install autonomous agents, connect external services, schedule jobs, deploy software, or publish content.

## Repository map

- `docs/ARCHITECTURE.md` — system boundaries and operating model.
- `docs/OPERATING_POLICY.md` — permissions, approvals, and safety rules.
- `docs/AGENT_CATALOG.md` — proposed agent roles and their limits.
- `docs/ROADMAP.md` — staged implementation plan.
- `reports/DAILY_REPORT_TEMPLATE.md` — daily reporting format.
- `agents/README.md` — agent specification conventions.
- `tasks/` — manual task queue, task template, and lifecycle.
- `orchestration/` — supervised workflow, handoff contract, and approval matrix.
- `dashboard/` — self-contained static command dashboard (manual snapshot; not live-connected).

## How to operate

1. Start each task with a written objective, scope, budget, and success criteria.
2. Audit the relevant repository or system before proposing changes.
3. Prepare changes on a separate branch.
4. Validate the changes and present a review summary.
5. Obtain explicit approval before merge or any external side effect.
6. Record outcomes and blockers in the daily report.

## Current status

**Foundation:** Prepared for review on a feature branch.  
**Automation:** Not enabled.  
**Publishing/deployment:** Not enabled.  
**Secrets or paid services:** None required.
