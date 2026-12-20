---
created: 2026-12-20
---

# B-OIBTWXRDZQXGHB4R Show the selected formation by highlighting its standard, not plates over its soldiers

## Why
TODO: the need or problem, and who has it.

## Done-when
- No plates are drawn over selected soldiers
- The selected formations' standards are highlighted, and a refused order shows on them
- A selected formation with no standard up still shows that it is selected
- The owner judges the look on a sheet with shots from the follow and far cameras

## Notes
The owner, on drive-calls/2026-12-20o-banners (colours): "remove the selection indicator bars at the top of the soldiers and instead we'd highlight the banner for showing which company (unit) is selected". Today client/marks.pmr draws a plate over every selected soldier (marks.json `selection`), which also flashes the `refused` colour when an order is refused; the highlight on the standard has to carry both. The standard is render-only and its bearer is picked per client (D-S472IJSU3DWRUARW), so a formation whose bearer is down or held has no standard to light; what shows the selection then is part of the work. How the highlight looks is the owner's call, on shots.
