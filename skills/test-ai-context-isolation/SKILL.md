---
name: test-ai-context-isolation
description: Verify that a model receives only the selected records, time window and conversation history when context changes.
metadata:
  category: AI reliability
---

# Test AI context isolation

## Inputs

Use a synthetic workspace, fixed local time zone and mock model adapter. Specify which records, summaries, attachments and prior turns are eligible for the next prompt.

## Procedure

1. Seed distinct markers in a selected record, an excluded record, another conversation and a temporary session. Place records immediately before and after a selected date boundary. Give excluded records distinctive numeric values so aggregates can reveal leakage.
2. Build the prompt through the normal selection path. Inspect ordered messages, attachment references, retrieval results and summary values at the mock adapter. Confirm that the selected marker actually appears.
3. Deselect the record and repeat without restarting. Switch conversations, end the temporary session and repeat with history disabled. Check for stale summaries and reused attachment handles.
4. Compute expected totals from eligible rows only. Compare them with every aggregate passed to the model.

## Verdict

Return a matrix of selection state, expected inclusions, observed exclusions and aggregate differences. Fail when excluded material contributes directly or indirectly. If the selected control never appears, investigate the fixture before claiming isolation.

## Example

A request covers Tuesday only. Monday has 90 units and Tuesday has 10. Tuesday’s marker and a total of 10 pass. A total of 100 fails even when Monday’s text is absent.
