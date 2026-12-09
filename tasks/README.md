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

## Deterministic task planner

Run `python3 scripts/task_executor.py audit` to validate every task record and confirm the queue matches the records directory. Run `python3 scripts/task_executor.py plan TASK-001` to emit a deterministic work breakdown. It does not execute task text or perform side effects.

## Local LLM workflow

See [docs/LOCAL_LLM_RUNTIME.md](../docs/LOCAL_LLM_RUNTIME.md). The local Ollama runtime accepts only validated READY or IN_PROGRESS task records. It creates a plan, generates code proposals, statically parses proposed Python, and requests an LLM review. It never applies proposals or executes generated code. Human review is required before changes are copied into the working tree.

## Queue discipline

- Keep tasks small enough to review independently.
- Never mark work DONE without evidence.
- A task that requires paid usage is BLOCKED under the current AED 0 policy.
- Do not infer approval from silence, a prior unrelated approval, or a task status.
- Add tasks only when an objective is confirmed.
