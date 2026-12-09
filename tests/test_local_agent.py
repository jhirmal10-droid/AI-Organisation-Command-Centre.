"""Offline tests for the supervised local LLM agent safety boundary."""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("local_agent", ROOT / "scripts" / "local_agent.py")
AGENT = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = AGENT
SPEC.loader.exec_module(AGENT)

class LocalAgentSafetyTests(unittest.TestCase):
    def test_allowed_source_paths(self):
        self.assertEqual(AGENT.safe_path("scripts/example.py"), "scripts/example.py")
        self.assertEqual(AGENT.safe_path("tests/test_example.py"), "tests/test_example.py")
        self.assertEqual(AGENT.safe_path("README.md"), "README.md")

    def test_protected_paths_are_rejected(self):
        paths = (
            "../outside.py", "/tmp/outside.py", ".env",
            ".github/workflows/deploy.yml", "tasks/QUEUE.md",
            "docs/AUTONOMY_POLICY.md", "scripts/local_agent.py",
            "secrets/private.pem", "dashboard/index.html",
            "scripts/.env", "docs/client_secret.md", "scripts/api_token.py",
        )
        for path in paths:
            with self.subTest(path=path), self.assertRaises(AGENT.AgentError):
                AGENT.safe_path(path)

    def test_windows_separators_are_rejected(self):
        with self.assertRaises(AGENT.AgentError):
            AGENT.safe_path(r"scripts\evil.py")

    def test_json_must_be_an_object(self):
        self.assertEqual(AGENT.object_json('{"ok": true}'), {"ok": True})
        with self.assertRaises(AGENT.AgentError):
            AGENT.object_json('["not", "an object"]')

    def test_unapproved_root_is_rejected(self):
        with self.assertRaises(AGENT.AgentError):
            AGENT.safe_path("orchestration/APPROVAL_MATRIX.md")

    def test_static_review_parses_without_executing_generated_code(self):
        results = AGENT.static_review([{
            "path": "scripts/proposal.py",
            "content": "raise RuntimeError('must not execute')",
        }])
        self.assertEqual(results[0]["status"], "STATIC_PASS")

    def test_static_review_flags_python_syntax_errors(self):
        results = AGENT.static_review([{
            "path": "scripts/proposal.py",
            "content": "def broken(:",
        }])
        self.assertEqual(results[0]["status"], "FAIL")

    def test_remote_ollama_endpoint_is_rejected(self):
        from unittest.mock import patch
        with patch.dict("os.environ", {"OLLAMA_HOST": "http://example.com:11434"}):
            with self.assertRaises(AGENT.AgentError):
                AGENT.ollama("model", [])
            with self.assertRaises(AGENT.AgentError):
                AGENT.installed_models()

if __name__ == "__main__":
    unittest.main()
