---
name: coordinate-parallel-sessions
description: "Coordinate multiple agent sessions on one software change and decide whether the combined revision meets its acceptance criteria, including when only one session can run a required check."
metadata:
  category: Application testing
---

# Coordinate parallel sessions

## Inputs

Start with the requested outcome, acceptance criteria, applicable project guides, available sessions, allowed actions and a shared starting revision. Identify any user requirements for the sessions or model. Use this procedure when separate contributions must work together. A single build check or a comparison of an already deployed site with its manifest can stand alone.

## Procedure

1. **Define the combined check first.** Name one lead and list the required behaviors. Identify a failure that could occur even if every component passed alone. Assign a check for each interaction that matters. Keep tightly coupled edits together.
2. **Assign owners.** Give each session a brief using the fields below. Have it read the applicable guides and confirm the checkout, available tools and any requested model settings. Use separate worktrees for concurrent edits where practical. Give shared files, generated outputs and shared test environments one writer at a time. If edits overlap, pause those writes, preserve both contributions and name the owner who will reconcile them.
3. **Track work by result.** Keep one short row per required check. Record its owner, target revision or artifact, expected behavior, current observation and next action. Update the row when the owner reports a result, hits a blocker or hands off work. Recheck the actual commit and changed paths before integrating. A finished session can still have an unfinished check.
4. **Handle limited access.** If a tool is unavailable, keep independent work moving. Assign the check to a session with authorized access or retry when access changes. Never use another session to bypass a denial. Share only the minimum sanitized observation, including its target and conditions. Distinguish direct observations, simulations and reviews of someone else's evidence. Multiple reviews of one capture provide one observation.
5. **Verify the combination.** The lead reviews the combined diff and runs or coordinates the relevant suite and interaction checks on the integrated revision. For a build, record the configuration and artifact identifier. Send that same target back to the owners for review. Separate fresh and previously installed clients when their behavior can differ. Preserve existing user choices.
6. **Close the loop.** Investigate conflicting results against the same target and conditions. Return a reproducible discrepancy to its owner with the expected and observed behavior. After a correction, identify the new revision, rerun affected checks and recheck the interaction. Retain prior evidence only where its applicability is established. Respect existing authorization at each step. A verdict alone grants no permission to publish or deploy.

Use these compact messages when coordinating work. Include only fields relevant to the task.

| Message | Fields |
| --- | --- |
| Assignment | Owner · outcome · guides · base and workspace · allowed paths and actions · dependencies · acceptance check |
| Handoff | Revision · changed paths · checks run and results · blockers · integration risks |
| Recheck | Integrated revision or artifact · environment · expected behavior · observed result · who observed it · remaining gap |

## Verdict

Report the integrated target and one result per required check. **Pass** requires matching evidence for every required behavior on that target. **Fail** applies when a required behavior is demonstrably wrong. **Unverified** applies when evidence is missing, stale, ambiguous or limited to a simulation where direct observation was required. Retain both failures and open checks in the report. Name the owner and next check for each unresolved item. Distinguish local integration, publication, deployment and live verification when relevant.

## Example

One session adds encrypted exports and another adds a local activity log. Both pass their own tests. The lead exports a fictional archive on the combined build with logging enabled. The file is created, but no event appears. The export uses a new file type the logger does not recognize. The combined check fails.

The logging owner adds the missing type and a regression test. On the corrected build, the only session with browser access confirms that one export produces one event without the filename or contents. A second session compares that observation with the agreed event fields. If this was the only required check, it passes. If two independent browser runs were required, the second run remains unverified.
