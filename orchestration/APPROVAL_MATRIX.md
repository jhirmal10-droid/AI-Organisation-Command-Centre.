# Action Approval Matrix

| Action | Preparation allowed | Execution requirement |
|---|---|---|
| Read repository files | Yes, within granted access | No extra approval for ordinary audit |
| Draft documentation or code | Yes, on a feature branch | Human review before merge |
| Create a draft pull request | Yes, when requested as part of review workflow | Must remain unmerged |
| Merge to `main` | Prepare recommendation only | Explicit user approval |
| Run local/free validation | Yes, if no external side effects or charges | Stop if cost or risk is unclear |
| Enable GitHub Actions or schedules | Prepare configuration only | Separate explicit approval after cost/permission review |
| Connect third-party services | Research and document only | Explicit approval and least-privilege setup |
| Publish or schedule content | Prepare drafts only | Explicit approval for each publishing workflow |
| Deploy or modify production | Prepare plan only | Explicit approval and rollback plan |
| Spend money or paid credits | No | Not allowed under AED 0 |
| Delete, overwrite, migrate data | Prepare a safe proposal only | Explicit approval and backup/rollback plan |
| Send external messages | Draft only | Explicit approval before sending |

## Approval evidence

Record the approving instruction, the exact action approved, and its scope in the task record. Approval for one action does not authorise adjacent actions.
