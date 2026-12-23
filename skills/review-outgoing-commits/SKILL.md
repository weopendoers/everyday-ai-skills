---
name: review-outgoing-commits
description: "List the commits a proposed branch push would send, flag unrelated work and identify deployment triggers before publishing."
metadata:
  category: Release engineering
---

# Review outgoing commits

## Inputs

Use the checkout, intended change, source commit, push remote and full destination branch. This is a read-only review. Keep credentials out of displayed URLs.

## Procedure

1. Resolve the source to a full commit ID. Check both fetch and push destinations locally against the intended owner and repository. Stop on unexpected or multiple destinations.
2. Obtain the exact target ref from the authorized remote. A cached tracking ref alone leaves the result unverified. Distinguish a confirmed new branch from a failed lookup. For a new branch, identify the agreed base before listing its changes.
3. With both commits available, run `git merge-base --is-ancestor "$base" "$source"` and `git log --oneline "$base..$source"`. Inspect merge parents, the net diff and intermediate commits for unrelated paths or private material, including files deleted later.
4. Check active push workflows and branch filters for publication side effects. Record whether the target moved during review.

## Verdict

Return source and target IDs, included changes, unrelated commits, divergence and deployment effects. Mark unresolved evidence as unknown. A clean review grants no push permission. Recheck the remote tip before a separate push.

## Example

A branch adds a fix after an unrelated draft and then deletes the draft. The net diff looks clean. Flag the earlier draft because the push carries its history.
