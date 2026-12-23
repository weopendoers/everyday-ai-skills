"""Check the standalone backup comparator against synthetic snapshots."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "test-backup-roundtrip"
          / "scripts" / "compare_records.py")
BASE = [{"id": "hidden-id", "hidden-field": "hidden-value"}]


class BackupTests(unittest.TestCase):
    def compare(self, left, right, status, message):
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory) / f"hidden-path-{n}.json" for n in range(2)]
            for path, data in zip(paths, (left, right)):
                if data is not None:
                    path.write_text(data if isinstance(data, str) else json.dumps(data),
                                    encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), *paths],
                                    capture_output=True, text=True)
            output = result.stdout + result.stderr
            self.assertEqual(result.returncode, status, output)
            self.assertIn(message, output)
            self.assertNotIn("hidden-", output)
            self.assertNotIn("Traceback", output)

    def test_records_and_fields_can_reorder(self):
        left = BASE + [{"id": 0, "x": 0.0}, {"id": "0", "x": False}]
        right = [{"x": False, "id": "0"}, {"x": 0, "id": 0}] + BASE
        self.compare(left, right, 0, "All records match")

    def test_missing_null_zero_and_false_stay_distinct(self):
        cases = [({}, {"x": None}, "gained restored field"),
                 ({"x": None}, {}, "missing after restore"),
                 ({"x": None}, {"x": 0}, "from null to number"),
                 ({"x": 0}, {"x": False}, "from number to boolean"),
                 ({"x": False}, {"x": None}, "from boolean to null")]
        for before, after, reason in cases:
            with self.subTest(reason=reason):
                self.compare([{"id": 1, "hidden-field": [before]}],
                             [{"id": 1, "hidden-field": [after]}], 1, reason)

    def test_changed_fields_and_nested_array_order(self):
        self.compare(BASE, [{"id": "hidden-id", "hidden-field": "changed"}],
                     1, "field 2 changed string value")
        self.compare([{"id": 1, "list": [1, 2]}], [{"id": 1, "list": [2, 1]}],
                     1, "field 2 / item 1 changed number value")
        self.compare('[{"id":1,"x":0.10000000000000001}]', '[{"id":1,"x":0.1}]',
                     1, "changed number value")

    def test_missing_or_unexpected_records(self):
        self.compare(BASE, [], 1, "Expected record 1 missing")
        self.compare(BASE, [{"id": "hidden-other"}], 1, "Expected record 1 missing")
        self.compare(BASE, BASE + [{"id": 2}], 1, "Unexpected restored record 2")

    def test_duplicate_ids_in_either_file(self):
        self.compare(BASE * 2, BASE, 2, "Expected records 1 and 2 have duplicate IDs")
        self.compare(BASE, BASE * 2, 2, "Restored records 1 and 2 have duplicate IDs")

    def test_invalid_input_cannot_pass_or_echo_contents(self):
        for value in [[], {"hidden-field": 1}, [None], [{}], [{"id": True}], [{"id": " "}],
                      '[{"id":1,"id":"hidden-id"}]', '[{"id":1,"x":NaN}]', 'hidden-error']:
            with self.subTest(value=value):
                self.compare(value, BASE, 2, "Expected")
        self.compare(BASE, None, 2, "Restored file could not be read")
