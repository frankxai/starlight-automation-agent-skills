"""Check both sides of each public benchmark acceptance control."""

import importlib.util
from pathlib import Path
import unittest


PATH = (Path(__file__).resolve().parents[1] / "docs" /
        "awesome-agentic-intelligence" / "benchmark.py")
SPEC = importlib.util.spec_from_file_location("scout_benchmark", PATH)
BENCHMARK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BENCHMARK)


class BenchmarkTests(unittest.TestCase):
    def test_controls(self):
        for case in BENCHMARK.read_json(PATH.with_name("fixtures.json"))["fixtures"]:
            with self.subTest(case=case["id"]):
                self.assertTrue(BENCHMARK.score(case, case["positive_control"])["accepted"])
                self.assertFalse(BENCHMARK.score(case, case["negative_control"])["accepted"])

    def test_missing_expected_null_is_distinguished_from_explicit_null(self):
        fixture = {"mandatory": {"audio_findings": None}}
        self.assertFalse(BENCHMARK.score(fixture, {})["accepted"])
        self.assertTrue(BENCHMARK.score(fixture, {"audio_findings": None})["accepted"])

    def test_boolean_does_not_match_numeric_field(self):
        fixture = {"mandatory": {"output_records": 1}}
        self.assertFalse(BENCHMARK.score(fixture, {"output_records": True})["accepted"])


if __name__ == "__main__":
    unittest.main()
