# Zero-Budget Amazon KDP Publishing System

A human-gated publishing workflow for original colouring, activity, and educational art books targeting Amazon.com.

## Operating rules
- Budget ceiling: USD 0. Never purchase credits, subscriptions, ads, assets, or services.
- Publishing mode: prepare-only. No automated KDP login, upload, submission, or publication.
- Approval: the owner must inspect the final PDF, cover, metadata, rights ledger, AI disclosure, print-cost estimate, and preview before manually publishing.
- AI generation: optional adapters only. No provider is enabled by default; free quotas are not assumed. Any paid/credit-based path must be blocked unless separately approved.
- Rights: every third-party asset needs a source URL, author/owner, license, license evidence, and permitted commercial-use status. Unknown means blocked.

## Workflow
1. Research a narrow customer need and record evidence, date, competition observations, and differentiation.
2. Draft a book specification and page-by-page content plan.
3. Create original artwork using self-created or verified commercially licensed sources.
4. Record each asset in `assets/rights-manifest.csv`; mark AI-generated material for KDP disclosure.
5. Assemble a print-ready interior and full-wrap cover using KDP's current template.
6. Run automated preflight and human visual inspection of every page.
7. Calculate US print cost and royalty using the current KDP tables; confirm in KDP's official calculator.
8. Prepare listing metadata and an approval packet.
9. Owner manually uploads and publishes only after explicit approval.

## First product experiments
Do not launch mixed niches as one book. Test one clearly defined book per audience:
- Adult: detailed botanical / architectural / ornamental line-art collection.
- Kids: age-banded animal or science activity book, with age-appropriate content.
- Educational: historically grounded artefact illustrations with concise factual captions.

Avoid generic mass-produced books. Originality, usefulness, factual accuracy, line quality, and print experience matter.

## Local usage
Requires Python 3.10+; no third-party packages required.

```bash
python3 scripts/royalty_calculator.py --pages 100 --trim large --price 9.99
python3 scripts/book_preflight.py --spec examples/book-spec.example.json
```

See [workflow](docs/WORKFLOW.md), [rights policy](docs/RIGHTS-AND-AI.md), [approval checklist](docs/APPROVAL-CHECKLIST.md), and [configuration](config/publishing.json).

## Official references
- KDP paperback printing costs: https://kdp.amazon.com/en_US/help/topic/G201834340
- Paperback royalties: https://kdp.amazon.com/en_US/help/topic/G201834330
- AI content guidelines: https://kdp.amazon.com/en_US/help/topic/G200644110
- Trim sizes, bleed and margins: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
- Paperback submission guidelines: https://kdp.amazon.com/en_US/help/topic/G201857950
- Tax profile: https://kdp.amazon.com/en_US/help/topic/G201274750

This project is an operational toolkit, not a guarantee of sales, legal advice, tax advice, or an Amazon endorsement.
