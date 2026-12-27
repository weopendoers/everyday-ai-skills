---
name: test-responsive-overflow
description: Reproduce clipped controls, accidental horizontal scrolling or overlapping content at specific viewport widths.
metadata:
  category: Application testing
---

# Locate responsive overflow

## Inputs

Identify the route, component, failing state, viewport size in CSS pixels and intentional horizontal scrolling regions. Use a local build with synthetic versions of the longest supported labels or values.

## Procedure

1. **Widths.** In the permitted browser, reproduce the reported width and one wide control case. Verify actual viewport dimensions. Test one pixel on each side of nearby layout breakpoints.
2. **Upgrades.** If a reported layout differs from a fresh build after an upgrade, compare identical content and width in a disposable upgrade fixture. Identify the active stylesheet. If available, replay the old stylesheet with new markup locally. Compare text separation, control positions and visible marks against actual selections. Report simulations separately from observed client upgrades. Preserve existing browser data.
3. **Content.** Wait for fonts and data to settle. Open the panel and trigger the longest status or error. Repeat with ordinary text.
4. **Clipping.** Compare scrollable and visible page widths where measurable. Inspect both edges visually even when widths match. Hidden overflow can clip buttons. Compare a closed select or unfocused input’s displayed value with the full selection. Native arrows or pickers can obscure text despite matching page and control widths.
5. **Reachability.** Tab through affected controls. Check labels, focus rings and activation areas remain reachable between sticky headers and footers. In a disposable form, activate the lowest action and locate success and error messages. Scroll a wide table independently to distinguish local scrolling from page movement.

## Verdict

Report each tested size, state, affected element and obstruction. Pass when required content stays reachable without unintended sideways page movement. Mark unavailable dimensions and unreproduced upgrades untested. When possible include a cropped synthetic screenshot per distinct failure.

## Example

At 390 pixels, replace “Saved” with “Waiting for connection” beside Save. Wrapping onto a second line is acceptable. A button hidden beneath the adjacent panel fails even if the page cannot scroll sideways. A closed selector that cuts off the distinguishing suffix of “Central Station East” also fails. The same name wrapping onto a readable second line passes.

A ticket picker at 390 pixels has zero selections. Five visible checkmarks and dates joined to ticket names fail even if the dialog fits. Separate dates and five empty boxes pass that check.
