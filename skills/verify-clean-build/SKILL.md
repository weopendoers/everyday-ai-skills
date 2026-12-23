---
name: verify-clean-build
description: "Rebuild a specific trusted Git revision in isolation to catch reliance on local files, uncommitted changes or undeclared dependencies."
metadata:
  category: Release engineering
---

# Verify a clean build

## Inputs

Identify the source checkout, trusted revision, supported toolchain, locked dependencies and documented verification commands. Use a disposable environment without private accounts, deployment credentials or production configuration.

## Procedure

1. Resolve the revision with `git rev-parse --verify "$ref^{commit}"`. Inspect the build steps for external services and writes outside the build directory. Use approved synthetic settings.
2. Create a fresh directory. For an ordinary tracked tree, run `git archive --format=tar -o "$tmp/source.tar" "$sha"` and extract into a new empty subdirectory. If the build needs Git metadata, submodules, large-file objects or export-excluded files, use a clean detached checkout with those inputs instead.
3. Run the pinned install and documented CI sequence there. Record tool versions, command exit codes, test counts and the artifact manifest. Stop on the first failed prerequisite. Never copy missing modules or generated assets from the working tree.
4. Verify checksums from the directory expected by the manifest. Compare the listed paths with the actual output tree. Report excluded files separately and flag unexplained omissions. Compare only outputs built with equivalent settings.

For UTF-8 SHA-256 lists in the usual two-space or binary-marker format, run the [manifest checker](scripts/check_manifest.py) from this skill folder with Python 3.9+. Pass the output directory and a relative manifest name.

```sh
python3 scripts/check_manifest.py "$build" checksums.txt
```

Exit 0 means all covered files matched. Exit 1 identifies missing, modified or unlisted files. Exit 2 means the check could not run reliably. The manifest itself is excluded. Only use `--exclude file` for a documented unlisted output. Keep file lists private. A matching manifest alone cannot establish the source revision.

## Verdict

Report the SHA, isolation method, commands, verified outputs and first failure. A missing fixture is a build failure. An unavailable dependency registry leaves the build unverified. Do not deploy the result.

## Example

A CSS file exists locally but is absent from Git. A fresh build should resolve every import. If it fails on that file, identify the missing tracked input.
