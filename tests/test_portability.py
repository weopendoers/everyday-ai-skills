"""Exercise the independent CSV relationship check with fictional inventory exports."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills" / "audit-data-portability"


class PortabilityTests(unittest.TestCase):
    def check(self, parent, child, expected, primary="id", foreign="receipt_id"):
        with tempfile.TemporaryDirectory() as directory:
            receipts = Path(directory) / "receipts.csv"
            items = Path(directory) / "items.csv"
            if parent is not None:
                receipts.write_bytes(parent.encode() if isinstance(parent, str) else parent)
            items.write_bytes(child.encode())
            result = subprocess.run(
                [sys.executable, "scripts/check_csv_links.py",
                 str(receipts), primary, str(items), foreign],
                cwd=SKILL, capture_output=True, text=True,
            )
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, expected, output)
        for hidden in [directory, "receipts.csv", "items.csv", "MARKER", "Traceback"]:
            self.assertNotIn(hidden, output)
        return output

    def test_bom_quoted_fields_and_repeated_references(self):
        parent = '\ufeffnote, ID \r\n"line\r\nbreak","MARKER,é"\r\nplain,007\r\n'
        child = '\ufeffreceipt_id,item\n"MARKER,é",A\n007,B\n007,C\n'
        self.assertIn("2 parent and 3 child records", self.check(parent, child, 0))

    def test_custom_headers_and_escaped_quote(self):
        self.check('group\n"MARKER""A"\n', 'reference\n"MARKER""A"\n',
                   0, primary="group", foreign="reference")

    def test_reports_every_key_violation_by_data_record(self):
        output = self.check(
            'id,description\nMARKER,"item\nlabel"\nMARKER,S\n ,T\n007,U\n',
            'receipt_id\n""\n7\nMARKER\n', 1,
        )
        self.assertIn("Parent record 2 repeats", output)
        self.assertIn("Parent record 3 has a blank", output)
        self.assertIn("Child record 1 has a blank", output)
        self.assertIn("Child record 2 has no matching", output)

    def test_ambiguous_or_missing_headers(self):
        for header in ["id,id", "id, ID ", "id,name,Name", "id,", "MARKER", "id,é,e\u0301"]:
            with self.subTest(header=header):
                row = "MARKER" + ",X" * header.count(",")
                self.check(f"{header}\n{row}\n", "receipt_id\nMARKER\n", 2)
        self.check("id\nMARKER\n", "receipt_id,Receipt_ID\nMARKER,X\n", 2)
        self.check("id\nMARKER\n", "other\nMARKER\n", 2)

    def test_unreadable_malformed_or_empty_export(self):
        for parent in [None, b"id\n\xff", "", "id\n", 'id\n"MARKER', "id\nMARKER,X\n"]:
            with self.subTest(parent=parent):
                self.check(parent, "receipt_id\nMARKER\n", 2)
        self.check("id\nMARKER\n", "receipt_id\n", 2)
