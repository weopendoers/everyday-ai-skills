---
name: test-deletion-conflicts
description: Check whether concurrent deletes or a delete racing an offline edit cause a record to reappear or vanish unexpectedly.
metadata:
  category: Application testing
---

# Test deletion conflicts

## Inputs

Use isolated replicas of a synthetic collection and a mock delivery queue. Identify the documented rule for a deletion racing an edit. Record which views include archived items and how deletion markers are retained.

## Procedure

1. Seed a target record and a control record. Save the common starting state. Disconnect two writers and have each delete the target independently.
2. Merge in both delivery orders from separate copies. Check active IDs, derived totals and pending conflict choices. The control must survive and the target must contribute nothing.
3. Reset to the common state. Delete on one writer and edit on the other. Reconnect in each order and compare the outcome with the declared policy.
4. If the application offers a choice, test keeping the edit and confirming deletion in separate copies. Inspect revision ancestry where supported. Replay the older branches and reopen both replicas to detect stale data returning.

## Verdict

Report the active IDs, conflict choices and totals for each sequence. Pass when replicas converge, repeated deletes have one logical effect and an older branch cannot overturn the chosen resolution. Flag ambiguous delete rules separately.

## Example

A shopping list contains two apples and one pear. One device removes apples while another changes the quantity to four. After confirming removal, both lists should contain only the pear. A late replay that restores four apples fails.
