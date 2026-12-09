# Operating Policy

## Autonomy scope

- Operating mode: **Guarded autonomy**.
- Authorised scope: repository `jhirmal10-droid/AI-Organisation-Command-Centre.` only.
- Budget ceiling: **AED 0**.
- This policy authorises routine, low-risk, reversible work within the target repository. It does not grant access to other repositories, accounts, or external services.

## Independent actions allowed

Without asking for each routine action, work may proceed to:

- inspect repository files, branches, commits, pull requests, and workflow results within granted access;
- research and prepare plans, task briefs, documentation, and reports;
- create or update code and documentation on feature branches;
- create draft pull requests and update their descriptions;
- run read-only checks and safe tests with no paid usage or external side effects;
- fix routine, reversible issues on a feature branch;
- retry bounded, non-destructive validation after diagnosing a failure;
- run the approved deterministic GitHub Actions agent pipeline on pull requests targeting `main` and manual dispatch.

Every change must be scoped, reviewable, and verified. Preserve existing data and history. Do not force-push or rewrite history as routine maintenance.

## Mandatory explicit approval gates

Approval must identify the exact action and scope before:

- merging any pull request into `main`;
- deploying, hosting, or modifying a live service;
- spending money, starting paid trials, or consuming paid AI credits;
- publishing or scheduling public content;
- creating, changing, or revoking account permissions, tokens, or secrets;
- sending emails, messages, or other communications to third parties;
- deleting, overwriting, migrating, or irreversibly changing important data;
- enabling recurring schedules, always-on AI workers, or background automation beyond the approved deterministic event-triggered agent pipeline.

A general request to build or improve the organisation is not blanket approval for these gated actions. Approval for one action does not authorise adjacent actions.

## Budget policy

- Approved operating budget: **AED 0**.
- Do not start a paid trial, subscribe, purchase credits, or incur usage charges.
- Prefer built-in, local, open-source, or genuinely free-tier tools.
- Check free-tier limits and possible overage charges before use.
- If a task cannot be completed at AED 0, stop and report the limitation.

## Repository change policy

- Audit before editing.
- Preserve the existing `main` baseline.
- Use a feature branch for proposed changes.
- Keep changes small and reviewable.
- Validate before requesting review.
- Keep pull requests in draft until ready for human review.
- Never force-push or rewrite history as part of routine work.

## Data and secrets

- Never commit API keys, passwords, access tokens, private keys, session cookies, or recovery codes.
- Use synthetic examples in documentation.
- Collect the minimum data necessary.
- Do not copy private user data into reports or logs.
- Workflows must request the minimum permissions needed and must not print secrets.

## Agent conduct

Every agent specification must define its purpose, allowed inputs, allowed actions, prohibited actions, output format, verification method, escalation conditions, and approval gates.

A documented role is not a running agent. Active deterministic agents may perform only their documented read-only checks and write only to the ephemeral job summary. No role may self-authorise gated actions or expand its own permissions. Persistent LLM agents and broader background execution require a separate runtime, permission, cost, monitoring, and rollback review.

## Incident handling

If a secret is exposed, an unexpected charge is detected, data is changed unexpectedly, or an agent acts outside scope:

1. Stop the affected workflow.
2. Do not attempt destructive remediation without approval.
3. Preserve relevant evidence while avoiding further exposure.
4. Report what happened, what is known, and what remains uncertain.
5. Recommend the smallest safe containment step.
