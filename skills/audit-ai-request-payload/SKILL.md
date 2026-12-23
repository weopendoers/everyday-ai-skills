---
name: audit-ai-request-payload
description: Compare the outbound fields and recipients of one AI operation against the user’s disclosure and sharing choices.
metadata:
  category: AI reliability
---

# Audit an AI request payload

## Inputs

Identify the action, selected provider, sharing settings and preflight notice. Use synthetic records, inert credentials and a local transport stub that blocks external requests.

## Procedure

1. List permitted data categories and recipients before inspecting the implementation. Distinguish a relay from the final provider.
2. Give the input, attachment, filename, metadata and optional profile distinct markers. Replace the network transport after serialization so the test covers adapter defaults.
3. Trigger the operation once. Inspect the destination, query, header names, body, multipart fields and auxiliary uploads in memory. Decode structured fields where supported. Record categories and field paths only.
4. If a relay exists, inspect its outbound request separately. Repeat with optional sharing disabled and check that the corresponding fields disappear from every hop.

For JSON, run the [marker checker](scripts/check_payload.py) from this skill folder with Python 3.9 or later. Pair each planned check with one captured request in the same order. Use nonempty JSON objects or arrays and distinct text markers that do not contain each other.

```sh
python3 scripts/check_payload.py < fixture.json
```

The checker searches decoded keys and string values for case-sensitive substrings. It prints only counts or one-based hop and marker positions. Exit codes are 0 for a match, 1 for a violation and 2 for an invalid fixture. Check recipients, exact field placement and encoded or transformed data separately.

## Verdict

Return one row per destination and data category with its observed field path, permitted use and outcome. Flag unapproved recipients or fields. Mark opaque or unobserved hops unverified. A relay receipt alone cannot establish what reached the provider.

## Example

Save this synthetic fixture as `fixture.json`. The relay receives a routing tag that the provider must never see.

```json
{
  "checks": [
    {"include": ["QUESTION_A", "ROUTE_B"], "exclude": ["LOCATION_C"]},
    {"include": ["QUESTION_A"], "exclude": ["ROUTE_B", "LOCATION_C"]}
  ],
  "requests": [
    {"tag": "ROUTE_B", "body": {"text": "QUESTION_A"}},
    {"messages": [{"content": "Describe QUESTION_A"}]}
  ]
}
```

Both hops pass. Adding `ROUTE_B` to the second message fails the first exclusion at hop 2.
