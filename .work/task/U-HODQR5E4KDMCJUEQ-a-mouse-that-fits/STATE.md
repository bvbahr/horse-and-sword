---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - The options screen sets the look speed, how far a flick is, whether the pitch is inverted and the HUD level, and they last between runs
  - A change holds at once, in the battle that goes on behind the screen
  - A player who has chosen nothing plays as today, and an options file kept before this loads
  - A choice changes its own value in the kept file and leaves the others as they stand there
---

# task/a-mouse-that-fits

## Purpose
The playtest on the LAN (step 7 of the milestone) judges reading and stopping blows, which are picked by a flick of the mouse. The flick and the look count the mouse's own steps, so what feels right with the owner's mouse may pick wrong ways, or none, with another player's.

## Scope
In: four options on the options screen, kept between runs: look speed, flick distance, inverted pitch, HUD level.

Out: rebinding keys (B-PD2DP6FKG42GWRO4), the flick's times, a gamepad, other options.

## Context & constraints
- How options are kept, and that a file that cannot be read stops the client: D-GRVDG3CFSUYPW372.
- The owner judged the flick with today's values as right (drive-calls/2026-12-23a-four-ways-playtest), so those stay the default. The content's values are the default and the bounds; the player's choice is a share of them, so a content change still reaches a player who has chosen.
- The branches spectate-gate-races and fluid-formations, which wait for the owner, change client/main.pmr and client/controls.pmr; keep the change small there.
- The screen's look is the owner's: they see a picture before the playtest.

### Origin
Promoted from backlog: B-PHPYYNJZK4O7DN4I Look speed, inverted pitch and the HUD level on the options screen, with B-55P6REEGCJ64CSZI Let a player fit the flick to their mouse

### Why
A player who wants a slower mouse or an inverted view has to edit content, and the battle HUD's level is forgotten between runs. `pick_px` counts raw steps of the mouse, so the same movement of the hand picks a way sooner on a finer mouse, and no option sets it.

### Notes
The screen, its widgets and the kept file are there (client/ui/options.pmr, client/choices.pmr); a slider is not.

## Next
An independent review of the branch mouse-options runs; then the fixes, the merge, and the picture of the screen for the owner.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, branch mouse-options at 2a56bdc: mise run check passed there; smoke, net:hash and save:resume passed at de6f10e, after which only the cursor's starting height changed. Tests cover old files, each option through the file and back, one client's choice beside another's, the shares at half and double the mouse's steps, the refused bounds and a missing HUD level; each failed with its part taken out. Fitted controls of a player who chose nothing equal the content's (0.15 degrees and 30 steps).
- 2026-12-24, 5da6441 (sliders of even ratios, 100 % in the middle, an eighth to eight times; the HUD key works while the screen is open): mise run check and smoke passed. An independent review of 2a56bdc found nothing at medium or above: kept files old, broken and out of bounds tried with the release client; one write of the file takes 0.08 ms on average. The lead read the last commit's diff and looked at the screen at 1920x1080 and 1280x720. Not tried: a real mouse on a real window.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
