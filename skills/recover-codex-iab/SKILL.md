---
name: recover-codex-iab
description: "Diagnose an unavailable Codex in-app browser (iab) in a desktop chat and verify direct control by retrying one selected chat at a time."
metadata:
  category: Application testing
---

# Recover the Codex in-app browser

## Inputs

Identify the affected desktop chats, the original chat to return to, a safe entry URL, the permitted interaction and the stopping point. Confirm authorization to switch chats and send follow-ups. A diagnostic request alone grants neither. Use only the requested browser.

The [desktop browser guide](https://developers.openai.com/codex/app/browser/) covers local sites and site permissions. [Multiple tabs in one task](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app) do not establish support for simultaneous control across chats. A [macOS issue report](https://github.com/openai/codex/issues/65966) describes the same ownership error in scheduled work. Use the report as a diagnostic clue.

## Procedure

1. Separate browser discovery from navigation. Record the failed step and preserve the original outcome. If available, check only the matching chat and time in desktop diagnostics. A failed `getInfo` with `IAB browser belongs to another task.` establishes an ownership conflict before navigation. The generic `Browser is not available: iab` alone leaves the cause unknown. Omit identifiers, raw logs and page data from shared evidence.
2. Verify the target is still running. For first-use tests, pin one build, isolate site state per tester and keep the original neutral brief. A new port separates web origins but cannot prove a fresh account or profile.
3. Use `navigate_to_codex_page` with the affected thread ID. Confirm navigation succeeded before using `send_message_to_thread` in that same chat. Keep its tab visibility setting unchanged. The `visible` option controls a tab. It does not select a conversation.
4. Keep the chat selected while its own operator opens the page in iab, visually checks it, performs a permitted action and verifies the visible response. Wait for that turn to end. Match the returned turn ID in `read_thread` so an earlier result cannot count as the retry. Check its tool results and endpoint before switching to the next chat. A queued panel, a screenshot from the lead or a successful tab creation alone cannot establish direct interaction.
5. Return to the original chat after the last attempt. Stop only previews you started. If ownership still fails, record the blocked chat and ask the user to select it manually if needed. Respect permission denials. Avoid changing site settings, clearing data, interrupting other tasks or substituting a different browser.

## Verdict

Report the initial and repeat results per chat. Count direct control only after a visible response to the operator's own action. Mark missing access blocked and incomplete evidence partial. If the browser reaches a site error, investigate that stage separately. Keep product completion and safety stops separate from browser recovery.

## Example

An editor can open a local demo. Two reviewers requesting visible tabs and one requesting a hidden tab all encounter the same task ownership error. The lead selects each chat in turn. Each reviewer opens a separate preview, chooses a sample and sees its details. Count three recovered chats and leave any unattempted submission untested.

In a desktop trial, all three previously blocked chats regained direct control in sequence, including the one using `visible:false`. Successful discovery matched the requesting chat in each case. This supports trying sequential selection first. The trial did not isolate the effect of selection from timing or establish a universal concurrency limit.
