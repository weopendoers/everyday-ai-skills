---
name: archive-release-evidence
description: "Turn existing build, deployment and live check evidence into one dated private release record with precise recovery targets."
metadata:
  category: Release engineering
---

# Archive release evidence

## Inputs

Use the approved private archive location, release revision, build manifest, CI results, deployment IDs and dated observations. Identify the last verified version of each affected service from evidence predating the change.

## Procedure

1. Group artifacts by environment and full commit ID. Keep local rehearsals, CI builds and production uploads separate. Recompute a supplied archive digest locally and compare it with the recorded digest.
2. Record UTC time, audience, change, maintainer, required tools, exact sanitized rebuild commands, dependencies, service and cost changes, and applicable reuse terms. Link to detailed source documentation for unchanged settings.
3. For each service, pair the prior and new IDs with observed checks, expected values and recovery order from the runbook. Mark failed, skipped and simulated cases explicitly. Omit credentials, private payloads and signed links.
4. Write a new dated record in the designated location, preserving existing records. Check local links and filenames. If no location is authorized, return a draft.

## Verdict

Label the record complete only when each deployment can be traced to its build and prior target. List missing evidence without guessing. This task does not deploy or roll back anything.

## Example

A client update fails after a successful API deployment. Record the API change and the observed client version separately. A single success label would hide the partial release.
