#!/usr/bin/env python3
"""Validate task records and emit bounded plans; never execute task instructions."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "tasks" / "records"
QUEUE = ROOT / "tasks" / "QUEUE.md"
STATUSES = {"PROPOSED", "READY", "IN_PROGRESS", "REVIEW", "APPROVED", "DONE", "BLOCKED", "CANCELLED"}
PRIORITIES = {"P0", "P1", "P2", "P3"}
REQUIRED_SECTIONS = (
    "Objective", "Scope", "Out of scope", "Inputs and dependencies",
    "Acceptance criteria", "Verification", "Approval gates", "Result", "Evidence",
)


def field(text: str, name: str) -> str | None:
    match = re.search(rf"(?mi)^- \*\*{re.escape(name)}:\*\*\s*(.*?)\s*$", text)
    return match.group(1).strip() if match else None


def section(text: str, name: str) -> str:
    match = re.search(
        rf"(?ms)^## {re.escape(name)}\s*\n(.*?)(?=^## |\Z)", text
    )
    return match.group(1).strip() if match else ""


def validate_record(path: Path) -> list[str]:
    errors: list[str] = []
    content = path.read_text(encoding="utf-8")
    heading = re.match(r"(?m)^# (TASK-\d{3,}) — [^\n]+$", content)
    task_id = heading.group(1) if heading else None
    if not task_id:
        errors.append("heading must use '# TASK-NNN — Title'")
    elif path.stem != task_id:
        errors.append(f"filename must be {task_id}.md")
    status = field(content, "Status")
    if status not in STATUSES:
        errors.append("Status must be a recognised task lifecycle value")
    priority = field(content, "Priority")
    if priority not in PRIORITIES:
        errors.append("Priority must be P0, P1, P2, or P3")
    for name in ("Owner", "Budget ceiling", "Risk"):
        if not field(content, name):
            errors.append(f"missing {name} metadata")
    if field(content, "Budget ceiling") != "AED 0":
        errors.append("budget ceiling must be AED 0 under current policy")
    for name in REQUIRED_SECTIONS:
        if not section(content, name):
            errors.append(f"missing or empty section: {name}")
    if not re.search(r"(?m)^- \[ \] User approval required before external side effects$", content):
        if not re.search(r"(?m)^- \[[xX]\] User approval required before external side effects$", content):
            errors.append("explicit external-side-effect approval gate is required")
    return errors


def queue_ids() -> list[str]:
    if not QUEUE.is_file():
        raise ValueError("tasks/QUEUE.md is missing")
    text = QUEUE.read_text(encoding="utf-8")
    return re.findall(r"(?m)^\|\s*(TASK-\d{3,})\s*\|", text)


def audit_queue() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    records = sorted(RECORDS.glob("TASK-*.md")) if RECORDS.exists() else []
    ids = [path.stem for path in records]
    if len(ids) != len(set(ids)):
        errors.append("duplicate task record IDs found")
    for path in records:
        problems = validate_record(path)
        errors.extend(f"{path.relative_to(ROOT)}: {problem}" for problem in problems)
    try:
        listed = queue_ids()
    except ValueError as exc:
        return errors + [str(exc)], ids
    if sorted(listed) != sorted(ids):
        errors.append("queue task IDs do not exactly match task record files")
    return errors, ids


def make_plan(path: Path) -> dict[str, object]:
    content = path.read_text(encoding="utf-8")
    problems = validate_record(path)
    if problems:
        raise ValueError("; ".join(problems))
    task_id = re.match(r"^# (TASK-\d{3,})", content).group(1)
    status = field(content, "Status")
    objective = section(content, "Objective")
    scope = section(content, "Scope")
    acceptance = [
        re.sub(r"^\s*-\s*\[[ xX]\]\s*", "", line).strip()
        for line in section(content, "Acceptance criteria").splitlines()
        if re.match(r"^\s*-\s*\[[ xX]\]\s+", line)
    ]
    gates = [
        line.strip("- ").strip()
        for line in section(content, "Approval gates").splitlines()
        if line.strip().startswith("-")
    ]
    return {
        "task_id": task_id,
        "status": status,
        "budget_ceiling": field(content, "Budget ceiling"),
        "execution_mode": "PLAN_ONLY",
        "objective": objective,
        "scope": scope,
        "steps": [
            "Confirm task record and queue consistency.",
            "Re-audit the affected repository paths before any edit.",
            "Break the objective into small, reversible changes on the authorised feature branch.",
            "Run only bounded, offline validation and tests.",
            "Compare results with the acceptance criteria and retain evidence.",
            "Prepare a review summary; stop at every approval gate.",
        ],
        "acceptance_criteria": acceptance,
        "approval_gates": gates,
        "side_effects_executed": False,
        "note": "This planner does not run shell commands from task text, call external services, spend money, merge, deploy, publish, or change permissions.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("audit", help="validate all task records and queue consistency")
    plan_parser = sub.add_parser("plan", help="emit a safe plan for one task record")
    plan_parser.add_argument("task_id", help="task ID, e.g. TASK-001")
    plan_parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    args = parser.parse_args()

    if args.command == "audit":
        errors, ids = audit_queue()
        print("Task queue audit: " + ("PASS" if not errors else "FAIL"))
        print(f"- Task records: {len(ids)}")
        for error in errors:
            print(f"- ERROR: {error}")
        return 0 if not errors else 1

    path = RECORDS / f"{args.task_id}.md"
    if not path.is_file():
        print(f"Task record not found: {args.task_id}", file=sys.stderr)
        return 2
    try:
        plan = make_plan(path)
    except (ValueError, AttributeError) as exc:
        print(f"Cannot plan task: {exc}", file=sys.stderr)
        return 1
    if args.format == "json":
        print(json.dumps(plan, indent=2))
    else:
        print(f"# Execution plan — {plan['task_id']}")
        print(f"**Status:** {plan['status']}  ")
        print(f"**Budget:** {plan['budget_ceiling']}  ")
        print("**Mode:** PLAN ONLY")
        print(f"\n## Objective\n{plan['objective']}")
        print(f"\n## Scope\n{plan['scope']}")
        print("\n## Steps")
        for index, step in enumerate(plan["steps"], 1):
            print(f"{index}. {step}")
        print("\n## Acceptance criteria")
        for item in plan["acceptance_criteria"]:
            print(f"- {item}")
        print("\n## Approval gates")
        for item in plan["approval_gates"]:
            print(f"- {item}")
        print(f"\n> {plan['note']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
