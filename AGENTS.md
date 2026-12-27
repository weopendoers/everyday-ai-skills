# Maintaining Everyday AI Skills

Start with the [catalog](CATALOG.md). Use English for skills, examples, code and documentation. Each skill must work independently and deliver one observable result.

## Turn a completed task into a change

1. Use [candidate identification](skills/identify-skill-candidates/SKILL.md) only for transferable decisions or failures from real work. Skip ordinary commands and project policy. An empty result is normal.
2. [Check for overlap](skills/check-skill-overlap/SKILL.md) before adding a folder. Reuse maintained tools that solve the problem. For missed failures, [replay the regression](skills/review-skill-regression/SKILL.md) against the closest skill.
3. For distinct outcomes, [extract one procedure](skills/extract-skill-procedure/SKILL.md) per `skills/<name>/SKILL.md`. See the [clean build skill](skills/verify-clean-build/SKILL.md) for a format example. Match `name` to the directory, specify a trigger in `description` and reuse a suitable `metadata.category`. Include Inputs, Procedure, Verdict and Example sections.
4. Keep private inputs and personal information out of this checkout, even in local drafts, logs, fixtures and Git metadata. Use synthetic examples. Never put real identifiers in redaction tests or denylists. Before committing, verify repository identity and use approved organization attribution for maintainer work.
5. Keep reusable code in the owning skill’s `scripts/` and dependencies inside the skill. Link helpers from `SKILL.md` with inputs, limits and exit codes. Add executable regressions under `tests/`. Reserve top-level scripts for repository maintenance.
6. [Test behavior](skills/validate-skill-behavior/SKILL.md) with contrasting cases. Record observations and unverified results. For consequential changes, use an independent reviewer when available. Format checks cannot establish behavior.

## Verify a local change

Run from the repository root. Regenerate the catalog after additions, removals or metadata changes. Review its diff with the skill.

```sh
ruby scripts/catalog.rb --write
ruby scripts/catalog.rb
python3 -B -m unittest discover -s tests
```

Separate unrelated work. Preserve names, permissions and user choices. Deletion, consolidation, wider access and external publication require owner approval. Do not generate further maintenance tasks from this review.
