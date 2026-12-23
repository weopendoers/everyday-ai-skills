"""Check a single local MP4, MOV, MKV or WebM export. No network protocols."""

import argparse
import json
import re
import subprocess
from fractions import Fraction
from pathlib import Path


def number(value):
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError("Use a number or fraction such as 24000/1001")


def options(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--size", metavar="WIDTHxHEIGHT")
    parser.add_argument("--frames", type=int)
    parser.add_argument("--fps", type=number, help="Exact average rate")
    parser.add_argument("--seconds", type=number, help="Container and each media stream")
    parser.add_argument("--tolerance", type=number, default=0, help="Seconds on either side")
    parser.add_argument("--video-codec")
    parser.add_argument("--audio-codec")
    parser.add_argument("--audio-channels", type=int, help="Use 0 for no audio track")
    args = parser.parse_args(argv)
    if not args.file.is_file():
        parser.error("Supply a local regular file")
    if args.size is not None and not re.fullmatch(r"[1-9][0-9]*x[1-9][0-9]*", args.size):
        parser.error("Use dimensions such as 1920x1080")
    if any(n is not None and n <= 0 for n in (args.frames, args.fps, args.seconds)):
        parser.error("Frame count, frame rate and duration must be positive")
    if args.tolerance < 0 or (args.tolerance and args.seconds is None):
        parser.error("Use nonnegative tolerance with --seconds")
    if (args.audio_channels or 0) < 0 or (args.audio_channels == 0 and args.audio_codec):
        parser.error("Specify a nonnegative channel count consistent with the audio codec")
    return args


def compare(report, args):
    failed, unknown = [], []

    def check(label, actual, expected, tolerance=0):
        if expected is None:
            return
        if actual in (None, "", "N/A", "0/0"):
            unknown.append(label)
        elif isinstance(expected, str):
            if actual != expected:
                failed.append(f"{label} expected {expected}")
        elif abs(Fraction(actual) - expected) > tolerance:
            failed.append(f"{label} expected {expected} +/- {tolerance}")

    check("container seconds", report["format"].get("duration"), args.seconds, args.tolerance)
    for kind in ("video", "audio"):
        streams = [s for s in report["streams"] if s["codec_type"] == kind]
        required = args.audio_channels != 0 if kind == "audio" else True
        if kind == "audio" and args.audio_channels is None and not args.audio_codec:
            required = bool(streams)
        if len(streams) != int(required):
            failed.append(f"expected {int(required)} {kind} tracks")
            continue
        if not streams:
            continue
        stream = streams[0]
        check(kind + " seconds", stream.get("duration"), args.seconds, args.tolerance)
        if kind == "audio":
            check("audio codec", stream.get("codec_name"), args.audio_codec)
            check("audio channels", stream.get("channels"), args.audio_channels)
        else:
            check("video codec", stream.get("codec_name"), args.video_codec)
            check("frames", stream.get("nb_read_frames"), args.frames)
            check("average fps", stream.get("avg_frame_rate"), args.fps)
            if args.size:
                width, height = map(int, args.size.split("x"))
                check("width", stream.get("width"), width)
                check("height", stream.get("height"), height)
    return failed, unknown


def main(argv=None):
    args = options(argv)
    source = ["-protocol_whitelist", "file", "-format_whitelist",
              "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm", "-i", str(args.file.resolve())]
    fields = ("stream=index,codec_type,codec_name,width,height,avg_frame_rate,"
              "nb_read_frames,duration,channels:format=duration")

    def run(command):
        return subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True,
                              timeout=300, check=False)

    try:
        probe = run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", fields,
                     "-of", "json", *source])
        if probe.returncode:
            print("Unverified. FFprobe could not read this export.")
            return 2
        report = json.loads(probe.stdout)
        failed, unknown = compare(report, args)
        if probe.stderr:
            failed.append("FFprobe reported errors while counting frames")
        decode = run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", *source,
                      "-map", "0:v", "-map", "0:a?", "-f", "null", "-"])
    except (OSError, subprocess.TimeoutExpired):
        print("Unverified. Check FFmpeg and FFprobe availability and the 300 second time limit.")
        return 2
    except (ValueError, KeyError, TypeError, AttributeError, ZeroDivisionError):
        print("Unverified. Invalid FFprobe measurements.")
        return 2
    if decode.returncode or decode.stderr:
        failed.append("FFmpeg reported a decode error")
    print(json.dumps({"measured": report, "decode_exit": decode.returncode,
                      "failed": failed, "unverified": unknown}, indent=2))
    return 1 if failed else 2 if unknown else 0


if __name__ == "__main__":
    raise SystemExit(main())
