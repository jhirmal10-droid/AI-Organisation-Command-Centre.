# Local LLM Agent Runtime

## What this adds

An optional on-demand local runtime connects three LLM roles to an Ollama model:

1. **Task Planner** — analyses a validated READY or IN_PROGRESS task and proposes a structured implementation plan.
2. **Code Builder** — generates complete proposed file contents within the approved path allowlist.
3. **Reviewer** — independently reviews the proposed changes and static validation results.

A deterministic Static QA step parses proposed Python files with Python's AST parser. It does not execute model-generated code.

The runtime uses Python's standard library and Ollama's loopback HTTP API. It requires no hosted API key, paid credits, GitHub secret, or external model endpoint.

## Local setup (macOS)

1. Install the Ollama macOS app from the official Ollama website.
2. Open Ollama and allow its local service to start.
3. In Terminal, download a small coding model:

   ```bash
   ollama pull qwen2.5-coder:1.5b
   ```

4. From a local clone of this repository, check the connection and run a small real inference smoke test:

   ```bash
   python3 scripts/local_agent.py doctor --model qwen2.5-coder:1.5b
   ```

5. Create a task record with status READY, budget ceiling AED 0, clear scope, and testable acceptance criteria. Validate the queue:

   ```bash
   python3 scripts/task_executor.py audit
   ```

6. Run the supervised workflow using the ID of a READY task:

   ```bash
   python3 scripts/local_agent.py run TASK-XXX --model qwen2.5-coder:1.5b
   ```

The first model download requires internet and disk space. Local inference has no API charge, but consumes the Mac's memory, CPU, electricity, and storage. A 2015 Intel MacBook Pro with 8 GB RAM may run a 1.5B model slowly; performance is not guaranteed. Close other memory-heavy apps. If Ollama does not support the installed macOS build or performance is unusable, do not switch to a hosted provider without reviewing its costs and permissions first.

## Output and approval boundary

Timestamped proposals are saved under:

`~/.ai-organisation-command-centre/proposals/`

Each run contains:
- `proposed/` — complete proposed file contents, not applied to the repository.
- `plan.json` — planner output.
- `proposal.json` — builder output.
- `tests.json` — static syntax validation results.
- `review.json` — reviewer verdict and findings.
- `REPORT.md` — human-readable result.

**The repository working tree is never changed by the local agent.** Review the proposal manually and apply only changes you accept. The runtime does not commit, push, merge, deploy, publish, send messages, change GitHub permissions/secrets, or execute commands supplied by task text or the LLM.

## Safety and limits

- Ollama is restricted to `127.0.0.1`, `localhost`, or `::1`; remote hosts are blocked.
- No credentials or API keys are sent to the model.
- Repository context is limited to selected source, test, agent, and documentation files; common secret and binary file types are excluded.
- Proposed output is limited to `scripts/`, `tests/`, `agents/`, `docs/`, and `README.md`; protected policy/runtime paths are rejected.
- Generated code is never executed by this local runtime. Python files receive AST syntax validation only. Full unit tests and repository checks must run in GitHub Actions after a human reviews and applies the proposal.
- Static syntax validation is not a correctness or security guarantee. LLM output can be incorrect, incomplete, or insecure.
- Builder and reviewer use the same local model by default; this is a second review pass, not a truly independent model or human security review.
- This is an on-demand local process, not an always-on worker. GitHub Actions remains read-only and does not call the local Mac.
- No source files are auto-applied, even if the reviewer says PASS.
