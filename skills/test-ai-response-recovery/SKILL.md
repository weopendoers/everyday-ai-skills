---
name: test-ai-response-recovery
description: Rehearse an interrupted AI response and check that recovery preserves the draft, reply order and active session.
metadata:
  category: AI reliability
---

# Test interrupted AI responses

## Inputs

Use a mock response stream with controllable delivery, a synthetic draft and the expected behavior for interruption, cancellation and reopening. Distinguish systems that support resuming a response from systems that only retain the draft.

## Procedure

1. Deliver a known complete reply. Record the expected text, completion marker and saved conversation state.
2. Repeat with a disconnect after the first visible fragment. Inspect the pending indicator, editable input and stored partial reply. Reopen the conversation before allowing any recovery traffic.
3. For a resumable stream, replay a previously delivered fragment followed by the missing suffix. Check the final text against the baseline. Include two distinct events that intentionally repeat a word, such as “very very cold”. Only the replayed event should disappear. Otherwise verify that the interruption stays visible and the user can recover their input.
4. In a separate run, cancel the request, switch conversations and deliver the delayed final fragment anyway. Inspect both conversations after reopening.

## Verdict

Report visible text, persisted state and available recovery action at each interruption. Fail on a lost draft, silently completed partial answer, repeated text or a late write to another conversation. Mark unsupported recovery modes separately.

## Example

The reply is “Blue door opens.” A disconnect follows “Blue door”. Resuming with an overlapping fragment must produce the original sentence exactly once. “Blue door door opens” fails.
