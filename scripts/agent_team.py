#!/usr/bin/env python3
"""Run bounded, read-only repository agents; Python standard library only."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / "tasks" / "QUEUE.md"
POLICY = ROOT / "docs" / "AUTONOMY_POLICY.md"
APPROVALS = ROOT / "orchestration" / "APPROVAL_MATRIX.md"
WORKFLOW = ROOT / ".github" / "workflows" / "guarded-audit.yml"
REQUIRED = (
    "README.md",
    "agents/README.md",
    "docs/AGENT_CATALOG.md",
    "docs/AUTONOMY_POLICY.md",
    "docs/OPERATING_POLICY.md",
    "docs/ARCHITECTURE.md",
    "orchestration/WORKFLOW.md",
    "orchestration/APPROVAL_MATRIX.md",
    "tasks/QUEUE.md",
    "reports/DAILY_REPORT_TEMPLATE.md",
    "scripts/guarded_audit.py",
)


@dataclass
class Finding:
    agent: str
    status: str
    detail: str


def run_audit() -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "guarded_audit.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    return result.returncode, (result.stdout + result.stderr).strip()


def chief_of_staff() -> Finding:
    if not QUEUE.is_file():
        return Finding("Chief of Staff", "FAIL", "Task queue file is missing.")
    content = QUEUE.read_text(encoding="utf-8")
    if "Queue state:" not in content or "Intake rule" not in content:
        return Finding("Chief of Staff", "FAIL", "Task queue lacks its state or intake contract.")
    accepted = sum(bool(re.match(r"^\|\s*[A-Z]+-\d+\s*\|", line)) for line in content.splitlines())
    return Finding("Chief of Staff", "PASS", f"Queue contract present; {accepted} explicitly identified task row(s). No task was created or modified.")


def repository_auditor() -> Finding:
    code, output = run_audit()
    return Finding("Repository Auditor", "PASS" if code == 0 else "FAIL", output or f"Audit exited {code}.")


def policy_guardian() -> Finding:
    required_phrases = {
        POLICY: ("Guarded", "AED 0", "merging", "publishing", "destructive"),
        APPROVALS: ("Explicit user approval", "paid credits", "external messages"),
    }
    problems = []
    for path, phrases in required_phrases.items():
        if not path.is_file():
            problems.append(f"Missing policy file: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        for phrase in phrases:
            if phrase.casefold() not in text.casefold():
                problems.append(f"{path.relative_to(ROOT)} missing policy phrase: {phrase}")
    if not WORKFLOW.is_file():
        problems.append("Workflow file is missing.")
    else:
        workflow = WORKFLOW.read_text(encoding="utf-8")
        if not re.search(r"(?m)^permissions:\s*\n\s+contents:\s*read\s*$", workflow):
            problems.append("Workflow must declare contents: read only.")
        if re.search(r"(?m)^\s*(contents|actions|pull-requests):\s*(write|read-write)\s*$", workflow):
            problems.append("Workflow contains a write permission.")
        if re.search(r"(?m)^\s+schedule:", workflow):
            problems.append("Recurring schedule is not permitted by this pipeline.")
    return Finding("Policy Guardian", "FAIL" if problems else "PASS", "; ".join(problems) if problems else "Guarded budget, approval gates, and read-only workflow permissions are present.")


def quality_reviewer() -> Finding:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        return Finding("Quality Reviewer", "FAIL", "Missing required artefacts: " + ", ".join(missing))
    try:
        compile((ROOT / "scripts" / "guarded_audit.py").read_text(encoding="utf-8"), "guarded_audit.py", "exec")
        compile(Path(__file__).read_text(encoding="utf-8"), "agent_team.py", "exec")
    except SyntaxError as exc:
        return Finding("Quality Reviewer", "FAIL", f"Python syntax error: {exc}")
    return Finding("Quality Reviewer", "PASS", f"All {len(REQUIRED)} required governance and automation artefacts exist; Python sources compile.")


def reporting_analyst(findings: list[Finding]) -> str:
    passed = sum(item.status == "PASS" for item in findings)
    failed = len(findings) - passed
    lines = [
        "## Guarded Agent Team — Run Report",
        "",
        f"**Result:** {'PASS' if failed == 0 else 'FAIL'} — {passed}/{len(findings)} agents passed.",
        "**Scope:** This repository only. **Budget:** AED 0. **Mode:** Read-only.",
        "",
        "| Agent | Result | Findings |",
        "|---|---|---|",
    ]
    for item in findings:
        detail = item.detail.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {item.agent} | {item.status} | {detail} |")
    lines += [
        "",
        "The agents are deterministic repository checks, not LLM workers. They did not edit repository files, use secrets, access external services, merge, deploy, publish, or spend money.",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("text", "markdown"), default="text")
    args = parser.parse_args()
    findings = [
        chief_of_staff(),
        repository_auditor(),
        policy_guardian(),
        quality_reviewer(),
    ]
    report = reporting_analyst(findings)
    print(report if args.format == "markdown" else report.replace("|", " | "))
    return 0 if all(item.status == "PASS" for item in findings) else 1


if __name__ == "__main__":
    sys.exit(main())
