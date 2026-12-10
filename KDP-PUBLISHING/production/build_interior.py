#!/usr/bin/env python3
"""Assemble a simple single-sided colouring-book interior PDF.

Requires free packages: reportlab and Pillow.
Only accepts assets whose manifest rights_status is 'verified'.
Does not generate artwork or publish to KDP.
"""
import argparse
import csv
import json
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import inch
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

def read_manifest(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    required = {"filename", "caption", "source_id", "rights_status", "creation_type"}
    if not rows or not required.issubset(rows[0].keys()):
        raise ValueError(f"Manifest must contain columns: {', '.join(sorted(required))}")
    for row in rows:
        if row["rights_status"].strip().lower() != "verified":
            raise ValueError(f"Rights not verified for {row['filename']}; refusing to assemble.")
        if not row["source_id"].strip():
            raise ValueError(f"Missing source_id for {row['filename']}.")
    return rows

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spec", type=Path, required=True)
    p.add_argument("--assets-dir", type=Path, required=True)
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    width, height = spec.get("trim_inches", [8.5, 11])
    width, height = float(width) * inch, float(height) * inch
    if (round(width / inch, 2), round(height / inch, 2)) != (8.5, 11.0):
        raise ValueError("This first version supports 8.5 x 11 inch trim only.")
    if spec.get("interior") != "black_ink_white_paper":
        raise ValueError("This first version supports black ink on white paper only.")
    rows = read_manifest(args.manifest)
    validated = []
    for row in rows:
        path = args.assets_dir / row["filename"]
        if not path.is_file():
            raise FileNotFoundError(path)
        with Image.open(path) as im:
            if im.format not in ("PNG", "JPEG"):
                raise ValueError(f"{path.name}: use PNG or JPEG.")
            if im.width < 2550 or im.height < 3300:
                raise ValueError(f"{path.name}: {im.width}x{im.height}; minimum 2550x3300 px for 300-DPI full-page art.")
            validated.append((path, row))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(args.output), pagesize=(width, height), pageCompression=1)

    # Title page
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height*0.62, spec["title"][:90])
    c.setFont("Helvetica", 12)
    c.drawCentredString(width/2, height*0.56, "An original colouring collection")
    c.showPage()

    # Usage / publisher information page
    c.setFont("Helvetica-Bold", 16)
    c.drawString(0.65*inch, height-0.9*inch, "About this book")
    c.setFont("Helvetica", 10)
    c.drawString(0.65*inch, height-1.2*inch, "Colour with pencils, crayons, or markers.")
    c.drawString(0.65*inch, height-1.42*inch, "A separate blank page follows each illustration.")
    c.showPage()

    margin = 0.45 * inch
    for path, row in validated:
        with Image.open(path) as im:
            im = im.convert("RGB")
            iw, ih = im.size
            scale = min((width-2*margin)/iw, (height-2*margin)/ih)
            dw, dh = iw*scale, ih*scale
            x, y = (width-dw)/2, (height-dh)/2
            c.drawImage(ImageReader(im), x, y, width=dw, height=dh, preserveAspectRatio=True, mask="auto")
        if row.get("caption", "").strip():
            c.setFont("Helvetica", 8)
            c.drawCentredString(width/2, 0.45*inch, row["caption"].strip()[:120])
        c.showPage()
        # Blank reverse side to reduce marker bleed-through.
        c.showPage()

    # KDP paperback manuscripts need an even page count; add a blank page if needed.
    current_pages = 2 + len(validated)*2 + 1
    if current_pages % 2:
        c.showPage()
    c.setFont("Helvetica-Bold", 14)
    c.drawString(0.65*inch, height-0.9*inch, "Thank you for colouring")
    c.setFont("Helvetica", 9)
    c.drawString(0.65*inch, height-1.2*inch, "Please share feedback with the publisher.")
    c.showPage()
    c.save()
    print(f"Created draft interior: {args.output}")
    final_pages = 2 + len(validated)*2 + 1
    if final_pages % 2:
        final_pages += 1
    print(f"PDF pages: {final_pages}")
    print("REVIEW REQUIRED: inspect all pages and validate margins, bleed, page count, rights, and KDP Print Previewer.")

if __name__ == "__main__":
    main()
