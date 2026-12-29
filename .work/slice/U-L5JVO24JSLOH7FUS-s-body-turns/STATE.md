---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - The chest turns fully with every blow, and a little in a guard with a shield, for sword with shield, spear, lone sword and riders (the owner, drive-calls/2026-12-25m-turning-body, 2026-12-25); no guard needs the turn to stop a blow, and a shaft's parry has none
  - A blow lands where it does without the turn, at the same height and with the blade the same way, measured, and is drawn the same whoever strikes and whoever is struck
  - A man killed in the middle of a blow falls from the pose he died in
  - Nothing the rules decide changes with it, and the frame limits hold
  - The owner has seen the finished blows and guards as clips and accepted them
---

# slice/s-body-turns

## Purpose
Blows and guards are drawn with the arm that wields and, since the racket stroke, the shield's arm. The owner misses the rest of the man (drive-calls/2026-12-25h-racket-stroke, 2026-12-25): "Really, both blocks and attacks aren't made only with the wielding hand/arm - it's a full body - and two hand/arm - manoeuvre".

## Scope
In: the steps of DESIGN.md. M2's playtest waits for them (the owner, 2026-12-25).
Out: standard bearers, whose pole would tear from the shoulder; what the rules decide; reach, timing and which guard stops which blow. The racket stroke's path, which the owner has accepted.

## Context & constraints
- Only the rig of a shaft in both hands has a trunk today, and both arms on one trunk count as one arm (B-4IFO4I2FYWNAX6N3).
- What a comrade beside, a shield and the own body cut into is measured anew on the slashes' final guards.
- Step 3 (the fallen) merged to main at `2f35683`; `task/sideways-slashes` (`slice/s-four-aims`) landed at `7faed0e2`; Step 1 (`task/body-turns-groundwork`, `U-ALUGUWA5N4BRB3M4`) merged to main at `a82c3bf8` (`LIMBS_MOST = 10`, independent shared-trunk arms, explicit `parry.limb` + parent-frame upright-preserving parry math, zero change of look). Prototype sketch, tools, and clips: `gpc21:/scratch/agent1/horse-and-sword/scratch/body-turns/`.

## Next


## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The owner, on the shaft's parry in drive-calls/2026-12-25l-riders-slash (2026-12-25): "no, don't turn, instead orient the guard such that the shaft is properly blocking the incoming attack without the turn", and "attacks should not differ depending on who is attacking who". So a guard covers the blow by how it is held; a turn of the body may only come on top, and none for a shaft's parry.
- Design and sketch (2026-12-25), sword with shield on c0cc835, not reviewed: gpc21:/scratch/agent1/horse-and-sword/scratch/body-turns/DESIGN.md, clips beside it. The chest turns 34 to 45 degrees wound up and 26 to 30 the other way at the landing, the hips 17 at most, the feet stay; the arms are fitted to it, so fist and tip stay within 2.2 cm of the accepted path in the strike. Half raised, the two blows most alike differ in 21 % of the man's pixels from the foe's camera (today 13). A frame with 2,000 men striking near the eye took 1.17 times as long, at load 49. Riders, spear, bare sword and bearers are designed, not sketched.
- Independent review of the design (2026-12-25): sound, all three recommendations agreed. High, mended in design and sheet: the stroke does not stay within 2 cm from release; fist and tip start up to 15 cm away at full (7.6 light), are on the path again half way through the slashes, and land within 1.1 cm. Medium, mended: with all kinds of comrade beside him the shield goes 8.2 cm into the man on the left today and at full, its arm 7.8 at full (today 1.1); the thrust and the chop go from 2.2 to 5.7 and 4.4. A frame of the fallen's step comes before the first poses. The two contact figures are to be taken again on the slashes' final guards. Files: gpc21:/scratch/agent1/horse-and-sword/scratch/swords-review/body-turns.md.
- The owner on drive-calls/2026-12-25m-turning-body (2026-12-25): full with the blow; a little in a guard with a shield; before the playtest, which waits for it. With it: "another issue: the shield shouldn't be held so high when blocking sideways (I mentioned this on the rider's block too)", which goes to U-P7F76QUE26HVGLCS, so the turned guards are fitted to those lower shields.
- Step 3, the fallen (2026-12-26): a man killed in a blow or behind a raised shield is posed again from his track as it stood when he died, and that pose is faded out over the first 350 ms of the fall; nothing is kept per corpse. Tests on level ground, on a slope and for a stopped blow; how he lies in the end is block for block as before. cfc6329: 272+196+3+2+3 tests pass; net:hash as main's, save:resume and smoke pass on 7ec3cff.
- Independent review of step 3 (2026-12-26, Claude Fable): may be merged once the owner is content with the look. Medium, for the merge with the slashes only: three test calls, see Next. Low: an arm cut off while raised swings to the hip in about 130 ms before it flies (on main it snaps there in one frame; asked on the sheet). At most 29 men fall and 20 fade at once in the densest render scene; placing them takes 0.17 ms in the middle and 0.42 ms at p99, main's share included, at load 17 to 19.
- Frame times of step 3 on rob1, 5,000 soldiers at 1920x1080, cfc6329 against main c09cc4f, limits 16.67 and 33.3 ms (2026-12-26), p50 / p99: render-tiered 2.96 / 4.51 against 3.02 / 4.62, render-gate-follow 5.80 / 14.91 against 5.83 / 14.69, render-gate-crush 12.63 / 17.90 against 12.35 / 18.33, all far inside. Posing in the crush takes 8.84 ms in the middle against 8.52, a little more than runs of one build differ (0.23); the frame as a whole stays within what they differ. Log: gpc21:/scratch/agent1/horse-and-sword/scratch/fallen/gate/compare-cfc6329.log.
- The owner on drive-calls/2026-12-26d-fallen (2026-12-27): fall good (noted the fixture's killing blow does not touch the dying soldier, which contact hits / weapon lengths address), cut-arm leave. Merged to main at 2f35683 (resolved client/pose.pmr with a-form-holds-at-its-edge; mise run check passed, 205 client tests).
- Steps 1, 2, 4–7 landed on `main` across `U-ALUGUWA5N4BRB3M4` (`a82c3bf8`), `U-P4MSIZDI7FMGO55K`/`U-WS2XRFHPKQ5AKWWZ`/`U-4BYBVNHTV26K64QS`/`U-6PNXODFDCMQSQFLQ`/`U-C3BQ5M7AICXEEFR6` (`fit-arms` suite & CLI), and `U-GL5RPCITHOR4G5A6` (`3af82f3d`, owner approved `merge` on `drive-calls/2026-12-29-body-turns/body-turns.ask.json` at `2026-12-29T16:46:44Z`): all 4 combat rigs (12 turned bodies, 11 caped with `lies_as: "cape"`) turned with full blows and half-turn guards, `both_hands`/`bearer_sword`/`bearer_lance` unturned (`0.00 mm / 0.00 deg`), `fit-arms check --spec-dir` `101/101 PASS`, `rob1` frame gate inside `16.67 / 33.3 ms` limits (`render-gate-crush` `13.70 / 18.97 ms`), `net:hash` bit-identical (`0x556aa9448a79741c`), and all post-merge gates (`mise run check`, `save:resume`, `smoke`, cross-OS, `dp check`, `reuse lint`) green (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/post-merge-body-turns.log`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the fallen are posed again from their frozen track rather than keeping a pose per corpse (client/pose.pmr#stand_again) — D-Q5PD33QU5E6QN6YP
