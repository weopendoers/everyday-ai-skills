---
name: audit-tutorial-accuracy
description: Check the labels, step order and promised results of one written tutorial against a specified application revision.
metadata:
  category: Product demonstrations
---

# Audit tutorial accuracy

## Inputs

Identify the tutorial revision, target build, entry route, user role, language and device class. Determine whether the instructions describe the full application or a limited sample.

## Procedure

1. Split the tutorial into numbered actions. For each, record the prerequisite state, visible label and expected next state.
2. Start a fresh fictional session for the target role. Follow the written path literally. Record the first point where a reader would need to guess. For a source-only review, trace the controls and handlers in the target revision. Missing static text alone cannot disprove a dynamically rendered action.
3. For a missing control, check whether a role, viewport, feature flag or prior step explains it. Follow the shortest verified replacement path and resume the remaining checks.
4. Use simulated services for paid or external actions. Label observations from source code separately from rendered behavior. Leave unreachable steps unverified.
5. Compare the final visible result to the tutorial's promise. Preserve intentional differences between a sample and the full product.

## Verdict

Return a discrepancy table with step, quoted label, observed path, evidence, impact and minimal suggested correction. Mark each step verified, inaccurate or unverified. Leave the published tutorial untouched.

## Example

A guide says to choose **Export** in **Settings**. On the specified build the button is inside **Settings → Backups**. Confirm that it produces the expected file with fictional data. Report the missing navigation step even if the file itself is correct.
