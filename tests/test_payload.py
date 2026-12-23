"""Offline checks for the standalone mock payload CLI."""

import json
import subprocess
import sys
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills" / "audit-ai-request-payload"


def run_cli(source):
    return subprocess.run(
        [sys.executable, "scripts/check_payload.py"], cwd=SKILL,
        input=source, capture_output=True, text=True,
    )


class PayloadTests(unittest.TestCase):
    def setUp(self):
        example = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("```json\n")[1]
        self.data = json.loads(example.split("```")[0])

    def test_documented_fixture(self):
        result = run_cli(json.dumps(self.data))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Marker checks passed for 2 hops.\n")
        self.assertFalse(result.stderr)

    def test_single_hop(self):
        self.data["requests"].pop()
        self.data["checks"].pop()
        result = run_cli(json.dumps(self.data))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Marker checks passed for 1 hop.\n")

    def test_missing_and_leaked_across_hops(self):
        self.data["requests"][0]["body"] = {}
        self.data["requests"][1]["messages"].append({"private_name": "Extra ROUTE_B"})
        result = run_cli(json.dumps(self.data))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout.splitlines(), [
            "Hop 1 include marker 1 missing", "Hop 2 exclude marker 1 found",
        ])
        self.assertFalse(result.stderr)

    def test_nested_key_and_escaped_unicode(self):
        data = {"checks": [{"include": ["café"], "exclude": ["HIDDEN"]}],
                "requests": [[{"HIDDEN_label": ["café"]}]]}
        result = run_cli(json.dumps(data))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "Hop 1 exclude marker 1 found\n")

    def test_rejects_invalid_or_incomplete_capture(self):
        for override in [
            {"checks": [], "requests": []}, {"requests": [{}]}, {"requests": [None]},
            {"checks": [{"include": [], "exclude": []}]},
            {"checks": [{"include": "X", "exclude": []}]},
            {"checks": [{"include": ["Y"], "exclude": ["YX"]}]},
            {"checks": [{"include": ["X"], "exlude": ["Y"]}]},
            {"checks": [{"include": [" "], "exclude": []}]},
            {"checks": [{"include": [42], "exclude": []}]},
        ]:
            data = {"checks": [{"include": ["X"], "exclude": []}],
                    "requests": [{"private_name": "X"}]}
            with self.subTest(override=override):
                result = run_cli(json.dumps({**data, **override}))
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertNotIn("private_name", result.stderr)

    def test_missing_hop_duplicate_fields_non_json_and_parse_errors(self):
        self.data["requests"].pop()
        for source in [
            json.dumps(self.data),
            '{"checks":[{"include":["X"],"exclude":["Y"]}],'
            '"requests":[{"private_name":"Y","private_name":"X"}]}',
            '{"checks":[{"include":["X"],"exclude":[]}],'
            '"requests":[{"private_name":"X","other":NaN}]}',
            '{"private_name":',
        ]:
            result = run_cli(source)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertNotIn("private_name", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
