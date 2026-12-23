---
name: identify-skill-candidates
description: "Find repeatable decisions in a completed task and recommend one narrow skill candidate per independent result."
metadata:
  category: Skill maintenance
---

# Identify skill candidates

## Inputs

Use the requested outcome, actual steps, observed mistakes, corrections and verification evidence. Use only material available for this task. Exclude raw conversations, identifiers and private inputs from candidate descriptions.

## Procedure

1. Identify where the operator had to choose between plausible actions. For each choice, write down what evidence changed the decision and how the result was checked.
2. Substitute a second fictional project. Keep the procedure if another operator could use it there with different inputs. A single incident can qualify when it exposes a transferable failure with an observable test.
3. Separate outputs that could be requested and verified independently. A fixed command belongs in tooling. A standing team policy belongs in a guide. Exclude routine steps the agent already handles without special guidance.
4. Check existing skill descriptions for each retained result. Return only candidates that would add a concrete check or capability.

## Verdict

For each candidate give a trigger request, input, one result, failure example and likely existing match. Return an empty list when nothing qualifies. Stop at recommendations and avoid generating candidates from this review itself.

## Example

A stale video plays after a new upload. Comparing media hashes with page query strings is reusable. Renaming a single local movie is incidental. Skip both if an existing check already covers the mismatch.
