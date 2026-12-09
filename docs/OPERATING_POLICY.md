# Operating Policy

## Budget policy

- Approved operating budget: **AED 0**.
- Do not start a paid trial, subscribe, purchase credits, or incur usage charges.
- Prefer local, built-in, open-source, or genuinely free-tier tools.
- A free tier must be checked for limits and possible overage charges before use.
- If a task cannot be completed at AED 0, stop and report the limitation.

## Approval gates

Explicit approval in the conversation is required before:
- merging a pull request into `main`;
- publishing or scheduling public content;
- deploying or changing a live service;
- spending money or consuming paid credits;
- creating, changing, or revoking account permissions;
- sending messages to third parties;
- deleting, overwriting, or migrating user data;
- enabling unattended or recurring automation.

A general request to build the system is not blanket approval for these actions.

## Repository change policy

- Audit before editing.
- Preserve existing files and history unless a change is specifically approved.
- Use a feature branch for proposed changes.
- Keep changes small and reviewable.
- Validate before requesting review.
- Never force-push or rewrite history as part of routine work.

## Data and secrets

- Never commit API keys, passwords, access tokens, private keys, session cookies, or recovery codes.
- Use synthetic examples in documentation.
- Collect the minimum data necessary.
- Do not copy private user data into reports or logs.

## Agent conduct

Every agent specification must define its purpose, allowed inputs, allowed actions, prohibited actions, output format, verification method, escalation conditions, and approval gates.

Agents may prepare recommendations and draft changes. They may not cross an approval gate without explicit authorisation.

## Incident handling

If a secret is exposed, an unexpected charge is detected, data is changed unexpectedly, or an agent acts outside scope:
1. Stop the affected workflow.
2. Do not attempt destructive remediation without approval.
3. Preserve relevant evidence while avoiding further exposure.
4. Report what happened, what is known, and what remains uncertain.
5. Recommend the smallest safe containment step.
