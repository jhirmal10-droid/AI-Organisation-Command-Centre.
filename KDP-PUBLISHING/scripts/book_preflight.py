#!/usr/bin/env python3
"""Dependency-free metadata and rights-manifest preflight for a KDP book spec."""
import argparse
import json
from pathlib import Path

REQUIRED = ("title", "audience", "marketplace", "trim_inches", "page_count", "interior", "assets")

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, type=Path)
    args = parser.parse_args()
    data = json.loads(args.spec.read_text(encoding="utf-8"))
    errors = []
    for key in REQUIRED:
        if key not in data or data[key] in (None, "", []):
            errors.append(f"Missing required field: {key}")
    if data.get("marketplace") not in (None, "Amazon.com"):
        errors.append("This configuration currently targets Amazon.com only.")
    pages = data.get("page_count")
    if pages is not None and (not isinstance(pages, int) or not 24 <= pages <= 828):
        errors.append("Paperback page_count must be an integer from 24 to 828.")
    trim = data.get("trim_inches")
    if trim is not None and (not isinstance(trim, list) or len(trim) != 2 or not all(isinstance(x, (int, float)) and x > 0 for x in trim)):
        errors.append("trim_inches must be [width, height] in inches.")
    assets = data.get("assets", [])
    if not isinstance(assets, list):
        errors.append("assets must be a list.")
    else:
        for index, asset in enumerate(assets, 1):
            for field in ("filename", "creator", "source_url", "license", "commercial_use", "creation_type"):
                if not asset.get(field):
                    errors.append(f"Asset {index}: missing {field}.")
            if asset.get("commercial_use") != "yes":
                errors.append(f"Asset {index}: commercial_use must be 'yes'; unresolved rights block release.")
    if data.get("contains_ai_generated_content") is True and not data.get("kdp_ai_disclosure_required"):
        errors.append("AI-generated content requires an explicit KDP disclosure decision.")
    if errors:
        print("PREFLIGHT: BLOCKED")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("PREFLIGHT: METADATA AND RIGHTS FIELDS PASSED")
    print("Human PDF inspection, KDP preview, live print-cost check, and owner approval are still mandatory.")

if __name__ == "__main__":
    main()
