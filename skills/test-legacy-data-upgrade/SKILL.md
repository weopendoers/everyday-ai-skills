---
name: test-legacy-data-upgrade
description: Rehearse a storage upgrade from a trusted earlier release and check recovery after an interrupted migration.
metadata:
  category: Application testing
---

# Rehearse a legacy data upgrade

## Inputs

Obtain trusted source and target versions, a documented compatibility range and isolated storage with fake services. Identify the format change, commit boundary and supported recovery method. Keep production storage disconnected.

## Procedure

1. Use the earlier release to generate synthetic data through its normal writer. Include an edited record, a deletion and a setting whose representation changed. Where size selects a migration path, include fixtures immediately below and above the threshold.
2. Save original snapshots and expected user-visible values separately. Keep originals read-only and perform each trial on a fresh copy.
3. Upgrade one copy normally. Compare the reopened data with the expected mapping. Reopen again to detect repeated conversions or duplicate history.
4. On another copy, inject a write failure after staging new data but before switching the active version. Restart and verify the documented recovery path yields a complete consistent snapshot. Retry the upgrade after clearing the fault.
5. Open the untouched original with the earlier release. Record whether a fallback would omit later edits.

## Verdict

Report both versions, fixture sizes, interruption point, field differences and recovery result. Pass when successful and retried upgrades agree and the fallback remains readable. Mark unavailable fault injection untested.

## Example

A fictional notebook splits large files into blocks. Simulate a full disk after writing block one. Recovery should preserve all original notes. Opening an empty notebook because block two is missing fails.
