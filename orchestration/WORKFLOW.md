# Guarded Autonomy Workflow

## Execution sequence

1. **Intake:** Capture the request as a task. Clarify only essential missing information.
2. **Triage:** Assign priority, owner, risk, dependencies, and target outcome.
3. **Scope:** Confirm the task is limited to `jhirmal10-droid/AI-Organisation-Command-Centre.`.
4. **Cost and permission check:** Confirm AED 0 feasibility and minimum permissions.
5. **Audit:** Inspect current files, branches, history, and relevant workflow state before editing.
6. **Plan:** Split the task into bounded steps with acceptance criteria.
7. **Assign:** Select a documented role from `docs/AGENT_CATALOG.md`. A role assignment is a work designation, not a separate running agent.
8. **Execute:** Perform permitted work on a feature branch. Routine reversible work does not need repeated approval.
9. **Verify:** Check output against acceptance criteria and retain evidence.
10. **Review:** Present changes, risks, and test results. Keep the PR in draft unless ready for review.
11. **Approval gates:** Stop before merge, deployment, spending, publishing, permission/secret changes, external messages, destructive actions, or newly enabled recurring automation.
12. **Report:** Record completed work, evidence, failures, blockers, budget impact, and next steps.

## Stop conditions

Stop and mark the task BLOCKED if:
- completion would incur a cost or use paid credits;
- required permission is unavailable or broader than necessary;
- the task risks data loss or an irreversible change;
- instructions conflict or scope is ambiguous;
- verification fails and a safe fix is not clear;
- a gated external side effect is required but not approved.

## Parallel work

Parallelise independent read-only research or separate draft artefacts. Do not run concurrent writes to the same file, branch, or external resource. A single accountable owner coordinates changes.

## Current implementation mode

Guarded repository work is authorised on the target repository. A read-only audit workflow is included for pull-request events and manual dispatch. There is no continuous AI agent runtime, recurring schedule, webhook, background worker, auto-merge, deployment, or automatic publisher.
