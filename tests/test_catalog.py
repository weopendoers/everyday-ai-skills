"""Check validation failures in temporary copies of the catalog."""

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        source = Path(__file__).resolve().parents[1]
        (self.root / "scripts").mkdir()
        shutil.copy(source / "scripts/catalog.rb", self.root / "scripts")
        self.folder = self.root / "skills/check-example"
        self.folder.mkdir(parents=True)
        self.entry = self.folder / "SKILL.md"
        self.entry.write_text(
            "---\nname: check-example\ndescription: Check examples.\n"
            "metadata:\n  category: Testing\n---\n# Check examples\n"
            "## Inputs\nData\n## Procedure\nCompare\n## Verdict\nPass\n## Example\nOne\n"
        )

    def catalog(self, *args, ok=True):
        result = subprocess.run(["ruby", "scripts/catalog.rb", *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stderr

    def test_regeneration_and_read_only_check(self):
        self.catalog("--write")
        path = self.root / "CATALOG.md"
        before = path.read_bytes()
        self.catalog()
        self.entry.write_text(self.entry.read_text().replace("Check examples.", "New purpose."))
        self.assertIn("Stale", self.catalog(ok=False))
        self.assertEqual(path.read_bytes(), before)
        self.catalog("--write")
        self.assertIn("New purpose.", path.read_text())
        self.catalog()

    def test_invalid_entry(self):
        original = self.entry.read_text()
        for old, replacement in [("check-example", "mismatch"), ("## Verdict", "## Other"),
                                 ("category:", "group:"), ("Check examples.", "''")]:
            with self.subTest(old=old):
                self.entry.write_text(original.replace(old, replacement))
                self.catalog("--write", ok=False)

    def test_resource_must_travel_with_skill(self):
        self.entry.write_text(self.entry.read_text() + "[Fixture](fixture.txt)\n")
        link = self.folder / "fixture.txt"
        self.catalog("--write", ok=False)
        link.symlink_to(self.root / "scripts/catalog.rb")
        self.catalog("--write", ok=False)
        link.unlink()
        link.write_text("synthetic")
        self.catalog("--write")

    def test_private_patterns_in_resources_are_rejected_without_echoing(self):
        fixture = self.folder / "example.md"
        for value in ["synthetic@example.invalid", "/home/synthetic/data",
                      "C:\\Users\\synthetic\\data", "-----BEGIN PRIVATE KEY-----"]:
            with self.subTest(value=value):
                fixture.write_text(value)
                self.assertNotIn(value, self.catalog("--write", ok=False))

    def test_scripts_need_instructions_and_catalog_links(self):
        scripts = self.folder / "scripts"
        scripts.mkdir()
        (scripts / "demo.py").write_text("print('sample')")
        self.catalog("--write", ok=False)
        self.entry.write_text(self.entry.read_text() + "[Run](scripts/demo.py)\n")
        self.catalog("--write")
        self.assertIn("skills/check-example/scripts/demo.py", (self.root / "CATALOG.md").read_text())
