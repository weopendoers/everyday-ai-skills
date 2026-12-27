---
name: test-workflow-invariant
description: "Try to disprove one user-visible guarantee across interacting components by changing the order or conditions of a real workflow in isolation."
metadata:
  category: Application testing
---

# Test a workflow invariant

## Inputs

Identify one promise, the integrated revision, affected components and a disposable environment. Identify what observation would disprove the promise. Use fictional data, isolated receivers and controlled dependencies. Prefer independent review for disputed or consequential claims.

## Procedure

1. **Define the test.** Before inspecting the implementation’s preferred path, derive conditions, allowed outcomes and an unacceptable result from the requirement. Choose an independent observation such as reopening a record or inspecting an isolated recipient.
2. **Find the boundary.** Where might components disagree on state or assume another has finished? Choose the smallest plausible interruption, changed selection, stale client or reordered completion that could break the promise within supported behavior.
3. **Check the control.** Run a normal case on the same build. Confirm the observer could detect the unwanted effect. For example, verify an expected write reaches the receiver before interpreting silence. Report control failures separately.
4. **Vary one condition.** Restore the disposable starting state, then change one condition at the boundary. Record event order, visible outcome and actual stored or delivered result. Let pending work settle. Recheck after reopening where relevant. Label mocks.
5. **Reproduce.** Reduce discrepancies to the shortest reproducible sequence. Retain conflicting observations with their conditions. For disputes, seek authorized independent replay on the same revision. After correction, replay both counterexample and normal control on the integrated candidate. Keep the reproducer as a regression case when practical.

## Verdict

A confirmed counterexample fails the guarantee in that scenario. A passing control and matching observations support only tested conditions. An ineffective observer, inaccessible state or missing required environment leaves the claim unverified. Report the promise, target, event order, expected and observed outcomes, impact and smallest remaining check.

## Example

A print preview promises that the printed version matches the preview. A normal job prints draft A to a disposable queue. Pause a second job after approval, switch the editor to B and resume. The preview still shows A, but the queue contains B. The integrated workflow fails even though preview and printing each pass alone.
