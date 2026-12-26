---
name: coordinate-parallel-sessions
description: "Plan and supervise parallel work on one software change, keep independent Codex chats verifiable and resumable, and test the combined revision."
metadata:
  category: Application testing
---

# Coordinate parallel sessions

## Inputs

Start with the requested outcome, acceptance criteria, applicable project guides, available sessions, allowed actions and a shared starting revision. Identify any user requirements for the sessions or model. Use this procedure when separate contributions must work together. A single build check or a comparison of an already deployed site with its manifest can stand alone.

## Before opening sessions

- **Prefer new, independent Codex chats over in-session subagents** for parallel assignments. Each persistent sidebar chat gives the user a record they can inspect and resume. Create chats only on explicit user request. General delegation permission is insufficient. Honor an explicit request for subagents. If the requested kind is unavailable, report the blocker, continue work within scope and get approval before substituting another kind.
- **Keep delegation to one layer of independent chats.** If another agent created your session, do not open more independent chats. Work locally, use in-session subagents only when authorized, or flag additional work for the lead. Mark every assignment with the lead's identity and this restriction so it survives a restart.
- **Keep one active lead.** The initiating session owns supervision, coordination, review and integrated acceptance until an authorized transfer. At transfer, record the outgoing and incoming lead, target revision, active writers, incomplete reviews and uncertain external actions. Reconcile the actual state before the successor assigns more work. Preserve one reporting line and existing delegation limits.
- **Limit parallel work to review capacity.** Count active assignments and pending reviews against the lead's ability to resolve dependencies, review changes and test the result. Queue excess work. Start another batch only when there is capacity.

## Procedure

1. **Define the combined check first.** Agree on interface contracts, errors and compatibility. Identify a failure that could occur even if every component passed alone. Assign a check for each interaction that matters. Keep tightly coupled edits together.
2. **Plan the first batch.** Choose roles by outcome and reserve time for integration. Identify who will challenge each consequential claim and who will verify corrections. The author cannot provide independent approval. In Codex, a request for multiple sessions or chats means separate persistent sidebar chats.
3. **Assign owners.** Give each participant a brief using the fields below. Each participant reads the root and applicable `AGENTS.md` files itself before starting work, then confirms its checkout and available tools. Use separate worktrees for concurrent edits where practical. Give shared files, generated outputs and shared test environments one writer at a time. If edits overlap, pause those writes, preserve both contributions and name the owner who will reconcile them.
4. **Set up persistent Codex chats.** For an explicit request, identify the intended project with `list_projects` and use the Codex app's `create_thread` with that project, a distinct title and the assignment brief for each chat. Set the requested model and reasoning effort (`thinking`) when supported. If a required setting cannot be selected, report the blocker and get approval before using different settings. Confirm the project, sidebar title and thread ID or app link using the app's thread listing or details. Use a local app link or ID without creating a share link. Check the actual model and effort for the relevant run against thread or run evidence and report any mismatch or unknown setting. The creation inputs alone do not verify execution.
5. **Supervise active work.** The lead checks progress at agreed milestones, resolves blockers and coordinates dependencies before opening more chats. Keep one row per required check with its owner, chat ID or local link, target revision or artifact, expected behavior, current evidence and next action. Update it at each handoff or blocker so work can resume from the last verified point. Inspect each actual diff and test result before integrating. A finished session can still have an unfinished check.
6. **Handle limited access.** Reassign ordinary checks within authorization or retry when access changes. Never bypass a denial. Credit the original observer and share only the minimum sanitized evidence. Multiple reviews of one capture provide one observation. For blind first use, give an unexposed tester a neutral goal and safety limits. If the tester cannot personally operate and observe the interface, record the direct trial as blocked. Keep relayed findings separate.
7. **Verify the combination.** The lead reviews the combined diff and runs or coordinates the relevant suite and interaction checks on the integrated revision. For a build, record the configuration and artifact identifier. Give the owners that same target for review through an authorized follow-up. Separate fresh and previously installed clients when their behavior can differ. Preserve existing user choices.
8. **Close the loop.** Reproduce disputed findings independently under matching conditions. Return a discrepancy to the author and the correction to the original reporter for directed verification. Reuse their chats by ID only with explicit follow-up authorization and tool support. If blocked, identify the chat to resume. On the corrected revision rerun affected checks and the interaction. Reassess first use with fresh testers. Carry forward only evidence that still applies. A verdict grants no permission to publish or deploy.

Use these compact messages when coordinating work. Include only fields relevant to the task.

| Message | Fields |
| --- | --- |
| Assignment | Lead · owner · no further independent chats · outcome · guides · base and workspace · allowed paths and actions · dependencies · checkpoint · acceptance check |
| Handoff | Revision · changed paths · checks run and results · blockers · integration risks |
| Recheck | Integrated revision or artifact · environment · expected behavior · observed result · who observed it · remaining gap |

## Verdict

Report the integrated target and one result per required check. For persistent Codex chats, include the project, title, thread ID or app link, and observed model and reasoning effort for each required run in the private report. **PASS** requires matching session and behavioral evidence. **FAIL** applies when a required behavior or setting is demonstrably wrong. Keep incomplete coverage (**PARTIAL**), unmet dependencies (**BLOCKED**) and checks without a qualifying attempt (**UNTESTED**) open. Name the owner and next check for each gap. Distinguish local integration, publication, deployment and live verification.

## Example

The user requests independent chats for three tasks. The lead can supervise and test two at a time, so it queues the third. One chat adds encrypted exports and another adds a local activity log. The logging owner flags a dependency for the lead without opening another chat. Both changes pass their own tests. The lead exports a fictional archive on the combined build with logging enabled. The file is created, but no event appears. The export uses a new file type the logger does not recognize. The combined check fails.

The logging owner adds the missing type and a regression test. On the corrected build, the only session with browser access confirms that one export produces one event without the filename or contents. A second session compares that observation with the agreed event fields. If two independent browser runs were required, the second run remains unverified. The lead records the result and starts the third chat once it has capacity to review and test that work.
