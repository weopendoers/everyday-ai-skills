---
name: test-workflow-invariant
description: "Try to disprove one user-visible guarantee across interacting components by changing the order or conditions of a real workflow in isolation."
metadata:
  category: Application testing
---

# Test a workflow invariant

## Inputs

Identify one promised behavior, the integrated revision, affected components, a disposable environment and the observable result that would disprove the promise. Use fictional data, isolated receivers and controlled dependencies. Prefer an independent reviewer for a disputed or consequential claim.

## Procedure

1. State the conditions under which the promise holds, the allowed outcomes and an unacceptable result. Derive these from the requirement before inspecting the implementation's preferred path. Include an independent way to observe the result, such as reopening a record or inspecting an isolated recipient.
2. Find where one component assumes another has finished or where their views of the same state can diverge. Choose the smallest plausible interruption, changed selection, stale client or reordered completion that could break the promise. Keep the scenario within supported behavior.
3. Run a normal control on the same build. Establish that the observation would reveal the unwanted effect. For example, show that an expected write reaches the receiver before interpreting its silence. If the control fails, report that separately.
4. Restore the disposable starting state. Change one condition at the boundary. Record the event order, visible result and actual persisted or delivered result. Allow pending work to settle and check again after reopening where relevant. Label any mocked step.
5. Reduce a discrepancy to the shortest reproducible sequence. Keep conflicting observations with their conditions. For a disputed finding, seek an independent replay on the same revision within authorization. After a correction, replay the counterexample and the normal control on the integrated candidate. Preserve the reproducer as a regression case when practical.

## Verdict

A confirmed counterexample fails the guarantee in that scenario. A passing control and matching observations support only the tested conditions. An ineffective observer, inaccessible state or missing required environment leaves the relevant claim unverified. Return the promise, target, event order, expected and observed outcomes, impact and smallest remaining check.

## Example

A print preview promises that the printed version matches the preview. A normal job prints draft A to a disposable queue. Pause a second job after approval, switch the editor to B and resume. The preview still shows A, but the queue contains B. The integrated workflow fails even though preview and printing each pass alone.
