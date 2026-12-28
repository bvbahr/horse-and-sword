---
status: accepted
date: 2026-12-27
read_if:
  - you change how a selected company or a refused order is shown
  - you change screen markers or standard visibility
refs:
  - client/marks.pmr#on_screen
  - client/standard.pmr#is_out
  - content/render/marks.json
supersedes:
  - D-LD2B5XNWBKVKG5DG
---

# D-JQYPUPWI4ZF6YR6Q The selected company sign stands in the corner while its standard is out of view

## Context
D-LD2B5XNWBKVKG5DG placed the selected company sign only on the standard. In first person inside the ranks or when looking away, the standard leaves the camera frustum, leaving the player unable to see which company is selected or whether an order was refused.

## Decision
While the selected company's standard is outside the camera picture, a small copy of its cloth with the same selection edge and refusal cross stands in the lower right corner of the screen. While the standard is inside the picture, nothing stands in the corner.

## Why
A fixed corner is always in the same place for a single glance, stays clear of the battle HUD and top bar, and does not move across the screen as the player turns. A standard inside the picture but occluded by men does not trigger the corner sign, avoiding flicker as fighters pass. Chosen by the owner on drive-calls/2026-12-26f-on-the-screen (company-sign: corner, own-mark: good).

## Consequences
Adds one conditional screen marker while the standard is out of view, superseding the nowhere-else clause of D-LD2B5XNWBKVKG5DG.
