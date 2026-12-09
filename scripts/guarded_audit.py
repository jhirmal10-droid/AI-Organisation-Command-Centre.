#!/usr/bin/env python3
"""Read-only repository integrity audit using only the Python standard library."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_PATHS = (
    "README.md",
    "docs/ARCHITECTURE.md",
    "docs/OPERATING_POLICY.md",
    "docs/AUTONOMY_POLICY.md",
    "docs/AGENT_CATALOG.md",
    "docs/ROADMAP.md",
    "orchestration/APPROVAL_MATRIX.md",
    "orchestration/WORKFLOW.md",
    "reports/DAILY_REPORT_TEMPLATE.md",
    "tasks/QUEUE.md",
    "dashboard/index.html",
)
LINK_PATTERN = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
FENCE_PATTERN = re.compile(r"^\s*```.*?^\s*```\s*$", re.MULTILINE | re.DOTALL)


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and ".venv" not in path.parts
    )


def check_required_paths() -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_PATHS:
        if not (ROOT / relative).is_file():
            errors.append(f"Missing required file: {relative}")
    return errors


def check_markdown_links() -> list[str]:
    errors: list[str] = []
    for source in markdown_files():
        text = source.read_text(encoding="utf-8")
        text = FENCE_PATTERN.sub("", text)
        for raw_target in LINK_PATTERN.findall(text):
            target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            decoded_path = unquote(parsed.path)
            if decoded_path.startswith("/"):
                candidate = ROOT / decoded_path.lstrip("/")
            else:
                candidate = source.parent / decoded_path
            candidate = candidate.resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(
                    f"{source.relative_to(ROOT)}: link escapes repository: {target}"
                )
                continue
            if not candidate.exists():
                errors.append(
                    f"{source.relative_to(ROOT)}: broken local link: {target}"
                )
    return errors


def main() -> int:
    errors = check_required_paths() + check_markdown_links()
    if errors:
        print("Guarded repository audit: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Guarded repository audit: PASS")
    print(f"- Required files checked: {len(REQUIRED_PATHS)}")
    print(f"- Markdown files checked: {len(markdown_files())}")
    print("- Local Markdown links: all targets exist within the repository")
    print("- Mode: read-only; no network, secrets, or repository writes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
