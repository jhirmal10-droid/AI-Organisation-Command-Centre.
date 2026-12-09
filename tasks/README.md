# Task Management

This directory defines the manual-first task queue. It is the source of truth for task state only after a task is explicitly recorded here or in an approved GitHub issue.

## Task lifecycle

`PROPOSED → READY → IN_PROGRESS → REVIEW → APPROVED → DONE`

Alternate terminal states: `BLOCKED`, `CANCELLED`.

- **PROPOSED:** Captured, not yet prioritised.
- **READY:** Scope, owner, acceptance criteria, and cost check are complete.
- **IN_PROGRESS:** Work is actively being performed within approved scope.
- **REVIEW:** Deliverable is prepared; independent checks and human review are pending.
- **APPROVED:** The user has explicitly approved the gated next action.
- **DONE:** Acceptance criteria are met and evidence is recorded.
- **BLOCKED:** A dependency, missing permission, uncertainty, or cost prevents safe progress.
- **CANCELLED:** Work is intentionally stopped; retain a short reason.

## Required task fields

Every task needs an ID, title, objective, priority, owner, status, scope, exclusions, dependencies, budget ceiling, risk level, acceptance criteria, verification method, and approval gates.

## Priority

- **P0:** Safety, security, data loss, or service outage.
- **P1:** Critical dependency or time-sensitive objective.
- **P2:** Important planned work.
- **P3:** Improvement or optional work.

Priority does not override approval gates.

## Task planner

Run `python3 scripts/task_executor.py audit` to validate every task record and confirm the queue matches the records directory. Run `python3 scripts/task_executor.py plan TASK-001` to emit a deterministic plan.

The planner is intentionally **plan-only**. It validates required metadata and emits bounded steps; it never executes commands from task text, modifies task files, calls external services, or performs side effects. Approval gates remain authoritative. The task planner uses only the Python standard library.

## Queue discipline

- Keep tasks small enough to review independently.
- Never mark work DONE without evidence.
- A task that requires paid usage is BLOCKED under the current AED 0 policy.
- Do not infer approval from silence, a prior unrelated approval, or a task status.
- Add tasks only when an objective is confirmed.
