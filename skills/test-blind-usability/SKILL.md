---
name: test-blind-usability
description: "Run or assess an unaided first-use trial on a working interface, separating direct observation from coached, relayed and repeat checks."
metadata:
  category: Application testing
---

# Test blind usability

## Inputs

The study owner needs a candidate build, a user goal, the intended starting state, authorized test materials, safety limits and an independent tester. Record whether the tester is a person or an agent. Keep the evaluation plan private. A participant who has read the solution, implementation or prior findings can still do a directed check.

## Procedure

1. Before testing, fix the success criteria, stopping conditions, relevant devices and required repetitions. Pin the candidate for each wave. Decide what counts as help and where the clock starts and stops.
2. Give each fresh tester only the ordinary entry point, user situation, goal, safe materials and safety boundaries. Omit routes to the answer, expected actions and other participants' findings. Check for inherited context. Arrange participants only within existing authorization.
3. Verify the starting state separately. A fresh profile may still use a returning account. First enrollment needs an authorized identity with no prior use or grant. An invited account tests invited enrollment only. Never share credentials. Record who performs any protected step.
4. Let the tester personally operate and visually inspect the rendered product in the permitted environment. Observe the full unaided attempt before asking follow-ups. Capture the first choice, visible response, hesitation, backtracking, elapsed time, help and exact endpoint. Use sanitized first-hand evidence. Stop at safety limits. Preserve the unaided endpoint even if help follows.
5. Ask what happened, what persisted or left the device and what the tester would do next. Probe wording, layout, focus and recovery after recording the initial outcome. Vary relevant experience, input method and device across fresh trials. Label emulation.
6. After a change, separate the reporter's directed recheck from fresh trials on the new candidate. Keep the previous outcomes.

## Verdict

For each goal and build, give unaided successes over assigned trials, with assisted, declined, stuck, failed and blocked attempts visible. Apply the agreed threshold only to eligible evidence. Missing direct control or visual access blocks a hands-on check. A relay, script or shared capture can support a separate finding. Count only the stages actually exercised. Agent trials cannot establish human success rates.

## Example

“Your train leaves soon. Find something you saved yesterday to read on the way.” A tester opens a saved story but needs a hint to make it available offline. Record unaided discovery and assisted offline preparation separately. If the operator then disables the network and reopens the story, that verifies function under those conditions. It adds no fresh first-use trial.
