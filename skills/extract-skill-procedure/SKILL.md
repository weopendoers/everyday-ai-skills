---
name: extract-skill-procedure
description: "Turn a demonstrated workflow with one verifiable outcome into a portable English SKILL.md draft."
metadata:
  category: Skill maintenance
---

# Extract a skill procedure

## Inputs

Use a completed example, the evidence that established success, a realistic failure and the agreed scope. Identify the destination conventions and whether a new local draft was requested.

## Procedure

1. Write one natural request that should select the skill and a close request that should select something else. Name the folder after the primary action and object using lowercase words separated by hyphens.
2. Replace machine paths, account names, credentials and product defaults with input roles. Preserve any condition that changes a decision. Keep environment-specific policies in the original guide.
3. Draft YAML frontmatter with matching name and a concise trigger description. Include local catalog metadata if required. In the body describe the inputs, ordered decisions, stopping condition, verdict evidence and a synthetic example. Distinguish failed checks from missing evidence.
4. Rehearse the example using only the draft. If it requires another independent deliverable, narrow the result. Save only to the approved draft location or return the draft inline.

## Verdict

Deliver one standalone draft that a different operator can follow without the original task history. Leave installation, remote publication and changes to other skills outside this step.

## Example

A deployment record contains private hostnames. Replace them with the expected origin and route list. Keep the requirement to compare each entry route. Remove the unrelated step that approves the deployment.
