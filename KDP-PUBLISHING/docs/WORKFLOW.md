# Workflow and agent responsibilities

## Pipeline states
`IDEA → RESEARCHED → SPEC_APPROVED → CONTENT_DRAFT → ARTWORK → ASSEMBLED → PREFLIGHTED → OWNER_REVIEW → READY_FOR_MANUAL_UPLOAD → PUBLISHED`

No agent may move a title to PUBLISHED. That state is entered only after the owner confirms the live KDP listing.

## Agent contracts
| Agent | Input | Output | Stop conditions |
|---|---|---|---|
| Market researcher | niche, audience, marketplace | dated demand/competition brief with source links | no evidence, trademark-heavy niche, unclear buyer |
| Book planner | approved research | audience, promise, page map, specifications | vague concept or copied competitor structure |
| Editorial agent | approved page map | captions, fact-check references, activity instructions | unsupported historical/scientific claim |
| Art director | page map, style guide | original prompts / drawing briefs | copyrighted character, artist imitation, unclear rights |
| Rights auditor | assets and provenance | completed rights ledger, AI disclosure status | unknown license, non-commercial-only asset |
| Production agent | approved assets and trim spec | interior PDF and cover PDF | wrong dimensions, low resolution, bleed mismatch |
| QA agent | PDFs and spec | automated report plus page-by-page visual checklist | missing pages, clipping, duplicates, poor contrast |
| Finance agent | trim, ink, paper, pages, list price | estimated print cost and royalty | price below KDP minimum or unverified cost table |
| Listing agent | approved manuscript and research | title, subtitle, description, keywords, categories | misleading claim or trademark risk |
| Release manager | complete approval packet | READY_FOR_MANUAL_UPLOAD | any failed check or missing owner approval |

## Automation boundary
Safe automation: local file generation, linting, PDF checks, calculations, research notes, draft metadata, and draft pull requests.
Manual owner action required: account creation, tax interview, payment/bank details, KDP upload, AI disclosure confirmation, pricing confirmation, preview approval, publication, paid spend, and any external communication.

## Free-only policy
Do not call a model provider unless the selected endpoint is explicitly free at the time of use, has a documented quota, and does not require a paid credit balance. The first release works without any model API. Human-created artwork and local open-source software remain valid paths.
