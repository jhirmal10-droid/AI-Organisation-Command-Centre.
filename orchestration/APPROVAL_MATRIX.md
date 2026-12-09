# Action Approval Matrix

| Action | Preparation allowed | Execution requirement |
|---|---|---|
| Read repository files and metadata | Yes, within target repository and granted access | No extra approval for ordinary audit |
| Research, plan, draft documentation or code | Yes | No extra approval for routine work |
| Commit reversible changes | Feature branch only | No extra approval within target scope |
| Create or update draft pull request | Yes | Must remain unmerged |
| Run guarded repository audit | Yes; PR event or manual dispatch | Read-only workflow, `contents: read`, no secrets |
| Run safe tests | Yes, if no external side effects or charges | Stop if cost or risk is unclear |
| Merge to `main` | Prepare recommendation only | Explicit user approval |
| Deploy, host, or modify production | Prepare plan only | Explicit user approval and rollback plan |
| Publish or schedule content | Prepare drafts only | Explicit user approval |
| Spend money or paid credits | No | Not allowed under AED 0 |
| Create, change, or revoke permissions/secrets | Prepare a least-privilege proposal only | Explicit user approval |
| Enable recurring schedules or unattended agents | Prepare configuration only | Explicit user approval after cost/permission review |
| Connect third-party services | Research and document only | Explicit user approval and least-privilege setup |
| Send external messages | Draft only | Explicit user approval before sending |
| Delete, overwrite, or migrate important data | Prepare a safe proposal only | Explicit user approval and backup/rollback plan |

## Approval evidence

Record the approving instruction, the exact action approved, and its scope in the task record. Approval for one action does not authorise adjacent actions.
