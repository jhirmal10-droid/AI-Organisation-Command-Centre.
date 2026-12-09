# Adaptive Local LLM Runtime

## Hardware-adaptive design

The runtime detects operating system, CPU architecture, CPU core count, and physical RAM using Python's standard library. It then recommends a conservative execution tier and selects the best compatible model that is already installed.

| Hardware RAM | Default mode | Model recommendation |
|---|---|---|
| Under 4 GB | Deterministic-only | No local LLM recommended |
| 4–7.9 GB | Light / optional | Qwen2.5-Coder 0.5B |
| 8–15.9 GB | Balanced | Qwen2.5-Coder 1.5B, then 0.5B |
| 16–31.9 GB | Performance | Qwen2.5-Coder 3B, then 1.5B |
| 32 GB or more | High performance | Qwen2.5-Coder 7B, then 3B or 1.5B |

These are conservative starting points, not guarantees. Actual performance also depends on CPU generation, available memory, operating-system support, thermal limits, model quantisation, and other running applications. Integrated graphics and Apple/AMD/NVIDIA acceleration vary by platform; this profiler does not assume a GPU.

## Modes

- **Deterministic mode:** Task validation, repository audits, checks, planning templates, and reports work without an LLM.
- **Local LLM mode:** Ollama is used only when installed, running, and a compatible model is present.
- **Future remote-provider mode:** Not implemented or enabled. Any hosted inference provider would require a separate cost, privacy, and permission review. No remote model endpoint is accepted by this runtime.

## Hardware profile

Run from the repository root:

```bash
python3 scripts/hardware_profile.py
```

The command prints a JSON profile and recommended models without downloading anything.

## Local setup (macOS, Windows, and Linux)

1. Install a supported Ollama build for your operating system from the official Ollama download page. Check the current OS support requirements first.
2. Open Ollama and allow its local service to start.
3. From the repository root, inspect your machine:

   ```bash
   python3 scripts/hardware_profile.py
   ```

4. The automatic mode chooses from compatible models already installed. If none is installed, use the model recommendation printed by the hardware profile. For an 8 GB machine, for example:

   ```bash
   ollama pull qwen2.5-coder:1.5b
   ```

5. Run the local inference smoke test:

   ```bash
   python3 scripts/local_agent.py doctor --model auto
   ```

6. Create a task record with status READY, budget ceiling AED 0, clear scope, and testable acceptance criteria. Validate the queue:

   ```bash
   python3 scripts/task_executor.py audit
   ```

7. Run the supervised workflow:

   ```bash
   python3 scripts/local_agent.py run TASK-XXX --model auto
   ```

Use `--model MODEL_NAME` to override automatic selection with a model already installed. Automatic selection never downloads a model.

## Older-machine behaviour

On machines below the local model memory threshold, the LLM layer stays off and the deterministic Command Centre remains usable. The program does not force a model download, start a cloud API, or silently switch to a paid provider. On an 8 GB older Intel Mac, a 0.5B or 1.5B model is the sensible starting point; inference may still be slow. If the OS cannot run a supported Ollama build, use deterministic mode.

## Output and approval boundary

Timestamped proposals are saved under:

`~/.ai-organisation-command-centre/proposals/`

Each run contains proposed files, plan, proposal, static-check results, reviewer findings, and a report. The repository working tree is never changed by the local agent. A human must inspect and apply accepted proposals.

## Safety and limits

- Ollama is restricted to `127.0.0.1`, `localhost`, or `::1`; remote hosts are blocked.
- No credentials or API keys are sent to the model.
- Repository context excludes common hidden, secret-named, and binary files.
- Proposed output is restricted to allowlisted source and documentation paths.
- Generated Python receives AST syntax validation only; it is not executed.
- Full unit tests and repository checks must run after a human reviews and applies a proposal.
- LLM output can be incorrect or insecure; reviewer PASS is not a security certification.
- This is an on-demand local process, not an always-on worker.
- No source files are auto-applied, even if the reviewer says PASS.
