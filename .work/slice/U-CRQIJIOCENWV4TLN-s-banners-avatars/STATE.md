---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - The art-style-sketches branch's look is in main, with the art direction the owner picks from its styles
  - Each formation carries its banner in battle, and avatars look different from soldiers and from each other
  - The render gate still holds
  - Each formation carries a banner of its own in battle, drawn from content (field, colours, device), and the banners of a side tell its formations apart in shots from the follow and far cameras
  - Each avatar looks different from the soldiers and from the other avatars (dress, colours or gear from content per seat), shown in shots of a co-op battle with several seats
  - The render gate holds on gpc21 with the banners and avatars (p50 within 16.7 ms, p99 within 33.3 ms)
  - The owner judges the look on a sheet with the shots
---

# slice/s-banners-avatars

## Purpose
Players tell formations apart and find avatars by how they look in the battle, not by synthetic marks: a banner per formation, and avatars that look different from soldiers and from each other

## Scope
In: a banner per formation (carried by a bannerman body or on a pole in the formation) from content; an avatar look per seat from content; shots; the render gate
Out: removing the selection plates or the avatar mark (later, once the owner judges this); heraldry generation; campaign factions

## Context & constraints
Main draws in gritty_lowfi (D-ZH3RZGOSY5JDPI3L). The art branch's banner_field is per side, carried by a bannerman body in art_showcase only; faces come from a 70-tile atlas with face_groups. The owner's heraldry studies are on branch heraldry-studies (D-WEEU6VURMJRNN3FC there: repeats may vary with the object; one device per half of a diagonal for company shields; the owner preferred a plain field aesthetically). Markers are kept to the fewest (D-L4D3JETRYKL32WPX); the plates stay only until a selection has a mark in the world. Owner look calls pending on drive-calls/2026-12-20m-art-markers.

### Origin
Promoted from backlog: B-N5THL6FE6AJ4QXBA Bring the art-style-sketches branch into the game: distinct avatars, formation banners, drawn swings

### Why
The owner wants the art work in the game: avatars that look different, a banner per formation to tell formations apart and to aim attack orders at, and bodies that show a swing, a thrust or a raised shield. Synthetic markers are to be the fewest.

### Done-when
- The art-style-sketches branch's look is in main, with the art direction the owner picks from its styles
- Each formation carries its banner in battle, and avatars look different from soldiers and from each other
- The render gate still holds

### Notes
From the owner's answers on drive-calls/2026-12-20g-playtest (look, marks) and drive-calls/2026-12-20-melee-feel (telegraph-enough). The branch (origin/art-style-sketches, 13 commits, about 6,500 lines over an older main) is the owner's parallel work; heraldry-studies holds the banner studies. Check it against D-2LJ2I6WHLDORPTKO (blocky rigid-part art, the person in six blocks), since the branch adds materials, chainmail and face atlases.
- Checked against the branch: it has neither a banner per formation (banner_field is per side, carried by a bannerman body in art_showcase only) nor an avatar look (no avatar body; 18 face masks spread over all agents), so both are new work on top of the merge. A trial merge conflicts in client/main.pmr, served.pmr and stage.pmr; main's avatar mark, telegraph and card must be drawn in its renderer. Its hills are client-only while the battle sim is flat, so the merge starts with relief_scale 0 until the sim knows the ground. Its B-JUUCNX2F22CDBP53 (uplink ack overflow on slow frames) may apply to main as well.
- 2026-12-20: the owner merged the art (PR #2, face-variety over art-style-sketches) into main; s-art-merge checks it; banners and avatar looks stay for s-banners-avatars.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Banners and avatar looks are in: run the render gate on gpc21 and the closing checks, then put the shots on a dert sheet for the owner's look calls.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 banners: content/render/banners.json (12 devices, 20 banners, the diagonal layout) and a banner per battle group; one standard bearer per formation, picked on the client, carries it on a crossbar, painted in the shader from the banner table. Avatars: a captain kind per unit and a palette per seat and side from content/render/avatars.json, the seat colour on cloak and crest
- 2026-12-20 the owner's look answer (softer marker colours): selection, march and hold target colours and the eight seat colours in content/render/marks.json taken to about 0.62 of their saturation and 0.78 of their value; heights unchanged
