---
created: 2026-12-20
---

# B-N5THL6FE6AJ4QXBA Bring the art-style-sketches branch into the game: distinct avatars, formation banners, drawn swings

## Why
The owner wants the art work in the game: avatars that look different, a banner per formation to tell formations apart and to aim attack orders at, and bodies that show a swing, a thrust or a raised shield. Synthetic markers are to be the fewest.

## Done-when
- The art-style-sketches branch's look is in main, with the art direction the owner picks from its styles
- Each formation carries its banner in battle, and avatars look different from soldiers and from each other
- The render gate still holds

## Notes
From the owner's answers on drive-calls/2026-12-20g-playtest (look, marks) and drive-calls/2026-12-20-melee-feel (telegraph-enough). The branch (origin/art-style-sketches, 13 commits, about 6,500 lines over an older main) is the owner's parallel work; heraldry-studies holds the banner studies. Check it against D-2LJ2I6WHLDORPTKO (blocky rigid-part art, the person in six blocks), since the branch adds materials, chainmail and face atlases.
- Checked against the branch: it has neither a banner per formation (banner_field is per side, carried by a bannerman body in art_showcase only) nor an avatar look (no avatar body; 18 face masks spread over all agents), so both are new work on top of the merge. A trial merge conflicts in client/main.pmr, served.pmr and stage.pmr; main's avatar mark, telegraph and card must be drawn in its renderer. Its hills are client-only while the battle sim is flat, so the merge starts with relief_scale 0 until the sim knows the ground. Its B-JUUCNX2F22CDBP53 (uplink ack overflow on slow frames) may apply to main as well.
- 2026-12-20: the owner merged the art (PR #2, face-variety over art-style-sketches) into main; s-art-merge checks it; banners and avatar looks stay for s-banners-avatars.
