# Task Queue

**Queue state:** 1 task in review; no task is authorised for external side effects.

| ID | Task | Priority | Owner | Status | Budget | Evidence |
|---|---|---|---|---|---|---|
| TASK-001 | Build guarded task-planning and validation layer | P1 | Command Centre Builder | REVIEW | AED 0 | Draft PR #1; successful workflow run 48215818084 |

## Intake rule

Create a task from `TASK_TEMPLATE.md`. Do not add speculative tasks as if they were authorised work. Once an objective is agreed, record its scope, exclusions, cost ceiling, acceptance criteria, and approval gates before execution.

The task planner validates records and emits plans only. A task record is untrusted data and is never treated as executable code or shell instructions.
