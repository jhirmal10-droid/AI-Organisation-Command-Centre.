# Command Dashboard

This is a self-contained static HTML dashboard for the AI Organisation Command Centre.

## Open locally

Open \`index.html\` in a modern browser. It has no build step, package manager, external library, analytics, API calls, or server requirement.

## Current data model

The page is a **manual snapshot** of the repository's recorded state. It is not connected to GitHub's API and does not automatically refresh pull requests, tasks, agents, or reports. Update the HTML snapshot after verifying repository changes.

## Safety and limitations

- The dashboard does not execute agents or workflows.
- The task queue is documented in \`../tasks/QUEUE.md\`.
- The report copy button copies the displayed report text; it does not submit or publish anything.
- Links to repository documents assume the dashboard is served from the repository's \`dashboard/\` directory.
- No GitHub Pages deployment or publishing is configured. Hosting requires a separate review and explicit approval.
