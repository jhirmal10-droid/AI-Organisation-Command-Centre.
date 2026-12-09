# Guarded Autonomy Policy

**Mode:** Guarded  
**Scope:** `jhirmal10-droid/AI-Organisation-Command-Centre.` only  
**Budget:** AED 0

## What can proceed independently

Within this repository, routine low-risk and reversible work may proceed without repeated approval:

- read-only repository audits and research;
- planning, task breakdown, and documentation;
- code and documentation edits on feature branches;
- safe, bounded validation and tests;
- routine fixes that preserve existing data and history;
- draft pull requests and evidence-based reports.

All changes must be scoped, reviewable, and verified. The default is to preserve the existing baseline and avoid force pushes.

## What always requires explicit approval

Stop and request approval before:

1. merging a pull request into `main`;
2. deploying, hosting, or changing a live service;
3. spending money, starting paid trials, or using paid credits;
4. publishing or scheduling public content;
5. changing account permissions, tokens, or secrets;
6. sending external messages;
7. destructive actions, including deleting, overwriting, migrating, or irreversibly changing important data;
8. enabling recurring schedules, always-on agents, or new background automation.

Approval must name the specific action. It does not carry over to adjacent actions.

## Current automation boundary

The guarded agent team is a read-only GitHub Actions pipeline:

- triggers: pull requests targeting `main`, or manual `workflow_dispatch`;
- permissions: `contents: read` only;
- execution: Python standard library, no third-party packages;
- timeout: five minutes;
- secrets: none;
- schedule: none;
- writes, deployment, publishing, and external API calls: none.

The agents are deterministic repository checks, not LLMs or persistent workers. They do not make code changes or operate continuously.

## Reporting and escalation

Report actual actions with commit, workflow, or test evidence. Distinguish completed work from proposed work. Stop when cost, scope, permissions, data safety, or verification is uncertain. Record the blocker and recommend the smallest safe next step.

## Autonomy maturity

Increase autonomy only after measured successful runs, documented failure handling, bounded permissions, and a human-reviewed change proposal. Do not grant broader account access merely to make the system appear more autonomous.
