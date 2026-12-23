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

## Verdict

Return one row per destination and data category with its observed field path, permitted use and outcome. Flag unapproved recipients or fields. Mark opaque or unobserved hops unverified. A relay receipt alone cannot establish what reached the provider.

## Example

A photo description tool promises to send a cropped image and a question. A mock upload receives exactly those items. It fails if the adapter also forwards the original image in a fallback field or includes its location metadata.
