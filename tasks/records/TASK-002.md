# TASK-002 — Connect supervised local LLM planning, coding, and review

- **Status:** REVIEW
- **Priority:** P1
- **Owner:** Command Centre Builder
- **Created:** 2026-12-09
- **Budget ceiling:** AED 0
- **Risk:** Medium

## Objective
Add an on-demand local LLM runtime so the Command Centre can plan tasks, generate code proposals, review changes, and statically validate them without paid API usage.

## Scope
- Integrate with Ollama over loopback HTTP only.
- Add separate LLM Task Planner, Code Builder, and Reviewer passes.
- Restrict proposed file paths and response sizes.
- Statically validate generated Python without executing model-generated code.
- Save plan, proposal, static-check, review, and report artefacts outside the repository working tree.
- Document Mac setup and verify safety boundaries with offline tests.

## Out of scope
- Installing or starting Ollama on the user's Mac.
- Downloading a model or using hosted/paid inference.
- Applying proposals to the working tree automatically.
- GitHub write tokens, secrets, remote model endpoints, merges, deployment, publishing, or recurring workers.

## Inputs and dependencies
- A local clone of this repository.
- Ollama installed and running on the user's Mac.
- A small local coding model, initially qwen2.5-coder:1.5b.
- A task record with status READY or IN_PROGRESS and an AED 0 budget ceiling.

## Acceptance criteria
- [x] Local runtime checks Ollama availability and installed model state.
- [x] Planner, builder, and reviewer are separate LLM calls.
- [x] Model endpoint is restricted to loopback; no API keys or secrets are used.
- [x] Generated paths are allowlisted and protected paths are rejected.
- [x] Proposed Python files receive AST syntax validation; generated code is not executed.
- [x] Proposals are saved outside the repository; source working tree is not modified.
- [x] Offline tests cover path and response validation.
- [x] Mac setup, resource caveats, and limitations are documented.

## Verification
Run `python3 -m unittest discover -s tests -v`, `python3 -m py_compile scripts/local_agent.py`, and the guarded GitHub Actions workflow. Actual model inference must be smoke-tested on the user's Mac after Ollama and the model are installed.

## Approval gates
- [x] User approval required before external side effects
- [x] User approval required before merge, publish, deploy, spend, permission change, or destructive action as applicable
- [x] Human review required before applying any generated code proposal

## Result
Local Ollama integration and supervised proposal workflow are implemented. Runtime is not yet connected to an installed model on the user's Mac; local installation and first inference smoke test remain.

## Evidence
- Feature branch: feat/level-4-command-centre-foundation
- Pull request: https://github.com/jhirmal10-droid/AI-Organisation-Command-Centre./pull/1
- CI evidence: successful workflow run 48219954586 (15 offline tests passed; local model inference not run).
