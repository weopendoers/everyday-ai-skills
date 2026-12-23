---
name: verify-video-captions
description: Check plain WebVTT cues against a final video's duration and the timing of the actions they describe.
metadata:
  category: Product demonstrations
---

# Verify video captions

## Inputs

Use the final local video and its matching UTF-8 WebVTT file. The bundled checker accepts plain cues with optional identifiers and NOTE blocks. Use a format-aware validator for styled or positioned tracks.

## Procedure

Set `video` and `captions` to absolute paths. From this skill's directory, use FFprobe and Python 3.9 or later to run the [timing checker](scripts/check_captions.py).

```sh
duration=$(ffprobe -v error -protocol_whitelist file -show_entries format=duration \
  -of default=noprint_wrappers=1:nokey=1 "$video") &&
python3 scripts/check_captions.py "$captions" "$duration"
```

1. Check the reported cue count and last end time. Silence after the last cue can be intentional. Review overlapping cues in playback for obscured text.
2. Play the final cut with captions enabled. Compare each action cue with the control, result or sound it describes. Check readable display time and obstruction of important controls.
3. Record any discrepancy by cue number and time range. Keep script findings and playback observations separate.

## Verdict

Report invalid timing, unsupported features and playback gaps separately. Pass only after matching every cue to the final cut. If playback is unavailable, mark visual alignment unverified.

## Example

A cue ending at 12.001 seconds exceeds a 12-second export. Another ending at exactly 12 seconds passes the timing bound but still fails alignment if it says **Save** while the screen shows **Delete**.
