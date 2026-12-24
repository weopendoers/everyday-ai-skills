---
name: test-ai-output-validation
description: Test whether malformed or contradictory structured model replies can change application data before validation.
metadata:
  category: AI reliability
---

# Test structured AI output validation

## Inputs

Collect the expected response schema, field units, business rules and save policy. Use a mock provider and a disposable record with known existing values.

## Procedure

1. Send one valid reply through the real parser and review flow. Capture the accepted representation and any side effects after confirmation.
2. Reset the record for each variant. Change one property at a time. Try invalid JSON, a missing required field, a numeric string, an unknown unit, an out-of-range value and a cross-field contradiction.
3. For JSON, send raw text with conflicting values for the same key in one object. Repeat with an escaped spelling of that key. A parsed fixture can silently discard the first value. Confirm that the same key in separate objects still works. If only parsed objects are available, mark duplicate handling unverified.
4. Test a valid zero independently from a missing value. Include a legitimate clarification response when the protocol permits one.
5. Check the displayed result, stored record, pending writes and downstream actions before and after any attempted save. Follow an invalid reply with a valid one to expose stale validation state.

## Verdict

Report each mutation, expected handling, observed handling and resulting state change. Apply documented normalization rules. Fail when a parser silently chooses between conflicting values in one object, or when invalid output silently replaces trusted values, enables a prohibited action or becomes valid through an undocumented default.

## Example

A quote requires quantity, unit price and a matching subtotal. Two items at 4 each with subtotal 8 pass. Subtotal 12 must trigger rejection or the documented correction path before any invoice changes.
