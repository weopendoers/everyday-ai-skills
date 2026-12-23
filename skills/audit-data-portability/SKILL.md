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

## Verdict

Report the downstream task, recoverable fields, ambiguous fields, missing records and required external services. An application-specific backup may restore correctly while leaving independent use unverified.

## Example

Two purchases share the same local hour during a clock change. Distinct offsets and stable receipt identifiers allow independent ordering and matching. An export that collapses both times and drops the identifiers fails that task.
