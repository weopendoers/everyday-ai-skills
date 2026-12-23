"""Synthetic FFprobe and FFmpeg responses. No media tools are needed."""

import contextlib
import io
import json
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/verify-video-export/scripts/check_video.py"
main = runpy.run_path(str(SCRIPT))["main"]
SPEC = ("--size 1280x720 --fps 30000/1001 --frames 300 --seconds 10.01 "
        "--tolerance 0.01 --video-codec h264 --audio-codec aac --audio-channels 2")


class ExportTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.file = Path(work.name) / "demo export.mp4"
        self.file.touch()
        self.video = dict(codec_type="video", codec_name="h264", width=1280, height=720,
                          nb_read_frames="300", avg_frame_rate="30000/1001", duration="10.01")
        self.audio = dict(codec_type="audio", codec_name="aac", channels=2, duration="10.02")
        self.report = {"streams": [self.video, self.audio], "format": {"duration": "10.01"}}

    def trial(self, spec=SPEC, error=0):
        probe = subprocess.CompletedProcess([], 0, json.dumps(self.report).encode(), b"")
        decode = subprocess.CompletedProcess([], error, b"", b"private detail" if error else b"")
        output = io.StringIO()
        with patch("subprocess.run", side_effect=[probe, decode]) as run, \
                contextlib.redirect_stdout(output):
            code = main([str(self.file), *spec.split()])
        for call, tool in zip(run.call_args_list, ["ffprobe", "ffmpeg"]):
            args = call.args[0]
            self.assertEqual(args[0], tool)
            self.assertEqual(args[args.index("-protocol_whitelist") + 1], "file")
            self.assertEqual(args[args.index("-i") + 1], str(self.file.resolve()))
            self.assertGreater(call.kwargs["timeout"], 0)
        self.assertEqual(run.call_count, 2)
        self.assertIn("-xerror", run.call_args.args[0])
        self.assertNotIn("private detail", output.getvalue())
        return code, json.loads(output.getvalue())

    def test_exact_rate_inclusive_tolerance(self):
        self.assertEqual(self.trial()[0], 0)
        self.audio["duration"] = "10.020001"
        self.assertEqual(self.trial()[0], 1)

    def test_wrong_specs(self):
        for field, value in (("width", 640), ("height", 1080), ("nb_read_frames", "299"),
                             ("avg_frame_rate", "30/1"), ("codec_name", "hevc")):
            with self.subTest(field=field), patch.dict(self.video, {field: value}):
                self.assertEqual(self.trial()[0], 1)
        self.audio["channels"] = 1
        self.assertEqual(self.trial()[0], 1)

    def test_audio_presence(self):
        self.assertEqual(self.trial("--audio-channels 0")[0], 1)
        self.report["streams"].append(self.audio)
        self.assertEqual(self.trial()[0], 1)
        self.report["streams"] = [self.video]
        self.assertEqual(self.trial()[0], 1)
        self.assertEqual(self.trial("--audio-channels 0")[0], 0)

    def test_missing_measurements(self):
        del self.audio["duration"]
        self.video["avg_frame_rate"] = "0/0"
        code, report = self.trial()
        self.assertEqual(code, 2)
        self.assertCountEqual(report["unverified"], ["audio seconds", "average fps"])

    def test_decode_error(self):
        code, report = self.trial(error=1)
        self.assertEqual(code, 1)
        self.assertEqual(report["decode_exit"], 1)

    def test_unavailable_tool(self):
        for issue in [FileNotFoundError(), subprocess.TimeoutExpired("ffprobe", 300)]:
            with patch("subprocess.run", side_effect=issue), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main([str(self.file)]), 2)

    def test_invalid_input_before_execution(self):
        for args in [["https://example.invalid/video"], [str(self.file), "--fps", "0/0"],
                     [str(self.file), "--seconds", "-1"], [str(self.file), "--size", "0x0"]]:
            with patch("subprocess.run") as run, contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    main(args)
                self.assertEqual(error.exception.code, 2)
                run.assert_not_called()
