# Agent Role Catalogue

The team has deterministic repository agents in GitHub Actions and optional on-demand local LLM roles. "Executable" does not imply persistent memory, always-on operation, or authority to perform gated actions.

## Active in the guarded GitHub repository pipeline

| Role | Responsibility | Permitted output | Boundary |
|---|---|---|---|
| Chief of Staff | Read task queue and report accepted task records | Queue status and missing-field findings | Read-only; cannot invent or accept tasks |
| Repository Auditor | Check required files and local Markdown links | Audit findings | Read-only |
| Policy Guardian | Check AED 0, approval gates, and workflow permission boundaries | Policy compliance findings | Read-only; cannot change policy |
| Quality Reviewer | Check required artefacts and Python syntax | Validation findings | Read-only; cannot suppress failures |
| Task Planner | Validate task records and produce deterministic plan-only breakdowns | Plan output | Read-only |
| Reporting Analyst | Summarise results from actual agent outputs | GitHub Actions job summary | Writes only to the ephemeral job summary |

## Optional local LLM roles

| Role | Responsibility | Permitted output | Boundary |
|---|---|---|---|
| LLM Task Planner | Analyse a validated task and propose a work plan | Structured plan | Local Ollama call; no side effects |
| LLM Code Builder | Generate proposed source/documentation files | Reviewable file contents | Allowlisted paths only; no auto-apply |
| LLM Reviewer | Review code proposal and static validation evidence | PASS or NEEDS_CHANGES plus findings | Cannot approve, commit, or merge |
| Static QA | Parse generated Python using AST | Syntax findings | Does not execute generated code |

The local runtime uses Ollama over loopback HTTP and no paid API, API key, GitHub secret, or remote inference endpoint. It runs only when manually invoked on the user's Mac. See [docs/LOCAL_LLM_RUNTIME.md](LOCAL_LLM_RUNTIME.md).

## Documented but not activated

| Role | Why not active |
|---|---|
| Research Analyst | General web research is not needed for the current repository integrity pipeline and requires source/citation handling |
| Content Producer | Publishing and media production are outside this repository's current engineering pipeline |

## Required specification fields

Every future agent must define its objective, owner, inputs, data classification, allowed tools/actions, prohibited actions, output contract, verification, failure handling, escalation, approval gates, and budget ceiling.

## Activation and safety

GitHub Actions agents run only on pull requests targeting `main` or manual dispatch. They use Python's standard library, no secrets, no network, and `contents: read` only. The local runtime is on-demand, loopback-only, proposal-only, and does not execute generated code. No recurring schedule or always-on worker is configured.
