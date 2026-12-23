---
name: create-fictional-demo-data
description: Create deterministic fictional records for one interactive demo, including expected values before and after a user action.
metadata:
  category: Product demonstrations
---

# Create fictional demo data

## Inputs

Use a schema or fixture loader, one user action, the visible outcome, and the clock and locale used by the demo. Identify any values computed by the product.

## Procedure

1. Work backward from the outcome. List the smallest set of records, relationships and dates needed to reach it. Specify the initial state and one observable change.
2. Invent records from scratch. Use stable IDs, fixed timestamps with explicit offsets and reserved example domains for contact fields. Keep live accounts and copied production rows out of fixtures.
3. Follow the existing loader format. Preserve the distinction between unknown values and known zeros. Derive totals through the application when possible and calculate the expected result independently.
4. Load the fixture into an isolated instance with external calls disabled. Perform the action once, reset, and repeat. Check that ordering and computed values match both times.

## Verdict

Deliver the fixture, its reset instructions and a before-and-after assertion. Mark it unverified if the loader cannot run. Reject a fixture that depends on current time, an outside service or leftover state unless explicitly required by the scenario.

## Example

Seed a fictional pantry with two tins and a separate item of unknown quantity. Recording one purchase should show three tins and leave the other quantity unknown. If the reset replay shows four tins, the fixture leaked state.
