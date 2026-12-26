---
name: audit-acceptance-evidence
description: "Check whether existing results justify each acceptance claim for a specific build, including incomplete, duplicated and conflicting observations."
metadata:
  category: Application testing
---

# Audit acceptance evidence

## Inputs

Collect the decision being requested, agreed criteria, candidate identity, required conditions and available reports. Use existing evidence only. Preserve the distinction between a local build, published files, deployment and observed live behavior.

## Procedure

1. Make one row per independently testable requirement. Split conditions such as phone and desktop, first use and return, or offline and connected. Keep the original threshold, required sample size and severity rules. Flag criteria set after seeing results.
2. Bind each observation to its target, configuration, environment, operator, method, starting state and actual endpoint. Compare these with what the claim requires. Carry an older result forward only with evidence that the relevant behavior, inputs and conditions are equivalent. Keep superseded failures in the history.
3. Trace reports to the original run. Count a shared capture once. Separate direct use, relayed actions, simulations, code review and directed rechecks. A successful earlier stage gives no evidence for a later one. Retain failed attempts and the original denominator.
4. Compare disagreements under the same conditions. Identify the smallest discriminating replay. Preserve a demonstrated violation of a required invariant even if many other runs pass. If the conflict prevents deciding what actually happened, keep that claim open.
5. Apply the verdicts below. For each gap name the missing observation, next owner if known and smallest check needed. Keep optional improvements separate from mandatory requirements.

## Verdict

Decide each row in order. If a missing dependency blocks completion after some trials, record BLOCKED and keep the completed count. A demonstrated failure takes priority over a blocked recheck on the same target.

| State | Evidence |
| --- | --- |
| FAIL | Applicable evidence demonstrates a violation of the criterion. |
| PASS | Applicable evidence meets the criterion, including required coverage. |
| BLOCKED | A known unmet dependency prevents the check or a required replay. |
| UNTESTED | No qualifying attempt was made and no blocker is established. |
| PARTIAL | Some applicable evidence exists, but coverage or reconciliation is incomplete. |

Report the rows and their sources. Any required failure prevents acceptance. Otherwise keep the decision open until all mandatory rows pass. Preserve individual gaps even when a summary is requested. An audit grants no permission to publish.

## Example

Three reviewers cite one recording of a successful desktop restore. The requirement is two independent desktop restores and one phone restore. The phone is unavailable. Desktop is PARTIAL with one run. Phone is BLOCKED. An older build's successful phone test has no documented equivalence. Leave acceptance open.
