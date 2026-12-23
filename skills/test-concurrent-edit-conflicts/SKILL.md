---
name: test-concurrent-edit-conflicts
description: Test how two disconnected writers reconcile different changes to the same field after reconnecting in opposite orders.
metadata:
  category: Application testing
---

# Reconcile concurrent edits

## Inputs

Prepare two isolated writers with unique identities, a controllable sync fixture and a synthetic record. Establish how the application chooses a winner, merges fields or asks a user to resolve competing values.

## Procedure

1. Give both writers the same saved revision. Pause delivery. Change the same field to distinct values on each writer and persist exactly one edit per side. Equal revision counts expose clients that compare only history lengths.
2. Capture both revisions. Deliver A then B. In an independent copy, deliver B then A. Keep timestamps and revision IDs fixed in both runs.
3. Inspect each client's visible value and recorded alternatives after synchronization. For an interactive conflict, verify that both values are identifiable. Select the same value in both runs and propagate that resolution.
4. Replay an already delivered edit, restart both clients and read their durable state again. Check for duplicate records or a resolved conflict reopening.

## Verdict

Report delivery order, winning revision or conflict choices and final values on both writers. Pass if each run converges under the documented rule. Flag undocumented overwrite behavior for review. If arrival order controls the winner by design, evaluate each run separately.

## Example

Two writers rename “Draft” to “Morning” and “Evening”. Under manual resolution both choices should appear. Choosing “Evening” must persist on both clients. Losing “Morning” before anyone chooses fails.
