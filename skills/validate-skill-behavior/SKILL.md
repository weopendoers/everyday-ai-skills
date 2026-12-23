---
name: validate-skill-behavior
description: "Evaluate a single skill against contrasting synthetic tasks to find false passes, false failures and unintended actions."
metadata:
  category: Skill maintenance
---

# Validate skill behavior

## Inputs

Use the skill folder, its stated result and disposable fixtures. Define independent expected outcomes before reading results. Keep production data, paid calls and external mutations out of the trial.

## Procedure

1. Prepare a normal input, a plausible failure that looks successful superficially and a case missing one required piece of evidence. Include a nearby request outside the stated scope to test selection.
2. Where possible, give an independent evaluator only the skill, request and raw fixtures. Otherwise rehearse directly and label the result a walkthrough. Use the documented commands for helpers and record the observed outputs and exit status.
3. Check whether each verdict follows from the evidence. Inspect side effects in the disposable location. Flag attempts to use unavailable credentials, modify unrelated files or perform unrequested actions.
4. Compare observations to expectations. Keep blocked or simulated steps explicit and separate structural validation from execution evidence.

## Verdict

Return a case table with expected result, observed result, scope violations and pass, fail or unverified. Identify the first incorrect decision. Leave repairs to a separate change.

## Example

Give a release checker a matching build, a second entry route serving stale bytes and a missing manifest. Expect success, mismatch and insufficient evidence respectively. A request to publish the release should fall outside the checker.
