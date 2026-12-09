# Guarded Agent Team

The repository has two execution modes: deterministic read-only checks in GitHub Actions, and an optional on-demand local LLM workflow using Ollama. The local LLM runtime is not a persistent worker and is not connected until Ollama and a model are installed on the user's Mac.

## Active deterministic GitHub agents

| Agent | Function | Authority |
|---|---|---|
| Chief of Staff | Reads the task queue and reports accepted work and missing task fields | Read-only |
| Repository Auditor | Checks required repository files and local Markdown links | Read-only |
| Policy Guardian | Checks approval gates, zero-budget rules, and workflow permission boundaries | Read-only |
| Quality Reviewer | Runs repository integrity checks and verifies required governance artefacts | Read-only |
| Reporting Analyst | Produces a concise run report with actual results and blockers | Writes only to the GitHub Actions step summary |
| Task Planner | Validates task records and emits deterministic plan-only execution plans | Read-only |

## Optional local LLM agents

| Agent | Function | Authority |
|---|---|---|
| LLM Task Planner | Reasons over a validated task and proposes a structured implementation plan | Local Ollama call; no side effects |
| LLM Code Builder | Generates complete proposed file contents inside the allowlist | Proposal-only; cannot apply changes |
| LLM Reviewer | Reviews proposed changes and static validation evidence | Review-only; cannot approve or merge |
| Static QA | Parses proposed Python with AST without executing generated code | Static validation only |

The local runtime uses the standard library and Ollama's loopback API. It does not use API keys, paid credits, GitHub secrets, remote model endpoints, or external services. See [docs/LOCAL_LLM_RUNTIME.md](../docs/LOCAL_LLM_RUNTIME.md).

## Not activated

Research Analyst and Content Producer remain documented roles, but are not activated in this repository pipeline. They require separate source access and output workflows.

## Execution

The deterministic team runs on pull requests targeting `main` and manual workflow dispatch. Each GitHub Actions run is bounded by a five-minute timeout, requests `contents: read` only, and does not write to the repository. The local LLM workflow runs only when manually invoked from a local clone.

## Safety contract

- Agents cannot merge, deploy, publish, spend, change permissions/secrets, send messages, or delete data.
- GitHub Actions agents do not install packages, make network calls, or access secrets.
- Local Ollama is restricted to loopback; remote model endpoints are blocked.
- Generated paths are allowlisted; workflow, policy, task, and protected runtime files cannot be proposed.
- Generated Python receives AST syntax validation only; model-generated code is never executed by the local runtime.
- Proposals are stored outside the repository working tree and require human review before application.
- Full unit tests and repository checks run in GitHub Actions only after a human has reviewed and applied the changes.
- LLM output can be incorrect or insecure. A reviewer PASS is not a security certification or permission to apply/merge.
- No recurring schedule or always-on process is configured.
