---
name: verify-live-release
description: "Check whether a deployed web application serves the reviewed build at specified public entry points after deployment."
metadata:
  category: Release engineering
---

# Verify a live release

## Inputs

Gather the expected commit, deployment record, reviewed production manifest or build marker, public origins, entry routes and one safe behavior changed by the release. Use approved read-only browser access and avoid signed-in sessions.

## Procedure

1. Match each deployment ID to its source revision and environment. For a split deployment, check each service separately. A successful job alone cannot establish what a visitor sees.
2. Open the canonical and alternate entry routes. Record final locations, visible build markers and the requested behavior. Compare available published checksums against the reviewed production artifact. Keep local test builds out of this comparison.
3. Check a fresh visit separately from an existing cached client when available. Preserve existing site storage. For a mismatch, repeat once after the documented propagation interval, retaining both observations. Avoid repeated retries when no interval is known.

## Verdict

Return a row per route or service with time, expected value, observed value, evidence source and match, mismatch or unverified. Treat mixed revisions as incomplete. Do not redeploy, purge caches, sign in or initiate rollback.

## Example

The primary route serves build B and the alternate route serves A. Report a mixed release even if the deployment dashboard is green. If both serve B but the cached client was unavailable, leave that case unverified.
