---
phase: finalize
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
Merged and harvested; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, the designer's own figures on the merged tree: mise run check, net:hash, save:resume and smoke pass; with nobody selected the picture is the same as main's in every pixel. The 2 % bound on the frame is not shown (1.001 of main, 95 % between 0.946 and 1.042): the gate on rob1.lan settles it.
- 2026-12-25, an independent review of 2a1e363: nothing at high, nothing that keeps it out of the game; the sign is never on the wrong standard nor left behind. Its three medium findings are what the player loses with the bars (no sign in first person inside the ranks, none on the men themselves) and the repeated jump of the larger cloth; the sheet says all three.
- The owner on drive-calls/2026-12-25a-standards (2026-12-26): the pale gold edge round the cloth, violet with a cross for a refused order, the gold kept. All three are as built, so the look is accepted.
- 2026-12-26, 73dc574 on selected-standard: main (9cc43cb) and far-standards merged in. mise run check and smoke pass; net:hash is main's (0x62f4b749f8746e51 at tick 3600, 1 and 4 threads alike); save:resume 300 of 300 ticks. Pictures of the joined build show the gold edge near and far and the violet cross on a refused order. The frame comparison with main on rob1.lan is under way.
- Frame comparison of 73dc574 with main f22e676 on rob1.lan (2026-12-26), in ms at p50 and p99. The processor: following 8.33 and 16.14 (main 8.38 and 16.80), crush 12.20 and 17.40 (12.15 and 17.32), under the limits of 16.67 and 33.3. The whole frame on that host's card: following +0.3 and +0.5 %, crush +0.7 and +0.7 %, within the agreed 2 %; the branch draws a few more blocks (46,062 for 46,031 in one frame of the following scene). Merged with the dropped-link change on main; all criteria hold.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the sign of the selected company is on its standard and nowhere else, and what stands in where no standard is up (D-LD2B5XNWBKVKG5DG)
- [x] learning: a script asks one thing a frame, so a run that saves pictures faster than it draws falls behind its script (L-PQYCQFSJKAEN6MVE)
- [x] backlog: the player's own mark can cover the standard of their company, which now carries the only sign (B-ZGOAWEEVVTHV2SYI)
- [x] backlog: nothing on the screen names the selected company when its standard is out of view (B-ZGOAWEEVVTHV2SYI)
- [x] backlog: a refused order is not tied to a company, so the next one selected within 0.6 s shows it too (B-ZGOAWEEVVTHV2SYI)
