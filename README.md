# Everyday AI Skills

OpenDoers develops small agent skills for repeatable tasks. This collection focuses on testing AI features, checking data exports, preparing product demos and verifying software releases.

[Browse the catalog](CATALOG.md) to find a procedure by the outcome you need. Each folder under `skills/` contains an English `SKILL.md` with the inputs, steps, decision criteria and a worked example. Keep its helper files with it.

## Try a standalone script

From the repository root, run this in Bash or Zsh with Python 3.9 or later. The example compares two versions of a fictional inventory record.

```sh
python3 skills/test-backup-roundtrip/scripts/compare_records.py \
  <(printf '%s' '[{"id":1,"count":0}]') \
  <(printf '%s' '[{"count":0,"id":1}]')
```

This prints `All records match`. Replace the second zero with `null` to see a mismatch and exit code 1. The checker reports the difference without printing field names or values.

## Try one skill

Give your agent the [backup round trip](skills/test-backup-roundtrip/SKILL.md) and ask it to perform the following task.

> Restore my synthetic backup in a disposable installation. Check whether a missing value stayed distinct from zero. Report what happened after importing twice.

A useful result identifies the records checked, any field differences and the observed repeat import behavior. If the destination cannot be isolated, the restore remains unverified.

## Combine skills

For a short product walkthrough, first [prepare fictional records](skills/create-fictional-demo-data/SKILL.md). Use the expected before and after states in a [timed shot list](skills/write-walkthrough-shot-list/SKILL.md). After recording, check the [encoded file](skills/verify-video-export/SKILL.md) and [captions](skills/verify-video-captions/SKILL.md) separately. Successful decoding cannot establish whether the captions match the actions.

## Run the checks

Use Ruby 2.6 or later and Python 3.9 or later with their standard libraries. From the repository root run

```sh
ruby scripts/catalog.rb
python3 -B -m unittest discover -s tests
```

The catalog links directly to bundled scripts. It checks metadata, required sections, resource links and common signs of private data in skill files. Use single-line inline links to resources inside the skill folder. Wrap paths containing spaces in angle brackets or encode spaces as `%20`. Optional link titles are supported. Review content manually for identifying details that pattern checks can miss.

The test suite uses synthetic fixtures and local Git repositories. Both commands work offline. Inspecting actual video files also requires FFmpeg and FFprobe. Follow [the maintenance guide](AGENTS.md) to add a skill or update the generated catalog.

## Scope

Skills describe procedures and confer no access to user data or services. Review the tools and permissions before use.

## License

Copyright (c) 2026 OpenDoers. Licensed under the [MIT License](LICENSE).

When copying an individual skill or script, include the [license file](LICENSE) with it.
