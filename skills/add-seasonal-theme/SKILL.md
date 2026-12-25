---
name: add-seasonal-theme
description: "Plan, preview, implement or review a temporary holiday or event theme for a website or app, including timed changes and automatic restoration of the usual design."
metadata:
  category: Release engineering
---

# Add a seasonal theme

## Inputs

Identify the occasion, audience, affected screens, usual appearance and primary user task. Establish whether the request is for advice, a preview, implementation, review or release. Stop at the requested stage. For review alone, assess the existing theme against the checks below without changing it.

## Procedure

1. **Decide what belongs.** Choose a familiar part of the interface with room for a small visual change or a short, audience-appropriate greeting. Preserve the identity, reading order and main action. If the addition distracts from a sensitive or urgent task, recommend a quieter location or leaving the screen unchanged.
2. **Define the window.** Propose a start and a natural stopping point when unspecified. Use the visitor's local calendar for personal greetings or a named time zone for a synchronized event. State the choice. Give each phase an inclusive start and exclusive end with explicit years. Default to a single occurrence. Recheck dates that move between years.
3. **Compare with the original.** Preview each distinct state alongside the usual screen. Check narrow and wide layouts, including the full range of existing motion. Keep controls reachable by touch and keyboard, decorative elements out of the accessibility tree and meaningful greetings readable. Respect reduced motion.
4. **Make removal automatic.** Keep the ordinary interface as the fallback. Isolate the temporary changes and derive the active state from the current time. Reevaluate at each boundary and when an open view resumes, even if it skipped several phases. Remove expired decoration and its behavior without a refresh, a follow-up release or a reminder. Keep preview controls and simulated dates out of production.
5. **Rehearse the transitions.** Use an isolated clock to compare fresh visits and an already open view just before, at and after each boundary. Resume a suspended view after expiry. Check another time zone and a later year. Compare the restored screen and primary interaction with the baseline. Check that expired greetings do not persist in cached views or search results.
6. **Preserve the reference.** For an authorized release, follow the project's release process and verify the current state on the live entry point. Save the design, timing rationale and a preview or revision in the project's usual location so a future occasion can reuse the approach independently of the old dates.

## Verdict

Report the stage reached, schedule, time zone and recurrence. Distinguish simulated transitions from live observations. A wrong state or blocked action fails the check. Mark missing evidence unverified. A static preview alone cannot establish automatic restoration.

## Example

A community site wants a weekend accent through Sunday. Use a small motif beside the welcome text and end it at the start of Monday in the community's time zone. If a fresh visit looks normal on Monday but a resumed Sunday tab still shows the motif, restoration fails.
