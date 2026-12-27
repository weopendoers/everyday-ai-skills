---
name: verify-video-captions
description: Check plain WebVTT cues against a final video's duration and the timing of the actions they describe.
metadata:
  category: Product demonstrations
---

# Verify video captions

## Inputs

Use the final local video and its matching UTF-8 WebVTT file. The checker accepts plain cues with optional identifiers and NOTE blocks. Use a format-aware validator for styled or positioned tracks.

## Procedure

Set `video` and `captions` to absolute paths. Run the [timing checker](scripts/check_captions.py) from this skill’s directory with FFprobe and Python 3.9+.

```sh
duration=$(ffprobe -v error -protocol_whitelist file -show_entries format=duration \
  -of default=noprint_wrappers=1:nokey=1 "$video") &&
python3 scripts/check_captions.py "$captions" "$duration"
```

The Python checker exits 0 on accepted timing, including overlap warnings, or 2 on rejected input such as unsupported settings or out-of-bounds times.

1. Check cue count and latest end time. Silence after the last cue can be intentional. Review overlapping cues in playback for obscured text.
2. Play the final cut with captions enabled. Match each action cue to its control, result or sound. Check that captions stay visible long enough to read and leave important controls unobstructed.
3. Record discrepancies by cue number and time range. Separate script findings from playback observations.

## Verdict

Report invalid timing, unsupported features and playback gaps separately. Pass only after matching every cue to the final cut. If playback is unavailable, mark visual alignment unverified.

## Example

A cue ending at 12.001 seconds exceeds a 12-second export. Another ending at exactly 12 seconds passes the timing bound but still fails alignment if it says **Save** while the screen shows **Delete**.
