# Task Queue

**Queue state:** 3 tasks in review; no task is authorised for external side effects.

| ID | Task | Priority | Owner | Status | Budget | Evidence |
|---|---|---|---|---|---|---|
| TASK-001 | Build guarded task-planning and validation layer | P1 | Command Centre Builder | REVIEW | AED 0 | Draft PR #1; successful workflow run 48216053891 |
| TASK-002 | Connect supervised local LLM planning, coding, and review | P1 | Command Centre Builder | REVIEW | AED 0 | Draft PR #1; workflow run 48220289456 passed; 17 offline tests |
| TASK-003 | Add hardware-adaptive runtime for older and newer computers | P1 | Command Centre Builder | REVIEW | AED 0 | Draft PR #1; hardware profile and auto model selection; CI pending |

## Intake rule

Create a task from `TASK_TEMPLATE.md`. Do not add speculative tasks as if they were authorised work. Once an objective is agreed, record its scope, exclusions, cost ceiling, acceptance criteria, and approval gates before execution.

The deterministic task planner validates records and emits plans only. The local LLM runtime accepts only validated READY or IN_PROGRESS tasks, creates reviewable proposals, and never executes task text or applies generated code.
