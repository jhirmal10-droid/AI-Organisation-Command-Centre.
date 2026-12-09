"""Tests for adaptive hardware profiling and model selection."""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("hardware_profile", ROOT / "scripts" / "hardware_profile.py")
HW = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = HW
SPEC.loader.exec_module(HW)

class HardwareProfileTests(unittest.TestCase):
    def test_linux_ram_detection_parses_meminfo(self):
        from unittest.mock import patch
        with patch("hardware_profile.platform.system", return_value="Linux"), \\
             patch("hardware_profile.Path.read_text", return_value="MemTotal: 16384000 kB"):
            self.assertEqual(HW.memory_gib(), 15.6)

    def test_older_low_memory_machine_uses_deterministic_mode(self):
        profile = {"tier": "minimal", "ram_gib": 3.5}
        self.assertEqual(HW.recommend_models(profile), [])

    def test_light_machine_gets_tiny_model(self):
        self.assertEqual(HW.recommend_models({"tier": "light"}), ["qwen2.5-coder:0.5b"])

    def test_8gb_machine_gets_small_model(self):
        self.assertEqual(HW.recommend_models({"tier": "balanced"}), [
            "qwen2.5-coder:1.5b", "qwen2.5-coder:0.5b"
        ])

    def test_newer_machine_gets_larger_options(self):
        self.assertEqual(HW.recommend_models({"tier": "high-performance"}), [
            "qwen2.5-coder:7b", "qwen2.5-coder:3b", "qwen2.5-coder:1.5b"
        ])

    def test_auto_uses_best_installed_compatible_model(self):
        profile = {"tier": "performance"}
        self.assertEqual(HW.resolve_model("auto", ["qwen2.5-coder:1.5b"], profile),
                         "qwen2.5-coder:1.5b")

    def test_auto_does_not_invent_uninstalled_model(self):
        self.assertIsNone(HW.resolve_model("auto", [], {"tier": "balanced"}))

    def test_explicit_model_is_preserved(self):
        self.assertEqual(HW.resolve_model("custom:tag", [], {"tier": "minimal"}), "custom:tag")

if __name__ == "__main__":
    unittest.main()
