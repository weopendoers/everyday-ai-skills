---
name: write-project-handoff
description: "Prepare a restart checkpoint for interrupted software work so a successor can resume active assignments without repeating external actions."
metadata:
  category: Release engineering
---

# Write a project handoff

## Inputs

Identify the project, current lead, goal, applicable instructions, active work, last verified revision, available receipts and authorized documentation location. Reuse project records where possible. Return a draft if edits are outside scope.

## Procedure

1. **Inspect.** Check the actual checkout, branch, revision, index, working changes and relevant worktrees. Distinguish last verified artifact, current source, outstanding edits and confirmed remote state. Mark unavailable or changing items with their last observation. Preserve others’ work.
2. **Orient.** Keep the restart entry short. Record current priority, acceptance conditions, decisions constraining the next step and important failed approaches. Link authoritative records.
3. **Record ownership.** Identify the active lead. For each unfinished assignment, list owner, permitted write scope, dependencies, last handoff and pending review. Separate queued tasks from active writers. Keep resumable references only in approved private records. Never start replacement sessions or transfer control by documenting work.
4. **Reconcile.** Check consequential actions against evidence. For each pending charge, grant, upload or release, record intended target, last known state, safe receipt reference and verification without replay. Keep unknown outcomes open. Omit secrets, private content, access links and raw provider responses.
5. **Resume.** Give the first safe action, working directory, prerequisites, expected result and stop condition for unexpected state. List blockers, the smallest resolution for each and actions still requiring authorization.
6. **Verify.** Recheck shared paths before writing. Update only owned sections. Reread the entry, follow links and check for later edits invalidating the snapshot. Name the tested revision without predicting the document’s own future commit ID.

## Verdict

Return the checkpoint or draft, observation point and unresolved discrepancies. Make clear what can proceed, what must wait and who owns it. Flag unknowns explicitly. Independent recovery stays unverified until someone else follows the record.

## Example

An upload timed out while another contributor was revising help text. The handoff identifies the tested package, the contributor's active path and the last confirmed deployment. It directs the successor to inspect the deployment history for that package before considering another upload. The timeout alone cannot establish failure.
