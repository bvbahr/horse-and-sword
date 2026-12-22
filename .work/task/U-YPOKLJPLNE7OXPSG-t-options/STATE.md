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
In: the screen (`client/ui/options.pmr`, `content/render/options.json`), the widgets and the input it is made of (`client/ui/widgets.pmr`, `client/ui/input.pmr`), the `options` key in place of `violence`, holding the player's input back while it is open, and the kept choice (`client/choices.pmr`).
Out: any other option; the battle, core/ and server/; how the gore looks (t-corpses, t-blood).

## Context & constraints
- The battle must not change: the host never hears of the choice, and the client sends it nothing but a guard and a stillness any player could.
- The battle does not pause: a co-op host waits for no one.
- A run for shots or a bench reads nothing of the player's, so it is the same for everyone.
- A client that cannot read the kept choice does not start: going on would show violence to one who had turned it off.
- The window's input is per frame: an edge is seen by whoever reads it in that frame, so what is held as the screen closes counts for the battle only once it has been let go.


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
