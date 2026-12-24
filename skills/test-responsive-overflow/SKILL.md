---
name: test-responsive-overflow
description: Reproduce clipped controls, accidental horizontal scrolling or overlapping content at specific viewport widths.
metadata:
  category: Application testing
---

# Locate responsive overflow

## Inputs

Identify the route, component, failing state and viewport dimensions in CSS pixels. Obtain a local build and synthetic content that reproduces the longest supported labels or values. Identify regions intended to scroll horizontally.

## Procedure

1. In the permitted browser, reproduce the reported width and one wide control case. Check the actual viewport size. If a layout rule changes nearby, test one pixel on each side of its breakpoint.
2. Wait for fonts and data to settle. Open the affected panel and trigger the longest status or error. Repeat with ordinary text to isolate content pressure.
3. Compare the page's scrollable width with its visible width where measurable. Check the left and right edges visually even when widths match. Hidden overflow can conceal a clipped button. Check the displayed value inside a closed select or unfocused input against the full selection. A native arrow or picker can obscure text even when the page and control widths match.
4. Tab through the affected controls. Check that their labels, focus rings and activation areas remain reachable between sticky headers and footers. In a disposable form, check where success and error messages appear after activating the lowest action. Scroll a wide table independently to distinguish local scrolling from page movement.

## Verdict

Report each tested size, state, affected element and observed obstruction. Pass when required content stays reachable without unintended sideways page movement. Mark unavailable dimensions untested. Include a cropped synthetic screenshot for each distinct failure when possible.

## Example

At 390 pixels, replace “Saved” with “Waiting for connection” beside Save. Wrapping onto a second line is acceptable. A button hidden beneath the adjacent panel fails even if the page cannot scroll sideways. A closed selector that cuts off the distinguishing suffix of “Central Station East” also fails. The same name wrapping onto a readable second line passes.
