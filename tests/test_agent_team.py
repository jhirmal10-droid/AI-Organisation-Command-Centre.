"""Offline tests for the deterministic agent team."""

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("agent_team", ROOT / "scripts" / "agent_team.py")
AGENTS = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = AGENTS
SPEC.loader.exec_module(AGENTS)


class AgentTeamTests(unittest.TestCase):
    def test_chief_of_staff_reads_queue(self):
        result = AGENTS.chief_of_staff()
        self.assertEqual(result.status, "PASS")

    def test_policy_guardian_checks_read_only_boundary(self):
        result = AGENTS.policy_guardian()
        self.assertEqual(result.status, "PASS", result.detail)

    def test_quality_reviewer_checks_required_files(self):
        result = AGENTS.quality_reviewer()
        self.assertEqual(result.status, "PASS", result.detail)

    def test_reporting_analyst_reports_all_agents(self):
        findings = [
            AGENTS.Finding("A", "PASS", "ok"),
            AGENTS.Finding("B", "FAIL", "not ok"),
        ]
        report = AGENTS.reporting_analyst(findings)
        self.assertIn("1/2 agents passed", report)
        self.assertIn("FAIL", report)


if __name__ == "__main__":
    unittest.main()
