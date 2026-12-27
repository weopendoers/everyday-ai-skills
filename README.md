# Everyday AI Skills

OpenDoers builds small agent skills for repeatable AI feature tests, data export checks, product demos and release verification.

[Browse the catalog](CATALOG.md) by outcome. Each folder under `skills/` contains an English `SKILL.md` with inputs, steps, decision criteria and a worked example. Keep its helpers with it.

## Try a standalone script

Compare two versions of a fictional inventory record from the repository root in Bash or Zsh with Python 3.9+.

```sh
python3 skills/test-backup-roundtrip/scripts/compare_records.py \
  <(printf '%s' '[{"id":1,"count":0}]') \
  <(printf '%s' '[{"count":0,"id":1}]')
```

Expect `All records match`. Replace the second zero with `null` for a mismatch and exit code 1. The checker omits field names and values.

## Try one skill

Give your agent the [backup round trip](skills/test-backup-roundtrip/SKILL.md) and this request.

> Restore my synthetic backup in a disposable installation. Check whether a missing value stayed distinct from zero. Report what happened after importing twice.

Look for the records checked, field differences and observed repeat import behavior. Without an isolated destination, the restore remains unverified.

## Combine skills

For a short walkthrough, [prepare fictional records](skills/create-fictional-demo-data/SKILL.md) and use the expected before and after states in a [timed shot list](skills/write-walkthrough-shot-list/SKILL.md). After recording, check the [encoded file](skills/verify-video-export/SKILL.md) and [captions](skills/verify-video-captions/SKILL.md) separately. Successful decoding cannot show whether captions match actions.

## Run the checks

Run both offline checks from the repository root with Ruby 2.6+, Python 3.9+ and their standard libraries.

```sh
ruby scripts/catalog.rb
python3 -B -m unittest discover -s tests
```

- The catalog links to bundled scripts. Its checker verifies metadata, required sections and resource links, and flags common signs of private data. Manually review identifying details it can miss.
- Use single-line inline links within each skill folder. For paths with spaces, use angle brackets or `%20`. Link titles are optional.
- Tests use synthetic fixtures and local Git repositories. Inspecting actual videos also requires FFmpeg and FFprobe.

Follow [the maintenance guide](AGENTS.md) to add skills or update the generated catalog.

## Scope

Review tools and permissions before use. Skills describe procedures and grant no access to user data or services.

## License

Copyright (c) 2026 OpenDoers. Licensed under the [MIT License](LICENSE).

Include the [license file](LICENSE) when copying an individual skill or script.
