"""Check plain WebVTT timing without printing cue text."""

import argparse
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

STAMP = re.compile(r"(?:(\d{2,}):)?([0-5]\d):([0-5]\d)\.(\d{3})", re.ASCII)


def milliseconds(token, cue):
    match = STAMP.fullmatch(token)
    if not match:
        raise ValueError(f"Cue {cue} has an invalid timestamp")
    h, m, s, ms = map(int, match.groups("0"))
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def check(text, duration):
    """Return cue count, latest end in milliseconds and overlapping cue numbers."""
    if not duration.is_finite() or duration <= 0:
        raise ValueError("Expected a finite, positive duration in seconds")
    text = text.replace("\r\n", "\n").replace("\r", "\n").removeprefix("\ufeff")
    blocks = re.split(r"\n(?:[ \t]*\n)+", text.rstrip("\n"))
    if not re.fullmatch(r"WEBVTT(?:[ \t][^\n]*)?", blocks[0]) or "-->" in blocks[0]:
        raise ValueError("Expected a WEBVTT header followed by a blank line")
    count = previous_start = latest_end = 0
    overlaps = []
    for block in blocks[1:]:
        lines = block.split("\n")
        if re.match(r"NOTE(?:[ \t]|$)", lines[0]) and "-->" not in block:
            continue
        if lines[0] in {"STYLE", "REGION"}:
            raise ValueError("Unsupported WebVTT block")
        count += 1
        if "-->" not in lines[0]:
            lines = lines[1:]
        if not lines or not re.fullmatch(r"\S+[ \t]+-->[ \t]+\S+[ \t]*", lines[0]):
            raise ValueError(f"Cue {count} has invalid timing or unsupported settings")
        start_text, _, end_text = lines[0].split()
        start, end = milliseconds(start_text, count), milliseconds(end_text, count)
        if start < previous_start or end <= start:
            raise ValueError(f"Cue {count} starts out of order or has a nonpositive length")
        if Decimal(end).scaleb(-3) > duration:
            raise ValueError(f"Cue {count} exceeds the video duration")
        body = "\n".join(lines[1:]).strip()
        if not body or "-->" in body:
            raise ValueError(f"Cue {count} lacks text or a cue separator")
        if "<" in body:
            raise ValueError(f"Cue {count} contains unsupported markup")
        if start < latest_end:
            overlaps.append(count)
        previous_start, latest_end = start, max(end, latest_end)
    if not count:
        raise ValueError("No cues found")
    return count, latest_end, overlaps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captions", type=Path)
    parser.add_argument("duration_seconds")
    args = parser.parse_args()
    try:
        duration = Decimal(args.duration_seconds)
        count, end, overlaps = check(args.captions.read_text(encoding="utf-8"), duration)
    except InvalidOperation:
        parser.error("Invalid duration")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"{count} cues, latest end {end} ms")
    if overlaps:
        print("Review overlaps at cues", *overlaps)


if __name__ == "__main__":
    main()
