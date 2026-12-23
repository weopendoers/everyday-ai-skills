---
name: test-ai-request-deduplication
description: Test whether concurrent triggers, reloads or lost acknowledgments cause duplicate AI work for a single user intent.
metadata:
  category: AI reliability
---

# Test AI request deduplication

## Inputs

Use a synthetic account, two clients sharing the relevant state, a controllable clock and a mock provider. Define the identity of one operation and how many provider jobs it should create. Separate intentional multi-step calls from duplicates.

## Procedure

1. Count transport attempts, accepted jobs and committed results separately. Only simulate provider deduplication if the integration actually supports it.
2. Run once to establish the baseline. Reset the fixture. Hold both clients immediately before claiming the same job, then release them together. Also double-submit in one client.
3. Reset both clients and the provider ledger. Accept one fresh job at the mock provider but drop the acknowledgment. Reload the client, advance past its retry interval and replay the trigger. Inspect pending state and any reconciliation attempts.
4. Submit a genuinely new intent with the same text. Verify that duplicate suppression does not swallow it.

## Verdict

Report the three counts per intent and the order of events. Fail if duplicate jobs are accepted, duplicate results persist or a new intent is suppressed. An unresolved acceptance state needs explicit handling. Mock counts cannot establish actual provider charges.

## Example

Two devices request the same weekly summary. One accepted job and one saved summary pass. A second accepted job after a timeout fails even when both responses overwrite the same saved row.
