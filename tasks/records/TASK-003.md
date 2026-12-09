# TASK-003 — Add hardware-adaptive runtime for older and newer computers

- **Status:** REVIEW
- **Priority:** P1
- **Owner:** Command Centre Builder
- **Created:** 2026-12-09
- **Target date:** Not set
- **Budget ceiling:** AED 0
- **Risk:** Medium

## Objective
Make the Command Centre usable across older low-resource computers and modern high-performance machines without requiring every device to run a large local LLM.

## Scope
- Detect OS, CPU architecture, CPU core count, and physical RAM using the Python standard library.
- Provide deterministic-only mode for devices below the local model threshold.
- Recommend conservative model sizes by RAM tier.
- Select the best compatible model already installed when --model auto is used.
- Keep Ollama loopback-only and do not download models automatically.
- Add offline tests and documentation.

## Out of scope
- Hosted/paid inference, API keys, remote endpoints, automatic model downloads, automatic code application, deployments, merges, or recurring workers.
- Guaranteeing identical performance across different CPUs, GPUs, operating systems, or model quantisations.

## Inputs and dependencies
- Python 3.10 or later.
- Optional Ollama installation and a locally downloaded model.
- Hardware information exposed by the operating system.

## Acceptance criteria
- [x] Cross-platform hardware profile command works without third-party Python packages.
- [x] Low-memory devices can remain in deterministic-only mode.
- [x] Model auto-selection uses only compatible models already installed.
- [x] Explicit model selection remains supported.
- [x] Remote Ollama endpoints remain blocked.
- [x] Offline tests cover hardware tiers and selection behaviour.
- [x] Documentation explains limits and setup.

## Verification
Run the guarded GitHub Actions workflow and offline unit tests. Test real local inference separately on available hardware; CI cannot establish model speed or OS compatibility.

## Approval gates
- [x] User approval required before external side effects
- [x] User approval required before merge, publish, deploy, spend, permission change, or destructive action as applicable

## Result
Hardware profiling and automatic installed-model selection implemented. Actual inference performance remains device-dependent and must be tested on each machine.

## Evidence
- Feature branch: feat/level-4-command-centre-foundation
- Pull request: https://github.com/jhirmal10-droid/AI-Organisation-Command-Centre./pull/1
- CI evidence: successful workflow run 48221243913; all 25 offline tests passed.
