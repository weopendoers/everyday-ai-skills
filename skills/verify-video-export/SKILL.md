---
name: verify-video-export
description: Check the streams, frame count, duration and complete decoding of a local video export against a delivery specification.
metadata:
  category: Product demonstrations
---

# Verify a video export

## Inputs

Use the final local file and the agreed delivery requirements. Identify the expected video and audio streams, pixel dimensions, codecs, duration tolerance and any frame count or playback rate requirement.

## Procedure

Set `file` to the absolute path of the export. Run both commands with FFmpeg and FFprobe installed.

```sh
ffprobe -v error -count_frames -show_entries \
  stream=index,codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,duration,channels:format=duration \
  -of json "$file"
ffmpeg -nostdin -v error -xerror -i "$file" -map 0:v -map '0:a?' -f null -
```

1. Compare each intended stream against the specification. Look for missing audio, unintended extra tracks and mismatched stream lengths.
2. Use the decoded frame count. For a constant-rate target, compare frame count divided by the exact rational rate to the expected duration. Average rate alone cannot establish constant frame spacing.
3. Record the decoder exit status and first error. A playable first frame gives no assurance about the end of the file.

## Verdict

Report expected and measured values per stream. Fail on a violated requirement or decoding error. Mark unavailable measurements unverified. Leave the source file unchanged.

## Example

A 60-second, 24 fps export should contain 1,440 frames when the contract specifies that exact length. A silent video stream with the right frame count still fails a stereo audio requirement.
