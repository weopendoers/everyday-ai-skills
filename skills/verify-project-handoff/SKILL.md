---
name: verify-project-handoff
description: "Rehearse taking over a software project from its written checkpoint alone and identify the first missing, stale or unsafe instruction."
metadata:
  category: Release engineering
---

# Verify a project handoff

## Inputs

Use the named entry document, governing instructions, authorized checkout and safe verification environment. Prefer a fresh maintainer without project history. Label author or informed reviewer drills as walkthroughs and leave independent takeover unverified.

## Procedure

1. **First pass.** Use only the entry point and documented references, without hints or chat history. Record the intended outcome, revision, active writers, acceptance blockers, pending external operations, proposed next action and first point requiring guesswork.
2. **Snapshot.** Compare read-only evidence of branch, revision, index, working files, relevant worktrees and available receipts with the checkpoint. Separate existing errors from later changes. Flag moving targets. Record revision or time per observation.
3. **Safety.** Inspect the next command before running it. Check prerequisites, indirect scripts, network access, costs and write destinations. If needed, run a permitted non-destructive check in isolation. Preserve active edits. Never replay uncertain operations or use live credentials for the drill. A documented stop can be correct.
4. **Results.** Compare observations with documented expectations. Verify the reader can identify the next action’s owner, remaining checks and stop conditions. A green build alone cannot establish this.
5. **Second pass.** Only after recording the first pass, check other authorized records for omissions or contradictions. Identify the smallest correction and authoritative source. Separate retests from the original result.

## Verdict

Pass when a fresh maintainer can reproduce the safe checkpoint and correctly choose the next action or documented stop. Fail consequential omissions or misleading instructions, including hidden blockers and unsafe retries. Report minor drift separately. For missing access to required checks, distinguish inconclusive drills from correctly documented project blockers. Return the first divergence, evidence and proposed correction. Leave the project and assignments unchanged.

## Example

The entry document lists passing tests and suggests publishing. The linked verification runs successfully. A second pass finds an unlinked review on the same revision with a required recovery test still failing. The handoff fails. If the entry instead links that review and directs the reader to wait for the recovery fix, the drill can pass while the release stays blocked.
