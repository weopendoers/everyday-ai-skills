---
name: recover-codex-iab
description: "Diagnose an unavailable Codex in-app browser (iab) in a desktop chat and verify direct control by retrying one selected chat at a time."
metadata:
  category: Application testing
---

# Recover the Codex in-app browser

## Inputs

Identify affected desktop chats, the original chat, safe entry URL, permitted interaction and stopping point. Confirm permission to switch chats and send follow-ups. A diagnostic request alone authorizes neither. Use only the requested browser.

The [desktop browser guide](https://developers.openai.com/codex/app/browser/) covers local sites and site permissions. [Multiple tabs in one task](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app) do not establish support for simultaneous control across chats. A [macOS issue report](https://github.com/openai/codex/issues/65966) documents the same ownership error in scheduled work. Treat it as a clue.

## Procedure

1. **Locate the failure.** Separate discovery from navigation and retain the failed step and original outcome. Limit desktop diagnostics, if available, to the matching chat and time. Omit identifiers, raw logs and page data from shared evidence.
   - `getInfo` failing with `IAB browser belongs to another task.` confirms a pre-navigation ownership conflict.
   - `Browser is not available: iab` alone leaves the cause unknown.
2. **Confirm the target still runs.** For first use, pin one build, isolate site state per tester and retain the neutral brief. A new port separates origins without proving a fresh account or profile.
3. **Select one chat.** Call `navigate_to_codex_page` with its thread ID. Confirm success before `send_message_to_thread` in that chat. Preserve tab visibility. The `visible` option controls the tab and cannot select a conversation.
4. **Verify the retry.** Keep the chat selected while its operator opens and visually checks the page in iab, performs an authorized action and checks the visible response. Wait for the turn to finish. Match its returned ID in `read_thread` and verify tool results and endpoint before switching. Earlier results, a queued panel, the lead’s screenshot or tab creation alone cannot prove direct interaction.
5. **Return to the original chat** after the last attempt. Stop only previews you started. If ownership still fails, record the blocked chat and ask the user to select it manually if needed. Respect denials. Avoid changing site settings, clearing data, interrupting other tasks or switching browsers.

## Verdict

Report initial and repeat results per chat. Count direct control only after a visible response to the operator’s own action. Mark missing access blocked and incomplete evidence partial. Investigate site errors separately. Distinguish browser recovery, product completion and safety stops.

## Example

An editor opens a local demo. Two reviewers requesting visible tabs and one requesting a hidden tab hit the same ownership error. The lead selects each chat in turn. Each reviewer opens a separate preview, chooses a sample and sees its details. Count three recoveries. Leave any unattempted submission untested.

In a desktop trial, three blocked chats regained direct control sequentially, including the one using `visible:false`. Each successful discovery matched the requesting chat. This supports trying sequential selection first. The trial could neither separate selection from timing nor establish a universal concurrency limit.
