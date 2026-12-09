# Supervised Orchestration Workflow

## Execution sequence

1. **Intake:** Capture the request as a task. Clarify only essential missing information.
2. **Triage:** Assign priority, owner, risk, dependencies, and target outcome.
3. **Cost and permission check:** Confirm AED 0 feasibility and the minimum permissions needed.
4. **Plan:** Split the task into bounded steps with acceptance criteria.
5. **Assign:** Select a documented role from `docs/AGENT_CATALOG.md`. A role assignment is a work designation, not a separate running agent.
6. **Execute:** Work only within the task scope. Prefer read-only inspection before writes.
7. **Verify:** Check the output against acceptance criteria and retain evidence.
8. **Review:** Present changes and risks for human review.
9. **Approve:** Wait for explicit approval before any gated action.
10. **Close and report:** Record the outcome and include it in the daily report.

## Stop conditions

Stop and mark the task BLOCKED if:
- completion would incur a cost or use paid credits;
- the required permission is unavailable or broader than necessary;
- the task risks data loss or an irreversible change;
- instructions conflict or scope is ambiguous;
- verification fails;
- an external side effect is required but not approved.

## Parallel work

Parallelise only independent read-only research or separate draft artefacts. Do not run concurrent writes to the same file, branch, or external resource. A single accountable owner coordinates the result.

## Current implementation mode

Manual orchestration only. No agent runtime, scheduler, background worker, webhook, or automatic publisher is configured by these documents.
