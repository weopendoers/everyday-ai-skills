---
name: map-user-data-flow
description: Trace one data category through creation, storage, transfer and deletion for a specified application workflow.
metadata:
  category: Data ownership
---

# Map the life of one data category

## Inputs

Choose a category such as a photo, draft or location. Specify the action that creates it, the active storage mode and the endpoint of interest, such as deletion or expiry. Use synthetic data in an isolated environment.

## Procedure

1. Start at the input handler. Follow the value through transformations, queues and writes. Track derived copies such as thumbnails, extracted text and search entries separately.
2. For every handoff, identify the sender, recipient, representation, trigger and lifetime. Distinguish device storage, user-controlled storage and third-party processing.
3. Compare the default path with the relevant opt-in or offline path. Trace retries and pending copies after reopening.
4. Delete or expire only the disposable fixture. Check each known copy independently, including delayed writes and backups where accessible. Mark retention beyond observable boundaries as unknown.

## Verdict

Return a table of source, destination, data form, trigger, retention, removal behavior and evidence. Cite code locations or synthetic observations. Distinguish observed behavior from documented policy. Flag any destination or surviving copy that contradicts the stated lifecycle.

## Example

A scanned receipt produces a local thumbnail and a synced total. Deleting the receipt removes the thumbnail while the total remains under a documented accounting rule. A queued upload of the deleted original contradicts a local-only promise.
