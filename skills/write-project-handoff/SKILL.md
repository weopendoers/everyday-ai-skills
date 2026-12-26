---
name: write-project-handoff
description: "Prepare a restart checkpoint for interrupted software work so a successor can resume active assignments without repeating external actions."
metadata:
  category: Release engineering
---

# Write a project handoff

## Inputs

Identify the project, current lead, desired outcome, applicable instructions, active work, last verified revision, available receipts and authorized documentation location. Use existing project records where possible. If edits are outside scope, return a draft.

## Procedure

1. Inspect the actual checkout, branch, revision, index, working changes and relevant worktrees. Distinguish the last verified artifact, current source, outstanding edits and confirmed remote state. Mark anything unavailable or in motion with its last observation. Preserve other people's work.
2. Record the current priority, acceptance conditions, decisions that constrain the next step and important failed approaches. Link to their authoritative records. Keep the entry point short enough to use after an interruption.
3. Identify the active lead and each unfinished assignment, including the owner, permitted write scope, dependencies, last handoff and review still owed. Use resumable references only in an approved private record. Distinguish queued tasks from active writers. Do not start replacement sessions or transfer control by writing a document.
4. Reconcile consequential actions against available evidence. For each pending charge, grant, upload or release, record the intended target, last known state, a safe receipt reference and how to check it without replay. Keep unknown outcomes open. Omit secrets, private content, access links and raw provider responses.
5. Give the first safe action, working directory, prerequisites and expected result. Provide a stop condition if the state differs. List remaining blockers with the smallest way to resolve each. State which actions still need authorization.
6. Recheck shared paths before writing. Update only owned sections. Read the entry point back and follow its links. Check that later edits have not invalidated the snapshot. Identify the revision the checks covered without trying to embed a document's own future commit ID.

## Verdict

Return the checkpoint or draft, its observation point and any unresolved discrepancies. A useful handoff lets the successor decide what can proceed, what must wait and who owns it. Flag unknowns explicitly. Independent recovery remains unverified until someone else follows the record.

## Example

An upload timed out while another contributor was revising help text. The handoff identifies the tested package, the contributor's active path and the last confirmed deployment. It directs the successor to inspect the deployment history for that package before considering another upload. The timeout alone cannot establish failure.
