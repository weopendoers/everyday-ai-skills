---
name: test-consent-withdrawal
description: "Check whether withdrawing an optional sharing choice still stops queued work and stale tabs after a restart."
metadata:
  category: Application testing
---

# Test withdrawal of consent

## Inputs

Use a disposable profile with two tabs sharing a preference store, fictional data, a controllable delay between an eligibility check and a later write, and an isolated receiver. Identify the sharing purpose, the withdrawal control and which activity should remain available after withdrawal. Do not use a live analytics account.

## Procedure

1. Start with sharing off. Exercise the action in both tabs. Confirm the receiver is quiet. Enable sharing once, repeat and confirm the expected request arrives. Without this positive control, silence is ambiguous.
2. In one tab, pause the next optional task after it reads permission but before it writes progress or begins transmission. Withdraw permission in the other tab. Observe its confirmation and the durable choice. Note requests that started before withdrawal separately.
3. Release the paused task. Observe both the stored permission and receiver. Repeat with an old callback waiting for a lock, and with withdrawal between the last check and a progress write. Check whether a stale snapshot can restore permission even when this particular send was dropped.
4. Reload both tabs and perform the ordinary action again. Verify that sharing stays off and the user's work is intact. If possible, block preference removal and repeat withdrawal. Look for a visible warning and a retry path. Restore storage and retry in the disposable profile.
5. Repeat with the task still paused when a new grant is made after withdrawal. Give the old action and a fresh action different fictional labels. Release the task and check that only the fresh action can start a send. If the service supports multiple levels, repeat with a narrower grant. Include any late eligibility response or first-run setup write. Keep consent to future actions separate from authorization of queued work.

## Verdict

Report the ordering, saved choice, attempts started after withdrawal, receiver evidence, restart state and any unavailable checks. Fail if a stale task reauthorizes itself, an optional request starts while permission is off, an old action is replayed under a later grant, or the UI confirms removal while the grant remains usable. Pass a tested case only with an effective positive control, verified revocation and preserved core work. Mark unobserved cases unverified. A simulated interleaving does not establish behavior in a real browser.

## Example

A reader opts in to sharing article counts. A second tab reads that choice and prepares a visit update. The first tab opts out. A visit write that restores the old enabled flag fails even if a network outage hides the next request. A progress write that leaves the grant absent and drops the pending request passes when the next visit after restart also stays private.
