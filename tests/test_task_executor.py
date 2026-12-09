"""Offline tests for task record validation and safe planning."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("task_executor", ROOT / "scripts" / "task_executor.py")
TASKS = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = TASKS
SPEC.loader.exec_module(TASKS)


VALID = """# TASK-999 — Example task

- **Status:** READY
- **Priority:** P2
- **Owner:** Test Owner
- **Created:** 2026-12-09
- **Budget ceiling:** AED 0
- **Risk:** Low

## Objective
Test objective.

## Scope
Test scope.

## Out of scope
No external side effects.

## Inputs and dependencies
- None.

## Acceptance criteria
- [ ] A testable outcome.

## Verification
Run offline tests.

## Approval gates
- [x] User approval required before external side effects
- [x] User approval required before merge, publish, deploy, spend, permission change, or destructive action as applicable

## Result
Not started.

## Evidence
None.
"""


class TaskExecutorTests(unittest.TestCase):
    def test_valid_record_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "TASK-999.md"
            path.write_text(VALID, encoding="utf-8")
            self.assertEqual(TASKS.validate_record(path), [])

    def test_nonzero_budget_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "TASK-999.md"
            path.write_text(VALID.replace("AED 0", "AED 10"), encoding="utf-8")
            self.assertTrue(any("budget ceiling must be AED 0" in item for item in TASKS.validate_record(path)))

    def test_missing_section_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "TASK-999.md"
            path.write_text(VALID.replace("## Verification\nRun offline tests.\n\n", ""), encoding="utf-8")
            self.assertTrue(any("Verification" in item for item in TASKS.validate_record(path)))

    def test_plan_is_explicitly_plan_only(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "TASK-999.md"
            path.write_text(VALID, encoding="utf-8")
            plan = TASKS.make_plan(path)
            self.assertEqual(plan["execution_mode"], "PLAN_ONLY")
            self.assertFalse(plan["side_effects_executed"])
            self.assertIn("does not run", plan["note"])

    def test_queue_ids_match_records(self):
        original_records, original_queue = TASKS.RECORDS, TASKS.QUEUE
        try:
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                records = root / "records"
                records.mkdir()
                (records / "TASK-999.md").write_text(VALID, encoding="utf-8")
                queue = root / "QUEUE.md"
                queue.write_text("| TASK-999 | Example |\n", encoding="utf-8")
                TASKS.RECORDS, TASKS.QUEUE = records, queue
                errors, ids = TASKS.audit_queue()
                self.assertEqual(ids, ["TASK-999"])
                self.assertEqual(errors, [])
                queue.write_text("| TASK-998 | Mismatch |\n", encoding="utf-8")
                errors, _ = TASKS.audit_queue()
                self.assertTrue(any("do not exactly match" in item for item in errors))
        finally:
            TASKS.RECORDS, TASKS.QUEUE = original_records, original_queue


if __name__ == "__main__":
    unittest.main()
