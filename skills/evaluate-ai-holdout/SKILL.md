---
name: evaluate-ai-holdout
description: "Judge an AI feature against unseen cases with frozen criteria, masked ratings and separate controls for consistency."
metadata:
  category: AI reliability
---

# Evaluate AI quality on a holdout

## Inputs

Use a specified product decision, candidate configuration, independent evaluator, authorized dataset and evaluation budget. Identify the relevant population, the evidence a correct answer needs and when abstaining is appropriate. Existing sanitized run records can support a retrospective assessment. This procedure grants no permission to send data or spend money.

## Procedure

1. Before tuning, define the unit of analysis, reference method, primary metrics, minimum coverage, disqualifying errors, treatment of refusals and invalid replies, retry policy and stopping rules. Freeze the rubric and thresholds. Pin the selected build, prompt, model settings, preprocessing and validator before opening the holdout.
2. Have a curator separate development and holdout cases by underlying source, such as person, document or recording. Keep related variants together. Lock references independently of product outputs. Resolve disagreements using the declared rule. Keep private cases and keys away from implementers. Check authorization for the intended processing separately from access to the material.
3. Preassign ordinary cases, negative controls and, where meaningful, repeats and order reversals. Specify what should stay fixed and what should reverse. Randomize presentation. For a paired comparison use the same cases under comparable conditions. Track independent runs separately from cached replies.
4. Exercise the authorized product path or inspect its recorded results. Note any substituted stages. Keep the first response, validation outcome, delivered result, latency and cost per attempt. Preserve refusals, missing replies and retries. Stop at an authorization, safety or budget limit.
5. Mask candidate identity, expected answers and other ratings. Give the reviewer the inputs as presented, outputs and rubric. Lock judgments before revealing references. Report who rated them and whether they were people or agents.
6. Reconcile every planned case. Show counts by category and each critical failure. Score repeats and reversals separately from primary cases. Compare quality, stability, latency and cost. Retire disclosed cases from future unseen tests. They can support regressions.

## Verdict

Apply the frozen criteria to the specified candidate. A demonstrated disqualifying error fails its requirement even if the average is high. Missing required coverage leaves acceptance open. If tuning used the holdout or raters saw the answer key, label affected evidence exploratory and require fresh independent evidence for that claim. State which capability to withhold and what remains usable. Limit conclusions to the tested population and path.

## Example

A tool compares two drafts. The rule requires at least nine correct decisions on ten originals and consistent direction on both reversals. Nine match, one is rejected, and a reversed pair still names the same position as newer. Record 9/10 and 1/2. The stability requirement fails. A successful retry cannot replace that reversal.
