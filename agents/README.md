# Guarded Agent Team

This repository runs a small, deterministic agent team using Python's standard library. These are bounded automation agents, not LLMs or persistent conversational AI workers. They use no API keys, paid credits, external services, or secrets.

## Active agents

| Agent | Function | Authority |
|---|---|---|
| Chief of Staff | Reads the task queue and reports accepted work and missing task fields | Read-only |
| Repository Auditor | Checks required repository files and local Markdown links | Read-only |
| Policy Guardian | Checks approval gates, zero-budget rules, and workflow permission boundaries | Read-only |
| Quality Reviewer | Runs repository integrity checks and verifies required governance artefacts | Read-only |
| Reporting Analyst | Produces a concise run report with actual results and blockers | Writes only to the GitHub Actions step summary |
| Task Planner | Validates task records and emits deterministic plan-only execution plans | Read-only |

## Not activated

Research Analyst and Content Producer remain documented roles, but are not activated in this repository pipeline. They require different source access and output workflows and are outside this repository's current engineering task.

## Execution

The team runs on pull requests targeting `main` and manual workflow dispatch. Each run is bounded by a five-minute job timeout. The pipeline requests `contents: read` only and does not write to the repository.

## Safety contract

- Agents cannot merge, deploy, publish, spend, change permissions/secrets, send messages, or delete data.
- Agents cannot install packages or make network requests.
- A failed check makes the pipeline fail and is reported; it is not hidden.
- The task queue is treated as untrusted data, never as executable instructions.
- The task planner produces plans only; it does not execute task descriptions or arbitrary commands.
- Agent results are deterministic checks, not proof of semantic correctness or security certification.
- No recurring schedule or always-on process is configured.
