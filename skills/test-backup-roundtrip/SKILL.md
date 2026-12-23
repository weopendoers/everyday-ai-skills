---
name: test-backup-roundtrip
description: Verify an application backup by restoring synthetic records into an empty instance and checking field fidelity and repeat import behavior.
metadata:
  category: Application testing
---

# Verify a backup round trip

## Inputs

Identify the supported backup format, included fields and repeat import policy. Prepare a disposable source and a separate empty destination with synchronization disabled. Use disposable credentials if required.

## Procedure

1. Create two records with the same display name and distinct IDs. Include a known zero, a missing measurement and a timestamp near midnight with a time zone. Edit one record and delete an extra record.
2. Capture expected fields directly from the source before export. Preserve unknown values separately from zero. Record any documented exclusions or ID remapping.
3. Export through the supported backup interface. Restore only that artifact into the empty destination. Restart the destination without access to the source.
4. Compare records by stable ID or the documented mapping. Check units, dates, edit history where covered and the absence of deleted records from active views.
5. Import the same artifact again in the disposable destination. Check the resulting changes against the merge or replacement policy and confirm the original source stayed unchanged.

## Verdict

Report format version, expected and observed counts, field differences and repeat import effects. Pass only when restored data retains its documented meaning after restart. A successful import message alone leaves recovery unverified.

## Example

Two fictional “Spring” samples have mineral readings of zero and unknown. Both must remain distinct. A restore that produces two zero readings fails even when the count matches.
