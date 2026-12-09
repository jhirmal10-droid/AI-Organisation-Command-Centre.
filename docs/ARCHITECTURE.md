# Architecture

## Purpose

The Command Centre is the governance and coordination layer for a zero-budget, guarded-autonomy workflow scoped to this repository.

## Logical layers

1. **Command layer** — task intake, priorities, scope, budgets, and approval decisions.
2. **Specification layer** — documented roles, inputs, outputs, constraints, and escalation rules.
3. **Execution-planning layer** — deterministic task-record validation plus optional LLM task planning.
4. **Adaptive LLM development layer** — hardware detection selects deterministic-only, light, balanced, performance, or high-performance operation; local Ollama code generation and review are optional.
5. **Execution layer** — permitted repository work performed on feature branches and bounded GitHub Actions checks.
6. **Verification layer** — static validation, read-only integrity checks, tests, review, and evidence capture.
7. **Reporting layer** — daily summaries, decisions, risks, and next actions.

## Trust boundaries

- GitHub is the source of truth for versioned plans and code in this repository.
- The authorised scope does not extend to other repositories or connected accounts.
- A GitHub Actions workflow is event-triggered automation, not a persistent AI agent.
- GitHub Actions agents are deterministic checks. Optional local planner/builder/reviewer roles use an LLM through Ollama on loopback only.
- Credentials must never be committed. The current pipeline uses no secrets or API keys.
- External publishing, payments, deployments, account changes, destructive operations, and recurring unattended automation remain approval-gated.

## Implemented guarded GitHub agent pipeline

The workflow is limited to `pull_request` events targeting `main` and manual `workflow_dispatch`.

Bounded roles execute in one job:

1. **Chief of Staff** — reads the task queue and reports explicitly identified task records.
2. **Repository Auditor** — checks required files and local Markdown links.
3. **Policy Guardian** — checks budget, approval gates, and read-only workflow permissions.
4. **Quality Reviewer** — checks required governance artefacts and Python syntax.
5. **Task Planner** — validates task records and emits deterministic plan-only plans; never executes task text.
6. **Reporting Analyst** — summarises actual findings in the ephemeral GitHub Actions job summary.

The pipeline also runs offline unit tests and the task queue audit. It uses the Python standard library, has a five-minute timeout, requests only `contents: read`, and makes no network calls or repository writes.

## Optional local LLM development workflow

`scripts/local_agent.py` provides separate local LLM passes:

1. Task Planner creates a structured plan for a validated READY or IN_PROGRESS task.
2. Code Builder generates complete proposed files within the allowlisted source/documentation paths.
3. Static QA parses generated Python using AST; it does not execute generated code.
4. Reviewer inspects the proposal and static validation results.

The runtime profiles RAM, CPU cores, OS, and architecture, then selects an installed model from conservative hardware tiers. Under 4 GB RAM it recommends deterministic-only operation; 4–7.9 GB gets a 0.5B model, 8–15.9 GB gets a 1.5B model, 16–31.9 GB gets a 3B model, and 32 GB or more gets a 7B model. These are starting points, not performance guarantees. It connects to Ollama over loopback HTTP only and uses no hosted API key, paid credits, GitHub secret, or remote model endpoint. Proposals and reports are stored under `~/.ai-organisation-command-centre/proposals/`; the repository working tree is not changed. A human must inspect and apply accepted changes, after which GitHub Actions runs the actual project tests.

This is an on-demand local workflow, not a persistent worker. The local runtime has not been smoke-tested against a model on the user's Mac until Ollama and the model are installed there. Older or unsupported computers remain usable in deterministic-only mode.

## Task planning contract

`scripts/hardware_profile.py` detects device resources and recommends a conservative local model without downloading it. `scripts/task_executor.py audit` validates task metadata, lifecycle state, required sections, zero-budget ceiling, and exact consistency between queue IDs and `tasks/records/*.md`. The `plan` command emits a deterministic work breakdown for one valid record. Task text is never passed to a shell or interpreter.

## Workflow

`Intake → Scope & budget check → Audit → Plan → Local LLM proposal (optional) → Static validation → Human review → Apply accepted change → GitHub Actions tests → Explicit approval at gated action → Report`

If approval is absent, stop before the gated action.

## Daily reporting

Daily reports record completed work, evidence, pending reviews, blockers, risks, budget impact, and next actions. Do not fabricate activity for days with no work; record `No execution` instead. Recurring reporting is not enabled.

## Non-goals

- No self-modifying or automatically self-applying agent.
- No always-on AI agent or background worker.
- No scheduled daily workflow.
- No unattended publishing.
- No automatic purchases or paid API usage.
- No deployment or production credential access.
- No automatic merge to `main`.
