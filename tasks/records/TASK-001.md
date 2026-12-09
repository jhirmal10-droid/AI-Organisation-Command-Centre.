# TASK-001 — Build guarded task-planning and validation layer

- **Status:** REVIEW
- **Priority:** P1
- **Owner:** Command Centre Builder
- **Created:** 2026-12-09
- **Target date:** Not set
- **Budget ceiling:** AED 0
- **Risk:** Low

## Objective
Add a dependency-free task record validator and deterministic planning command that checks task metadata, lifecycle status, budget, required sections, and queue consistency without executing arbitrary task instructions.

## Scope
- Add a standard-library Python task planner and queue auditor.
- Add an explicit task record for this authorised implementation.
- Add offline tests and run the task audit in the existing read-only workflow.
- Document the planner's limits and approval boundaries.

## Out of scope
- Executing arbitrary commands or code described by task records.
- LLM APIs, paid credits, third-party packages, secrets, or external services.
- Changes to other repositories, deployment, publishing, merging, permissions, or recurring schedules.

## Inputs and dependencies
- Existing task template and lifecycle documentation.
- Existing guarded GitHub Actions workflow.
- Python standard library only.

## Acceptance criteria
- [x] Task records are validated for required metadata, sections, status, and AED 0 budget.
- [x] Queue IDs are checked against task record files.
- [x] A deterministic plan can be emitted for a valid task.
- [x] Task text is never executed as shell commands.
- [x] Offline tests cover valid records, invalid budgets, missing fields, and queue mismatches.

## Verification
Run `python3 scripts/task_executor.py audit`, `python3 scripts/task_executor.py plan TASK-001`, and `python3 -m unittest discover -s tests -v`. Confirm the existing guarded audit and workflow permissions remain unchanged.

## Approval gates
- [x] User approval required before external side effects
- [x] User approval required before merge, publish, deploy, spend, permission change, or destructive action as applicable

## Result
Implementation prepared for review on the existing feature branch. The planner is plan-only and performs no task side effects.

## Evidence
- Commit: `dddd52bac19898dd3b623ebe2c4cbf30a78127be`\n- Pull request: https://github.com/jhirmal10-droid/AI-Organisation-Command-Centre./pull/1\n- Successful workflow run: https://github.com/jhirmal10-droid/AI-Organisation-Command-Centre./actions/runs/48215818084
