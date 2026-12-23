---
name: check-skill-overlap
description: "Decide whether a proposed skill duplicates a catalog entry or needs a separate trigger by comparing actual outcomes."
metadata:
  category: Skill maintenance
---

# Check skill overlap

## Inputs

Start with one proposed request, expected output, failure case and the available catalog. Use names, descriptions and examples to shortlist neighbors. Load only those procedures.

## Procedure

1. For each neighbor, identify the required inputs, action permissions and observable stopping point. Compare those with the proposal even when the titles use different words.
2. Walk the same synthetic request through both procedures. Look for a distinguishing request where only one result is useful. Check the reverse direction as well.
3. If both deliver the same result, point to the existing skill. If a new failure should change its verdict, recommend one additional case. If each can finish independently and serve a different request, propose separate descriptions that make this visible.

## Verdict

Return reuse, extend or create with the nearest match, distinguishing example and evidence. When a maintained script already delivers the full result, recommend reusing that tool directly. If the catalog is incomplete, limit the conclusion to the entries actually reviewed. Leave files, names and permissions unchanged.

## Example

Checking that a backup restores into the same app differs from checking whether a spreadsheet can read exported records. A restore can pass while independent use fails. Keep those separate. A new zero-value restore case belongs in the existing restore check.
