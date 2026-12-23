---
name: verify-video-export
description: Check the streams, frame count, duration and complete decoding of a local video export against a delivery specification.
metadata:
  category: Product demonstrations
---

# Verify a video export

## Inputs

Use a trusted local MP4, MOV, MKV or WebM file, Python 3.9+, FFmpeg and FFprobe. The [checker](scripts/check_video.py) expects one video track and at most one audio track.

## Procedure

From this skill's directory, replace the example file and requirements with the agreed values. Omit unspecified checks.

```sh
python3 scripts/check_video.py demo.mp4 --size 2560x1440 \
  --frames 1440 --fps 24 --seconds 60 --tolerance 0.05 \
  --video-codec h264 --audio-codec aac --audio-channels 2
```

- Use an exact average rate such as `30000/1001`. Average rate cannot prove constant frame spacing.
- Duration applies to the container and each audio and video track. Tolerance defaults to zero seconds. Missing track durations require separate verification.
- Use `--audio-channels 0` for a video without audio. Omit both audio options to allow either zero or one audio track.

## Verdict

Report measurements, failed checks and unavailable fields. Exit 0 means the requested checks and full audio and video decode passed. Exit 1 indicates a mismatch or decode error. Exit 2 indicates invalid input or incomplete verification. Each subprocess has a 300-second limit. Review picture and sound quality separately.

## Example

The example expects 1,440 frames at 24 fps. An export with the correct duration and frame count but mono audio fails the two-channel requirement.
