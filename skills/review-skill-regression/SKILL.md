---
name: review-skill-regression
description: "Patch an existing skill when a verified incident demonstrates a missing decision or misleading verdict in its procedure."
metadata:
  category: Skill maintenance
---

# Review a skill regression

## Inputs

Identify the affected skill, the old expected result, a sanitized incident and evidence of the correct outcome. Check the applicable permission to edit locally. Use the smallest fixture that still reproduces the failure.

## Procedure

1. Replay the previous instructions against the fixture and locate the decision that allowed a false pass, false failure or unsupported claim. If the operator skipped a clear step, record that separately.
2. Change the narrowest instruction or helper responsible. Keep a provider-specific workaround conditional on its actual prerequisite. Preserve existing triggers, supported environments and permission boundaries.
3. Add a contrasting case where the original behavior should still pass. Rerun both cases and relevant helper tests. For an instruction-only change record the decisive observation from each walkthrough.

## Verdict

Report the old and new verdicts, the evidence that justified the patch and the checks run. If the failure cannot be reproduced or requires new authority, leave the skill unchanged and identify the unresolved decision.

## Example

A restore compared only total counts and missed an unknown value converted to zero. Add a comparison by record and field. The corrupted case must fail while a genuine recorded zero must still pass.
