---
phase: finalize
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

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- bb6bad5, c83935b: `mise run check` passes on each (pre-commit hook); at c83935b `mise run smoke`, `mise run net:hash`, `mise run save:resume` and `dp check` exit 0.
- Shots (gpc21, SDL offscreen, client-release; a coop host with four joined seats) in /scratch/agent2/horse-and-sword/U-CRQIJIOCENWV4TLN/shots/: 01-04 the follow camera on a standard and along the line (each formation's banner reads at 30-70 m: field, division, both devices); 05-06 four seats' captains side by side (cloak and crest in the seat colour, a trim of their own); 07-09 the far camera (seat marks read; the standards are specks of 10-25 px there, enough for colour, not devices); 10 the marker colours before and after.
- Render gate on gpc21, `mise run bench:gate -- render` at c83935b, second run (18:16, load1 1.0 to 2.0, GPU idle before each config): render-gate p50 0.81 / p99 2.14 ms, follow 1.86 / 4.23, full 2.36 / 3.77, crush 1.45 / 2.88, all within; render-tiered voided as noisy (p50 0.66 ms, variation 0.19). The first run (17:50) had another job on the GPU (79 %, 1.7 GiB at start) and voided render-tiered and render-gate as noisy, the rest within.

- After the review fixes and the merge of main (95f620e, aad7011): `mise run check` passes on each (pre-commit hook); at aad7011 `mise run smoke`, `mise run net:hash` (4 threads agree), `mise run save:resume` (300 of 300 ticks agree) and `dp check` exit 0.
- Shots retaken at aad7011 (same set, same names; the first set kept in shots/v1/): 01-04 and 08 from run n1, 05-07 and 09 from run n2; 11 and 11b from run n3, where three seats strike or hold guards: the captains raise and swing their weapons and turn their shields. The standard bearers have no fight rig, so they do not pose. The large pink shape at 31-39 s of the line runs is seat 1's mark right beside the camera, as in the first set.
- Render gate on gpc21, `mise run bench:gate -- render` at aad7011 (19:54-20:16; load1 1.07 before, 1.14 after; GPU 0 %, 219 MiB, no compute apps before): render-gate p50 0.85 / p99 1.89 ms, follow 1.76 / 4.17, full 2.04 / 3.78, crush 1.47 / 2.74, all within; render-tiered voided as noisy (p50 0.59 ms, variation 0.23), as in the first set. nvidia-smi after showed 94 % GPU from a job that began after the gate's last config.
- Merged as 046432d after an Opus review (two medium: banner name under the content digest, no refusal tests), one fix round (95f620e), a merge of main with the blow poses (aad7011; captains rigged, bearers not) and a verification that found all fixed (lows to B-OKSMV5JMB4P7FWLO). check, smoke, net:hash and save:resume pass on the merged main (300 of 300 resume ticks, 1 and 4 threads). Render gate on the branch at aad7011, load 1.07, GPU idle: render-gate 0.85/1.89, follow 1.76/4.17, full 2.04/3.78, crush 1.47/2.74 ms p50/p99, all within; render-tiered voided as noisy as in every run (B-2LJRAY4TEP5LX45A). The far camera does not tell formations apart by device (standards are 10-25 px specks): the owner's call on the banners sheet.
- The owner's look calls, drive-calls/2026-12-20o-banners: design keep-diagonal ("the Tusk actually reads 50/50 boar and wolf. But good enough"); colours keep, and replace the selection plates over soldiers with a highlighted standard (B-OIBTWXRDZQXGHB4R); far tier-cloth (B-YGALW57P4MCRZEBE); captains good, the crest and cloak are enough until troop tiers (B-X5O6PS65XOFBZIEX). Every criterion holds.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a formation's standard hangs from a crossbar, facing the way the formation faces, so the follow and far cameras behind a line see it whole; seen from behind it shows the arms mirrored
- [x] decision: the standard bearer is picked on each client (the standing, unheld member nearest the formation's middle), so it is cosmetic and clients may differ for a moment after a fall
- [x] learning: a joined client without --bench or --shots plays from the keyboard and ignores its scenario's script, so a scripted multi-seat shot needs --bench on the walkers
- [x] backlog (B-YGALW57P4MCRZEBE, owner picked tier-cloth): standards are too small to tell devices apart at the far camera; a larger far-tier cloth or a far-camera banner mark, once the owner judges the look
- [x] backlog: a standard right in front of the follow camera can hide the view (at a battle's start the avatar stands near its bearer)
- [x] backlog: served.pmr's raise_standards scans every formation each frame, the dead and the player-held ones too; it could rescan a formation only when its bearer falls or is taken
- [x] backlog: standard_stir is pasted into both SHADOW_VERT and BLOCK_VERT in client/shaders.pmr; a shared GLSL chunk would keep the shadow and the cloth moving alike
- [x] backlog (B-NX6T3CDVX47DO4ZX): the standard bearers have no fight rig in poses.json, so a bearer's blows and guards are not drawn; a rig that holds the standard still and moves only the shield arm would need its own guard poses
- [x] backlog (B-X5O6PS65XOFBZIEX, owner: good for now, revisit with troop tiers): in avatars.json seats share trim colours (ivory, black, gold twice each), and seat 4's marks.json colour is near black, so its captain's cloak reads as black

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 banners: content/render/banners.json (12 devices, 20 banners, the diagonal layout) and a banner per battle group; one standard bearer per formation, picked on the client, carries it on a crossbar, painted in the shader from the banner table. Avatars: a captain kind per unit and a palette per seat and side from content/render/avatars.json, the seat colour on cloak and crest
- 2026-12-20 the owner's look answer (softer marker colours): selection, march and hold target colours and the eight seat colours in content/render/marks.json taken to about 0.62 of their saturation and 0.78 of their value; heights unchanged
- 2026-12-20 review fixes: a formation's banner is render content (banners.json's battles, by battle scenario and formation), no longer a key of the battle's content under the digest; client tests of banners.json, units.json and avatars.json and of what their loaders refuse; the shader reads the device size and the banner table's texels from banners.pmr's values
- 2026-12-20 merged main (the blow poses): the agent view carries paint, banner and fight; the captains' bodies take the soldiers' limb tags and join their rigs in poses.json, so an avatar poses its blows
- 2026-12-20 phase execute → finalize
- 2026-12-20 owner's look calls applied; follow-ups to the backlog
