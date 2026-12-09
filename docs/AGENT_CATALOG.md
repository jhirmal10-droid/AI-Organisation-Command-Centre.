# Agent Role Catalogue

The team is divided into executable repository agents and documented specialist roles. "Executable" here means deterministic Python checks run in GitHub Actions; it does not mean an LLM with independent reasoning or persistent memory.

## Active in the guarded repository pipeline

| Role | Responsibility | Permitted output | Boundary |
|---|---|---|---|
| Chief of Staff | Read task queue and report accepted task records | Queue status and missing-field findings | Read-only; cannot invent or accept tasks |
| Repository Auditor | Check required files and local Markdown links | Audit findings | Read-only |
| Policy Guardian | Check AED 0, approval gates, and workflow permission boundaries | Policy compliance findings | Read-only; cannot change policy |
| Quality Reviewer | Check required artefacts and Python syntax | Validation findings | Read-only; cannot suppress failures |
| Reporting Analyst | Summarise results from actual agent outputs | GitHub Actions job summary | Writes only to the ephemeral job summary |

## Documented but not activated

| Role | Why not active |
|---|---|
| Research Analyst | General web research is not needed for the current repository integrity pipeline and would require source/citation handling |
| Builder | Code changes are currently prepared by the human-supervised ChatGPT workflow on a feature branch; no self-modifying agent is enabled |
| Content Producer | Publishing and media production are outside this repository's current engineering pipeline |

## Required specification fields

Every future agent must define its objective, owner, inputs, data classification, allowed tools/actions, prohibited actions, output contract, verification, failure handling, escalation, approval gates, and budget ceiling.

## Activation and safety

Active deterministic agents run only on pull requests targeting `main` or manual dispatch. They use Python's standard library, no secrets, no network, and `contents: read` only. The agent team cannot merge, deploy, publish, spend, change permissions/secrets, send messages, or delete data. No recurring schedule or always-on worker is configured.
