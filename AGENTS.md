# Maintaining OpenDoers Skills

Start with the [catalog](CATALOG.md). Write all skill content, examples, code and documentation in English. Keep each skill independently useful and limit it to one observable result.

## Turn a completed task into a change

1. Use [candidate identification](skills/identify-skill-candidates/SKILL.md) only when real work revealed a transferable decision or failure. Skip ordinary commands and project policy. An empty result is normal.
2. [Check for overlap](skills/check-skill-overlap/SKILL.md) before adding a folder. Reuse maintained tooling where it already solves the problem. For a missed failure, [replay the regression](skills/review-skill-regression/SKILL.md) against the closest skill.
3. For a distinct outcome, [extract one procedure](skills/extract-skill-procedure/SKILL.md) into `skills/<name>/SKILL.md`. Use the [clean build skill](skills/verify-clean-build/SKILL.md) as a format example. Keep `name` identical to the directory, give `description` a specific trigger and reuse a suitable `metadata.category`. Include Inputs, Procedure, Verdict and Example sections.
4. Use synthetic examples. Remove private paths, account details, credentials, unpublished logs and product-specific assumptions. Keep helper dependencies inside the skill and add executable regression cases under `tests/` for changed helpers.
5. [Test behavior](skills/validate-skill-behavior/SKILL.md) with contrasting cases. Record the observed result and what remained unverified. For consequential changes, use an independent reviewer when available. Do not treat a passing format check as evidence of behavior.

## Verify a local change

Run these commands from the repository root. Regenerate the catalog after additions, removals or metadata changes. Review the resulting diff with the skill.

```sh
ruby scripts/catalog.rb --write
ruby scripts/catalog.rb
python3 -B -m unittest discover -s tests
```

Keep unrelated work separate. Preserve names, existing permissions and user choices. Deletion, consolidation, wider access and external publication require owner approval. Do not generate additional maintenance tasks from this review.
