---
name: verify-project-handoff
description: "Rehearse taking over a software project from its written checkpoint alone and identify the first missing, stale or unsafe instruction."
metadata:
  category: Release engineering
---

# Verify a project handoff

## Inputs

Start from the named entry document, governing instructions, authorized checkout and a safe verification environment. Prefer a fresh maintainer without project history. If the author or an informed reviewer performs the drill, label it a walkthrough and leave independent takeover unverified.

## Procedure

1. Follow only the entry point and its documented references for the first pass. Without chat history or hints, write down the intended outcome, revision, active writers, acceptance blockers, pending external operations and proposed next action. Record where the first guess would be necessary.
2. Compare the recorded snapshot with read-only evidence of branch, revision, index, working files, relevant worktrees and available receipts. Distinguish later changes from errors already present at the checkpoint. Flag a moving target and identify each observation by revision or time.
3. Inspect the next command before running it. Check prerequisites, indirect scripts, network access, costs and write destinations. Run a permitted, non-destructive check in isolation if needed. Preserve active edits. Never replay an uncertain operation or use live credentials to complete a drill. A documented stop can be the correct outcome.
4. Compare observed results with the documented expectation. Verify the reader can identify who owns the next action, which checks remain and when to stop. A green build alone cannot answer these questions.
5. Only after recording the first pass, consult other authorized records for omissions or contradictions. Identify the smallest correction and its authoritative source. Keep the original drill result separate from any later retest.

## Verdict

Pass the handoff when a fresh maintainer can reproduce the safe checkpoint and correctly choose the next action or documented stop. Fail for consequential missing or misleading instructions, including a hidden blocker or unsafe retry. Report minor drift separately. If a required check lacks access, distinguish an inconclusive drill from a correctly documented project blocker. Return the first divergence, evidence and proposed correction. Leave the project and assignments unchanged.

## Example

The entry document lists passing tests and suggests publishing. The linked verification runs successfully. A second pass finds an unlinked review on the same revision with a required recovery test still failing. The handoff fails. If the entry instead links that review and directs the reader to wait for the recovery fix, the drill can pass while the release stays blocked.
