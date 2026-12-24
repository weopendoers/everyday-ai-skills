---
name: choose-app-version
description: "Choose or review the next public app version from release history and compatibility impact, including a switch from numbered builds to user-facing versions."
metadata:
  category: Release engineering
---

# Choose an app version

## Inputs

Identify the release channel, latest published version, changes since that release and their effect on existing users. Check the project's version rules, supported upgrade paths and any required package or store format. For a new app, establish whether this is an early build or the first stable release.

## Procedure

1. Follow the project's established scheme and explicit owner decisions. Use the compact convention below when adopting it or when no scheme exists. Keep required machine formats such as `1.0.0` intact even when the app displays `1`.
2. For early development, start at `0.1` and advance through `0.2`, `0.3` and so on. Move to `1` at the declared stable milestone. A build count alone cannot establish stability.
3. After stabilization, use the highest impact across the whole release. Check supported workflows, data and integrations. A small edit can break compatibility.

| Impact | Change | Example |
| --- | --- | --- |
| Patch | Fix behavior, clarify wording or ship compatible internal maintenance | `1` → `1.0.1` |
| Minor | Add compatible functionality and reset the patch | `1.0.3` → `1.1` |
| Major | Break an existing compatibility promise and reset both lower components | `1.4.2` → `2` |

4. Store the public label as a string. Use up to three whole numbers without leading zeros. Omit trailing zero components and retain interior zeros. Compare components numerically with missing components treated as zero. Reject duplicate or decreasing versions on the same release line. Check that `1.10` follows `1.9` and that `1.0` equals `1`.
5. Track update order, exact build identity and data compatibility separately. Advance an existing integer release sequence according to its own rules. When renaming history, use an approved display mapping and check that the ordering survives. Preserve original identifiers, signed files and published records. Account for older clients that still show the original numbers.

## Verdict

Give the previous and proposed public labels, the deciding change and any separate machine values supported by evidence. Flag an invalid proposal and give the correction. If the baseline or compatibility impact is unknown, identify the missing evidence and give conditional choices. Stop at the recommendation unless implementation is requested.

## Example

A drawing app at `1.9.2` fixes a typo and adds an optional export format. Recommend `1.10`. If it also drops support for opening a previously supported format, recommend `2`. If the owner maps signed build 42 to the first stable version `1`, a fix in build 43 displays `1.0.1`. Both build identifiers stay intact.
