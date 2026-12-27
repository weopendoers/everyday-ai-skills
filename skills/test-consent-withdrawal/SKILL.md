---
name: test-consent-withdrawal
description: "Check whether withdrawing an optional sharing choice still stops queued work and stale tabs after a restart."
metadata:
  category: Application testing
---

# Test withdrawal of consent

## Inputs

Use a disposable profile, two tabs sharing a preference store, fictional data, a controllable delay between eligibility check and write, and an isolated receiver. Never use a live analytics account. Identify the sharing purpose, withdrawal control and activities that should remain available.

## Procedure

1. **Establish a control.** With sharing off, try the action in both tabs. Confirm receiver silence. Enable sharing once and repeat. Confirm the expected request arrives. Otherwise silence is ambiguous.
2. **Withdraw.** In one tab pause the next optional task after it reads permission, before writing progress or transmitting. Withdraw in the other tab. Check confirmation and durable choice. Record already-started requests separately.
3. **Resume.** Release the task. Check saved permission and receiver. Repeat with an old callback awaiting a lock, then with withdrawal between the last check and a progress write. Check for stale permission restoration even if the send was dropped.
4. **Restart.** Reload both tabs and repeat the ordinary action. Verify sharing stays off and work remains intact. If possible, block preference removal and withdraw again. Check for a visible warning and retry path. Restore storage and retry in the disposable profile.
5. **Grant again.** Repeat withdrawal, keeping the task paused through a new grant. Give old and fresh actions distinct fictional labels. Release the task. Only the fresh action may start a send. Repeat with a narrower grant if supported. Include late eligibility responses and first-run setup writes. Permission for future actions does not authorize queued work.

## Verdict

Report event order, saved choice, attempts started after withdrawal, receiver evidence, restart state and unavailable checks. Fail on stale self-authorization, an optional request starting while permission is off, replay under a later grant or UI confirmation that a still-usable grant was removed. Pass a tested case only with an effective positive control, verified revocation and preserved core work. Mark unobserved cases unverified. Simulated interleavings cannot establish real browser behavior.

## Example

A reader opts in to sharing article counts. A second tab reads that choice and prepares a visit update. The first tab opts out. A visit write that restores the old enabled flag fails even if a network outage hides the next request. A progress write that leaves the grant absent and drops the pending request passes when the next visit after restart also stays private.
