"""Local Git graph fixtures for the outgoing history checker."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "review-outgoing-commits"
          / "scripts" / "review_outgoing.py")


class OutgoingTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        GIT_ALLOW_PROTOCOL="", GIT_TEMPLATE_DIR="")
        for role in ("AUTHOR", "COMMITTER"):
            self.env[f"GIT_{role}_NAME"] = "Synthetic"
            self.env[f"GIT_{role}_EMAIL"] = "fixture"
            self.env[f"GIT_{role}_DATE"] = "2001-01-01T00:00:00Z"
        self.git("init", "-q")
        self.base = self.commit("base")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo,
                                       env=self.env, text=True).strip()

    def commit(self, path, *parents):
        file = self.repo / path
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text("sample", encoding="utf-8")
        self.git("add", "--", path)
        return self.git("commit-tree", self.git("write-tree"), *parents, "-m", "")

    def review(self, target, source, status=0):
        index = self.git("ls-files", "--stage")
        result = subprocess.run([sys.executable, str(SCRIPT), target, source], env=self.env,
                                cwd=self.repo, text=True, capture_output=True)
        self.assertEqual(self.git("ls-files", "--stage"), index)
        self.assertEqual(self.git("for-each-ref"), "")
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        for word in ["Synthetic", "fixture", "Traceback"]:
            self.assertNotIn(word, result.stdout + result.stderr)
        if status == 2:
            self.assertFalse(result.stdout)
            return result.stderr
        return json.loads(result.stdout)

    def test_removed_workflow_and_unusual_path(self):
        path = ".github/workflows/trial.yml"
        addition = self.commit(path, "-p", self.base)
        self.git("read-tree", self.base)
        source = self.commit("line\nbreak", "-p", addition)
        report = self.review(self.base, source)
        self.assertEqual(report["state"], "fast-forward")
        self.assertEqual(report["commits"], [source, addition])
        self.assertEqual(report["paths"], [path, "line\nbreak"])
        self.assertEqual(report["workflows"], [path])

    def test_empty_and_unchanged(self):
        self.assertEqual(self.review("--empty-remote", self.base),
                         dict(state="empty remote", commits=[self.base], paths=["base"], workflows=[]))
        self.assertEqual(self.review(self.base, self.base),
                         dict(state="unchanged", commits=[], paths=[], workflows=[]))

    def test_divergence_behind_and_merge_resolution(self):
        left = self.commit("left", "-p", self.base)
        self.git("read-tree", self.base)
        right = self.commit("right", "-p", self.base)
        split = self.review(left, right, 1)
        self.assertEqual(split["state"], "diverged")
        self.assertEqual(split["commits"], [right])
        self.assertEqual(split["paths"], ["right"])
        self.assertEqual(self.review(right, self.base, 1)["state"], "behind")
        merged = self.commit("resolution", "-p", left, "-p", right)
        self.assertEqual(self.review(left, merged)["paths"], ["left", "resolution", "right"])

    def test_missing_invalid_and_shallow_history(self):
        for source in ["HEAD", "0" * 40, self.git("write-tree"), "--empty-remote"]:
            with self.subTest(source=source):
                self.review(self.base, source, 2)
        child = self.commit("child", "-p", self.base)
        (self.repo / ".git" / "shallow").write_text(child + "\n", encoding="ascii")
        self.assertIn("shallow", self.review("--empty-remote", child, 2))

    def test_missing_blob_cannot_pass_a_path_only_check(self):
        blob = self.git("rev-parse", self.base + ":base")
        path = self.repo / ".git" / "objects" / blob[:2] / blob[2:]
        path.rename(self.repo / "held-object")
        self.assertIn("Incomplete", self.review("--empty-remote", self.base, 2))
