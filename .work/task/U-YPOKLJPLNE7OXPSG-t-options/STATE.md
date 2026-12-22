---
phase: execute
parent: U-RZFZBSQMAH5J23SH
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A key bound in controls.json (Escape) opens and closes the options screen over a battle being played, and the controls card says so; the violence key is gone
  - A checkbox there turns all graphic violence off and on at once, by mouse and by keyboard (Tab or arrows, Space or Enter), and changes nothing in the battle
  - While the screen is open the cursor is free and no key, button or wheel reaches the avatar, the camera or the orders; the battle goes on
  - The choice is kept between runs of a played client in the player's own state folder; --violence overrides it for one run and keeps nothing; shots and benches never read it
  - Colours, sizes and words are content, loaded strictly; the widgets are reusable (client/ui/widgets.pmr); the warm-up frame draws the screen
  - The owner sees it in shots at 1920x1080 and 1280x720
---

# task/t-options

## Purpose
A game options screen in battle, built on the UI toolkit, whose first option is a checkbox that turns graphic violence off and on; it replaces the F5 key.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
