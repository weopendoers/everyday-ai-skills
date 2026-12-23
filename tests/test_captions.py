"""Synthetic timing checks for the standalone caption helper."""

import runpy
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "verify-video-captions"
          / "scripts" / "check_captions.py")
check = runpy.run_path(str(SCRIPT))["check"]
CUE = "00:00.000 --> 00:02.000\nStart"


class CaptionTests(unittest.TestCase):
    def test_bom_crlf_notes_and_cue_id(self):
        source = "\ufeffWEBVTT Sample\n\nNOTE draft\n\n1\n" + CUE + "\n"
        self.assertEqual(check(source.replace("\n", "\r\n"), Decimal("2")), (1, 2000, []))

    def test_overlap_reports_latest_end(self):
        source = ("WEBVTT\n\n" + CUE + "\n\n00:01.000 --> 00:01.500\nSecond"
                  "\n\n00:01.600 --> 00:01.700\nThird")
        self.assertEqual(check(source, Decimal("2")), (3, 2000, [2, 3]))

    def test_adjacent_cues(self):
        source = "WEBVTT\n\n" + CUE + "\n\n00:00:02.000 --> 00:00:02.001\nNext"
        self.assertEqual(check(source, Decimal("2.001")), (2, 2001, []))

    def test_bad_structure(self):
        for source in ["", "WEBVTT", "WEBVTT\n" + CUE, "WEBVTT\n\nNOTE comment",
                       "WEBVTT\n\nSTYLE\n::cue {}", "WEBVTT\n\n" + CUE + "\n" + CUE]:
            with self.subTest(source=source), self.assertRaises(ValueError):
                check(source, Decimal("10"))

    def test_invalid_cues(self):
        for cue in ["00:60.000 --> 00:61.000\nA", "00:02.000 --> 00:02.000\nB",
                    "00:02.000 --> 00:01.000\nC", "00:01.000 --> 00:02.000",
                    "00:00.000 --> 00:02.001\nD", "00:00.000 --> 00:02.000 align:start\nE",
                    "00:01.000 --> 00:02.000\nF\n\n" + CUE, CUE + "<b>stop</b>"]:
            with self.subTest(cue=cue), self.assertRaises(ValueError):
                check("WEBVTT\n\n" + cue, Decimal("2"))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.vtt"
            path.write_text("WEBVTT\n\n" + CUE, encoding="utf-8")
            for value, expected in [("2", 0), ("1.999", 2), ("NaN", 2), ("bad", 2), ("0", 2)]:
                with self.subTest(duration=value):
                    result = subprocess.run([sys.executable, str(SCRIPT), str(path), value],
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, expected)
                    self.assertNotIn("Start", result.stdout + result.stderr)
