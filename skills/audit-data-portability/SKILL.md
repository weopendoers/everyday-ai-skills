---
name: audit-data-portability
description: Check whether a user can recover the meaning and relationships of exported records outside the original application.
metadata:
  category: Data ownership
---

# Audit an export for independent use

## Inputs

Use a synthetic dataset, the documented export scope, the exported files and any published schema. Define the downstream task someone must complete without the original service.

## Procedure

1. Build an expected inventory from the fixture before exporting. Include linked rows, punctuation, non-ASCII text, a known zero, an unknown value and two timestamps representing distinct instants with the same local clock time.
2. Open the export with an independent reader in an isolated environment. For protected files, follow the documented offline access procedure with test credentials. Record any dependency on the original account or server.
3. Reconstruct one relationship and one calculation using only the files and documentation. Check field types, units, encoding, time offsets, attachment references and identifier stability across files.
4. Reconcile omissions against the advertised scope. Separate excluded categories from unexplained losses.

For a required single-column relationship, run the [CSV link checker](scripts/check_csv_links.py) from this skill folder with Python 3.9 or later. Supply the parent file and primary key, then the child file and foreign key.

```sh
python3 scripts/check_csv_links.py receipts.csv id items.csv receipt_id
```

Use nonempty UTF-8 comma-separated exports with headers. Header matching ignores case and surrounding spaces. Ambiguous headers are rejected. Keys must be nonblank and match exactly, including leading zeros. Multiple items may reference one receipt. Exit codes are 0 for valid links, 1 for key violations and 2 for unusable inputs. Diagnostics count data records from one, excluding the header. Check omitted rows and incorrect but valid links against the original fixture separately.

## Verdict

Report the downstream task, recoverable fields, ambiguous fields, missing records and required external services. An application-specific backup may restore correctly while leaving independent use unverified.

## Example

Two purchases share the same local hour during a clock change. Distinct offsets and stable receipt identifiers allow independent ordering and matching. An export that collapses both times and drops the identifiers fails that task.
