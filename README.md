# OpenDoers Skills

[Browse the catalog](CATALOG.md) to find a procedure by the outcome you need. Each folder under `skills/` contains an English `SKILL.md` with the inputs, steps, decision criteria and a worked example. Keep its helper files with it.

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

The catalog check reads skill metadata, required sections and local resource links. Tests exercise catalog failures and the plain WebVTT checker. Both commands work offline. Inspecting actual video files also requires FFmpeg and FFprobe. Follow [the maintenance guide](AGENTS.md) to add a skill or update the generated catalog.

## Status

This collection is under local review. Skills describe procedures and confer no access to user data or services. Review the actual tools and permissions before use. Publication and reuse terms are pending owner approval.
