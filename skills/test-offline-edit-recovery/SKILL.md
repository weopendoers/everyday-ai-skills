---
name: test-offline-edit-recovery
description: Check whether an unsynchronized edit survives restart and reaches the remote store when another save overlaps the retry.
metadata:
  category: Application testing
---

# Recover an offline edit

## Inputs

Use an isolated client with durable test storage, a synthetic record and a fake sync endpoint that can reject a write and delay its reply. Identify the client's pending status and retry policy.

## Procedure

1. Synchronize a baseline record and record its ID and revision on both sides. Reject the next upload before the fake endpoint commits it.
2. Edit the record. Confirm a local save and an unchanged remote copy. Check that the client indicates pending work or failure.
3. Restart the client with only its persisted storage while the endpoint is unavailable. Read the edit before restoring connectivity.
4. Reconnect and let the scheduled retry start, or trigger the documented manual retry. Hold its reply. Save a second record before acknowledging the first upload.
5. Release that reply and allow pending writes to finish within the documented retry window. Read the remote store independently and reopen the client.

## Verdict

Report the save order, payload revision IDs, status changes and final records. Pass if both edits survive exactly once and the client reports completion only after both are acknowledged. If remote state cannot be read, report only local recovery.

## Example

Change a fictional order from two cartons to three offline. During retry add a bag. The recovered order should show three cartons and one bag. A stale acknowledgment that clears the queue and loses the bag fails.
