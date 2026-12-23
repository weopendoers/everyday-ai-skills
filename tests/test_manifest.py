"""Synthetic integrity and completeness checks."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/verify-clean-build/scripts/check_manifest.py"
SHA = hashlib.sha256(b"demo").hexdigest()


class ManifestTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.file = self.root / "file one"
        self.file.write_bytes(b"demo")
        self.manifest = self.root / "list"
        self.manifest.write_text(f"{SHA}  ./file one\n")

    def execute(self, expected, *args):
        result = subprocess.run([sys.executable, str(SCRIPT), str(self.root), "list", *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        return json.loads(result.stdout) if expected != 2 else None

    def test_coverage(self):
        self.assertEqual(self.execute(0)["verified"], 1)
        (self.root / "extra").touch()
        self.assertEqual(self.execute(1)["unlisted"], ["extra"])
        self.assertEqual(self.execute(0, "--exclude", "extra")["excluded"], ["extra", "list"])
        self.execute(2, "--exclude", "file one")

    def test_changed_and_missing(self):
        self.file.write_bytes(b"changed")
        self.manifest.write_text(f"{SHA} *file one\n{SHA}  missing\n")
        result = self.execute(1)
        self.assertEqual(result["verified"], 0)
        self.assertEqual(result["mismatch"], ["file one"])
        self.assertEqual(result["missing"], ["missing"])

    def test_invalid_input(self):
        for text in ("", "bad", f"{SHA}  ../other", f"{SHA}  /absolute", f"{SHA}  list",
                     f"{SHA}  file one\n{SHA}  ./file one"):
            with self.subTest(text=text):
                self.manifest.write_text(text)
                self.execute(2)

    def test_link(self):
        (self.root / "alias").symlink_to(self.file)
        self.execute(2)
