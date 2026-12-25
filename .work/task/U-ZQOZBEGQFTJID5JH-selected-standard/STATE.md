---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-25
success_criteria:
  - No plates are drawn over selected soldiers
  - The selected formations' standards are highlighted, and a refused order shows on them
  - A selected formation with no standard up still shows that it is selected
  - The owner judges the look on a sheet with shots from the follow and far cameras
---

# task/selected-standard

## Purpose
The owner asked for the bars over the soldiers of the selected company to go, and for its standard to show which company is selected.

## Scope
In: how the selected company and a refused order are shown, for a company with a standard and for one without.
Out: the flag where a company was ordered to, the marks over players, what orders do, the size of a standard's cloth (B-YGALW57P4MCRZEBE).

## Context & constraints
- Markers break the feel of the world and are kept to the fewest (D-L4D3JETRYKL32WPX), so a sign the world itself could show comes first.
- A standard is drawn by the client alone and changes nothing in the battle, its hash or its saves (D-S472IJSU3DWRUARW).
- The pull request fluid-formations changes client/marks.pmr, client/served.pmr and client/command.pmr too, so the change there stays small.

### Origin
Promoted from backlog: B-OIBTWXRDZQXGHB4R Show the selected formation by highlighting its standard, not plates over its soldiers

### Why
A bar over every soldier of the selected company hides the men and tells the player nothing their standard could not.

### Done-when
- No plates are drawn over selected soldiers
- The selected formations' standards are highlighted, and a refused order shows on them
- A selected formation with no standard up still shows that it is selected
- The owner judges the look on a sheet with shots from the follow and far cameras

### Notes
The owner, on drive-calls/2026-12-20o-banners (colours): "remove the selection indicator bars at the top of the soldiers and instead we'd highlight the banner for showing which company (unit) is selected". Today client/marks.pmr draws a plate over every selected soldier (marks.json `selection`), which also flashes the `refused` colour when an order is refused; the highlight on the standard has to carry both. The standard is render-only and its bearer is picked per client (D-S472IJSU3DWRUARW), so a formation whose bearer is down or held has no standard to light; what shows the selection then is part of the work. How the highlight looks is the owner's call, on shots.


## Next
A designer tries ways to show it on the branch selected-standard, with pictures; the owner picks one on a sheet, then it is finished and reviewed.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
