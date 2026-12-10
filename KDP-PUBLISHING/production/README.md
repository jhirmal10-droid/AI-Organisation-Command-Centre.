# Automated book factory

The first production release is a local, free-to-run assembly and preflight tool. It does not generate illustrations, access KDP, or publish anything.

## Setup
Python 3.10+ is required. Install the free, open-source dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install reportlab pillow
```

## Build an interior
Prepare a folder of original, commercially cleared PNG/JPEG illustrations. Use one image per colouring page. Recommended image size: 2550 x 3300 px or higher for an 8.5 x 11 inch, 300-DPI page.

Create a CSV with columns:
`filename,caption,source_id,rights_status,creation_type`

Every row must have rights_status=`verified`. Unknown or pending rights are rejected.

```bash
python KDP-PUBLISHING/production/build_interior.py \
  --spec KDP-PUBLISHING/products/ancient-civilizations/book-spec.json \
  --assets-dir KDP-PUBLISHING/products/ancient-civilizations/artwork \
  --manifest KDP-PUBLISHING/products/ancient-civilizations/assets.csv \
  --output KDP-PUBLISHING/products/ancient-civilizations/interior-draft.pdf
```

The script inserts a title page, instructions, one artwork page followed by a blank reverse for each image, and a final notes page. It is a draft generator: inspect every page and confirm KDP's current page-count and margin requirements before use.

No illustration is bundled. The publisher must create or supply original artwork and document rights.
