# Open-source, zero-license-cost production toolchain

This project prefers software that is free and open source. Software licensing cost can be $0; electricity, internet access, optional hardware, and any hosted compute are not necessarily free.

## Recommended tools

| Task | Tool | Role | Official site |
|---|---|---|---|
| Vector line art | Inkscape | Draw clean scalable outlines, borders, decorative elements, and export print-resolution PNG | https://inkscape.org/ |
| Raster illustration | Krita | Paint and refine original detailed black-and-white artwork | https://krita.org/ |
| Image cleanup | GIMP | Remove backgrounds, threshold line art, inspect contrast, crop and export PNG | https://www.gimp.org/ |
| Desktop publishing | Scribus | Build covers and more complex page layouts; export print-ready PDF | https://www.scribus.net/ |
| PDF assembly | ReportLab (Python) | Generate repeatable interior PDFs locally | https://www.reportlab.com/opensource/ |
| Image processing | Pillow (Python) | Validate dimensions and prepare raster images | https://python-pillow.org/ |
| Versioning and CI | Git + GitHub Actions | Keep source files, manifests, tests, and production history | https://git-scm.com/ |

All listed tools have open-source/free-to-use options. Download only from their official sites or verified package repositories and review each license/version.

## Recommended workflow for the pilot books
1. Create original line art in Inkscape (vector) or Krita (raster).
2. Clean and inspect it in GIMP or Krita. Keep the background white and lines crisp.
3. Export PNG at 300 DPI or higher at the final placed dimensions. For a full-page 8.5 x 11 inch image, 2550 x 3300 pixels is the minimum target.
4. Record every file in the product's rights manifest before production.
5. Run the local ReportLab assembly script.
6. Inspect the PDF page-by-page and in KDP Print Previewer. The automated script is not a substitute for visual inspection.
7. Use Scribus for a designed cover, then calculate the exact full-wrap size using the final page count, paper type, and KDP cover template.

## Important: open source is not the same as free AI inference
Krita, Inkscape, GIMP, Scribus, ReportLab, and Pillow can be used without paying software license fees. A generative AI model still needs compute. Hosted inference may impose quotas, require paid credits, or change terms. Running models locally may require more RAM, storage, and GPU capability than an older laptop can provide.

Therefore:
- No paid API or credit-based generation is enabled.
- No service is described as unlimited or permanently free.
- Local generation is optional and must pass a hardware test first.
- If no genuinely free generation path is available, use original human-created vector/raster artwork rather than silently incurring costs.

## KDP print compliance
For 8.5 x 11 inch black-ink, white-paper interiors, verify current KDP page limits, margins, bleed, and image-resolution rules. For no-bleed books, KDP currently lists a 0.25 inch minimum outside margin and a 0.375 inch inside margin for 24–150 pages. Artwork should be at least 300 DPI. Recheck the official KDP page before every release:
https://kdp.amazon.com/en_US/help/topic/G201857950
https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
