---
name: review-outgoing-commits
description: "List the commits a proposed branch push would send, flag unrelated work and identify deployment triggers before publishing."
metadata:
  category: Release engineering
---

# Review outgoing commits

## Inputs

Use the checkout, intended change, source commit and independently confirmed destination details. Keep the review read-only and the path list private.

## Procedure

1. Resolve the source to a full commit ID. Check both fetch and push destinations locally against the intended owner and repository. Stop on unexpected or multiple destinations.
2. Require current evidence of the exact target tip. A cached tracking ref alone leaves the result unverified. For a new branch in an existing repository, use the agreed base and label the result a comparison against that base.
3. Run the [offline helper](scripts/review_outgoing.py) with Python 3.9+ from the checkout. Set `skill` to this skill folder's absolute path. Use full local commit IDs. Substitute `--empty-remote` for the target only when the destination is confirmed empty.

   ```sh
   python3 "$skill/scripts/review_outgoing.py" "$target" "$source"
   ```

   Review every listed commit and compare the combined path list with the net diff. It includes intermediate reversions and differences against every merge parent. Inspect file contents privately for unrelated or sensitive material.

4. Check active push workflows and branch filters for publication side effects. Record whether the target moved during review.

## Verdict

Exit 0 indicates compatible local history, 1 a divergent or behind source and 2 insufficient evidence. The helper highlights changed GitHub workflow paths. Unchanged automation can still deploy. Return source and target IDs, unrelated changes, divergence and deployment effects. Mark unresolved evidence as unknown. A clean review grants no push permission. Recheck the remote tip before a separate push.

## Example

A branch adds a fix after an unrelated draft and then deletes the draft. The net diff looks clean. Flag the earlier draft because the push carries its history.
