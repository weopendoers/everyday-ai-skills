---
name: coordinate-parallel-sessions
description: "Plan and supervise parallel work on one software change, keep independent Codex chats verifiable and resumable, and test the combined revision."
metadata:
  category: Application testing
---

# Coordinate parallel sessions

## Inputs

Use this procedure when separate contributions must work together. A single build check or deployed site comparison against its manifest can stand alone. Gather the requested outcome, acceptance criteria, applicable guides, available sessions, authorized actions, shared starting revision and user requirements for sessions or models.

## Before opening sessions

- **Choose the requested session type.** Prefer new independent Codex chats over in-session subagents for parallel work. In Codex, requests for multiple sessions or chats mean separate persistent sidebar chats the user can inspect and resume. Create them only on explicit user request. General delegation permission is insufficient. Honor explicit requests for subagents. If the requested type is unavailable, report the blocker, continue within scope and get approval before substituting another type.
- **Keep one layer of independent chats.** Agent-created sessions cannot open more independent chats. Work locally, use authorized in-session subagents or flag extra work for the lead. Include this limit and the lead’s identity in every assignment so both survive restarts.
- **Keep one lead.** The initiating session owns supervision, coordination, review and integrated acceptance until an authorized transfer. At transfer, record the outgoing and incoming leads, target revision, active writers, incomplete reviews and uncertain external actions. Reconcile actual state before the successor assigns work. Preserve one reporting line and all delegation limits.
- **Limit each wave** to the lead’s capacity to resolve dependencies, review changes and test results. Count active assignments and pending reviews. Queue excess work until capacity returns.

## Procedure

1. **Define the combined check first.** Agree on interface contracts, errors and compatibility. Identify a failure possible even if each component passes. Assign checks for each important interaction. Keep tightly coupled edits together.
2. **Plan the first wave.** Assign roles by outcome and reserve integration time. Name who will challenge consequential claims and verify corrections. Authors cannot independently approve their work.
3. **Assign owners** using the brief below. Each participant personally reads the root and applicable `AGENTS.md` files before starting, then confirms checkout and tools. Use separate worktrees for concurrent edits where practical. Allow one writer per shared file, generated output or test environment. On overlap, pause those writes, preserve both contributions and name the person responsible for reconciliation.
4. **Set up requested persistent Codex chats.**
   - Identify the project with `list_projects`. For each chat call the Codex app’s `create_thread` with that project, a distinct title and assignment brief. Set the requested model and reasoning effort (`thinking`) where supported. If a required setting is unavailable, report it and get approval before substituting.
   - Verify project, sidebar title and thread ID or local app link in the app’s thread list or details. Never create a share link. Check actual model and effort for each relevant run against thread or run evidence. Report unknowns and mismatches. Creation inputs alone cannot verify execution.
5. **Supervise.** At agreed milestones the lead checks progress, resolves blockers and coordinates dependencies before opening more chats. Keep one row per required check with owner, chat ID or local link, target revision or artifact, expected behavior, current evidence and next action. Update at each handoff or blocker so work can resume from the last verified point. Inspect each diff and test result before integration. A finished session can leave checks open.
6. **Handle limited access.** Reassign ordinary checks within authorization or retry when access changes. Never bypass a denial. Credit the original observer and share only minimal sanitized evidence. Count one capture once across reviews. For blind first use, give an unexposed tester a neutral goal and safety limits. If they cannot personally operate and observe the interface, mark the direct trial blocked. Separate relayed findings.
7. **Verify the combination.** The lead reviews the combined diff and runs or coordinates the relevant suite and interaction checks on the integrated revision. For builds, record configuration and artifact ID. Send that same target to owners for review through authorized follow-up. Separate fresh and previously installed clients where behavior can differ. Preserve user choices.
8. **Close the loop.** Reproduce disputes independently under matching conditions. Return discrepancies to authors and corrections to original reporters for directed verification. Reuse chats by ID only with explicit follow-up authorization and tool support. If blocked, identify the chat to resume. Rerun affected checks and the interaction on the correction. Reassess first use with fresh testers. Carry forward only evidence that still applies. No verdict authorizes publication or deployment.

Use these messages with only the fields relevant to the task.

| Message | Fields |
| --- | --- |
| Assignment | Lead · owner · no further independent chats · outcome · guides · base and workspace · allowed paths and actions · dependencies · checkpoint · acceptance check |
| Handoff | Revision · changed paths · checks run and results · blockers · integration risks |
| Recheck | Integrated revision or artifact · environment · expected behavior · observed result · who observed it · remaining gap |

## Verdict

Report the integrated target and one result per required check. For persistent Codex chats, include project, title, thread ID or local app link, observed model and reasoning effort per required run in the private report.

- **PASS** requires matching session and behavioral evidence.
- **FAIL** applies when a required behavior or setting is demonstrably wrong.
- Keep **PARTIAL** (incomplete coverage), **BLOCKED** (unmet dependencies) and **UNTESTED** (no qualifying attempt) open. Name the owner and next check for each gap.

Distinguish local integration, publication, deployment and live verification.

## Example

The user requests three independent chats. The lead can supervise and test two at once and queues the third. One adds encrypted exports, another a local activity log. The logging owner flags a dependency to the lead without opening another chat. Both pass individually. The lead exports a fictional archive on the integrated build with logging enabled. The file appears without a log event. The logger misses the new file type. The combined check fails.

The logging owner adds the type and a regression test. On the corrected build, the only session with browser access confirms one export produces one event without filename or contents. A second session checks that observation against the agreed fields. If two independent browser runs were required, the second remains unverified. The lead records the result and starts the third chat when review and test capacity allows.
