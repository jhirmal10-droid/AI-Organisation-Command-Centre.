# Agent Handoff Contract

Use this contract when assigning a task to a role described in the agent catalogue.

## Handoff payload

- **Task ID:**
- **Assigned role:**
- **Objective:**
- **Context and approved inputs:**
- **Allowed actions:**
- **Prohibited actions:**
- **Budget ceiling:** AED 0
- **Deadline or reporting checkpoint:**
- **Acceptance criteria:**
- **Required evidence:**
- **Escalation trigger:**
- **Human approval gates:**

## Required response

The assigned role returns:
1. Work completed, with evidence.
2. Work not completed and why.
3. Assumptions and unresolved uncertainty.
4. Cost and permission impact.
5. Risks or policy conflicts.
6. Recommended next action.
7. Whether human approval is required.

## No silent delegation

Do not claim an agent ran unless an actual tool/runtime execution occurred and its output was observed. If work was performed directly by the assistant, report it as assistant-executed work, not as an autonomous agent run.
