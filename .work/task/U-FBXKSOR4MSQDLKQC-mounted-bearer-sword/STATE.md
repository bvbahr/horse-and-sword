---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - content/battle/units.json equips horseman.bearer with arming_sword; content/render/bodies.json updates rider_standard LOD0/LOD1/LOD2 from lance to arming_sword (including a simplified sword at LOD2) with trunk, off_arm, and off_forearm limb tags, lies_as head/cape/off_arm/off_forearm/standard tags, outward-nudged saddle pole fixed in horse space with <= 65.5 cm off-arm stretch, and preserved 5.15 m / 2.9 x 1.9 LOD1/LOD2 banner dimensions; content/render/poses.json replaces bearer_lance with bearer_horse_sword declaring leans [25, 50] deg and pin (off_arm, off_forearm, hand_m); content/render/corpses.json and content/render/idle.json match the sword rig
  - 'Closing (the owner, 2026-12-30: a mounted sword wielder needs to get closer to the target in order to hit the target): in a fight of one horse_standard against one swordsman the median distance of a hit is at most 1.32 m, the steady distance in melee at most 1.28 m, and the horse stands with the target at least 40 degrees to the side'
  - 'Blows: all 4 mounted sword blows are drawn reaching [1.42, 1.595] m and meet the trunk of a standing swordsman at 1.20 m and at 1.35 m, and a rider at 1.40 m; no blow, guard, idle or rearing pose at any yaw from -60 to +60 degrees passes through horse, pole or body'
  - 'Blocks (the owner, 2026-12-30: also, the blocks look wonky): skirt, shoulder pieces, left elbow, right elbow and wrist join without splits or overhangs, and in all four guards the sword goes out to the side the blow comes from, where the man on foot strikes, without passing through horse, pole or body at any moment of meeting a blow'
  - client/pose_test.pmr passes horse_standard weapon parry >= 70/75 on both slashes, client-vs-forms <= 5.0 mm same-origin agreement, <= 2.5% swept contact disagreement, <= 5.0 cm weapon-in-motion gap, LOD1 and LOD2 weapon-presence assertions, all-8-fall/sprawl corpse outward/ground-height/clearance proof, and shoulder/elbow/hand-to-pole attachment <= 1.0 mm across all blows and guards while retaining the fixed saddle pole
  - All affected fixtures and test suites (client/{poses,pose}_test.pmr, core/battle/{forms,reach,contact}_test.pmr, core/shapes/units_test.pmr, core/net/testdata/sideways/render/poses.json, dev/fit_arms/ fixtures and tests) are updated; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, and mise run save:resume all pass
  - 'Owner visual gate: rendered review clips and stills (a real fight closing on a man on foot, the four blows from the side, the body close up at rest, leaning and rearing, guards and parries, LODs and corpses) are published on an independently reviewed dert sheet under drive-calls/ and approved by the owner before merging to main'
---

# task/mounted-bearer-sword

## Purpose
Equip the mounted standard bearer (horse_standard / rider_standard) with a one-handed arming_sword and the leaning bearer_horse_sword rig, update affected fixtures and tests, and produce owner review clips and stills for visual sign-off.

## Scope
In: `content/battle/{units,items,melee}.json`, `content/render/{bodies,poses,corpses,idle}.json`; how a mounted soldier closes and stands in melee (`core/battle/{sim,melee,items,content}.pmr`); a lean that also dips the sword arm (`core/shapes/poses.pmr`, `core/battle/forms.pmr`, `client/poses.pmr`); their tests and fixtures, `core/net/testdata/sideways/render/poses.json`, `dev/fit_arms/` fixtures/tests, plus owner review media.
Out: who may hit whom and when a blow lands (`contact_hits` stays off, slice `U-52SSQNBTD6VKASUS`), `client/{battle_view,served,observer}.pmr`, the `Rig.pin` 2-bone IK mechanism, remote mounted `trunk_yaw` wire replication, how the lance fights, merging to `main` prior to owner visual approval on a `drive-calls/` `dert` sheet.

## Context & constraints
- Step 8 Task B of `slice/s-weapon-lengths` (`U-YSXROH2DZUKYP4PQ`); Task A (`leans` schema, `trunk_yaw` view/pose/glide/served/observer plumbing, `forms.pmr` head-on-trunk fix) and `U-D6JK4RE7QGT5V6NY` (2-DOF mounted contact frames & same-origin `pose_test.pmr` proofs) are both live on `main`.
- `astra` Round 1 (`%260`, idle for Verification Pass 1) returned `CHANGES_REQUESTED` (`0H/3M/0L`) on `bfbb6bec`: (M1) LOD2 dropped the lance without adding a simplified sword; (M2) unparented `off_arm`/`off_forearm` detached up to 50.0 cm from the rotated/leaned `trunk` left shoulder while keeping the pole fixed; (M3) corpse test checked only blade Y-axis tilt instead of all 8 fall/sprawl outward/ground-height/clearance bounds. Prerequisites `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) and `U-PZ6DURQNNM7BT3CU` (`task/rig-pin-client-pose`) land declarative 2-bone IK pinning on `main` first so Fix Round 1 stays strictly within content/fixtures/tests/media.
- Verified geometry & rig design: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` and `candidate_rig.json` (do NOT apply stale Dec-25 `rider-sword.patch`).
- `rider_standard` LOD1/LOD2 MUST preserve `main`'s `5.15 m` pole and `2.9 x 1.9` banner cloth dimensions (`L-VXVBWVJJ3QIYXZGQ`).
- `core/net/testdata/sideways/render/bodies.json` symlinks live `content/render/bodies.json`, so `sideways/render/poses.json` must stay synchronized with `rider_standard`'s `trunk`/`off_arm`/`off_forearm` limb tags and `pin`.
- Owner-only gate (`AGENTS.md`): art direction, look, and feel require owner approval on an independently reviewed `dert` sheet under `drive-calls/` before merging.


## Next
The one fix round is done (`e14ab072`, pushed) and waits for its one verification, which also weighs two faults older than the round: a still guard enters the horse at a few chest angles between those tested, and the sword can enter it while the chest turns under a guard. Both are against the criterion "at any yaw".
Then: main merged in, gates, a reviewed sheet for the owner under `drive-calls/`, hold; nothing goes to main before the owner's answer. The sheet asks or says:
- which flank he should favour: riding in head-on, his agent number's parity decides (`glancing_pass_face` in `core/battle/sim.pmr`), so one bearer has nearly all his foes on the sword's side and another on the standard's; either side is one line
- the left and the low guard slope alike and differ by the height of the fist
- a chop or a thrust is drawn going on past the guard that stops it, as for every man
- a hit on him and a block by him show in the head alone: a hit throws it back by 17 to 20 degrees, a block by about 5, which does not show at playing distance
- the pole hides his face in guards on the standard's side; the four blows look much the same as they land

## Evidence
- Fix round `c2af3d7c..e14ab072` (2026-12-30, the coder's figures, not verified yet; clips in `gpc21:/scratch/agent2/horse-and-sword/U-FBXKSOR4MSQDLKQC-coder2/media/`): a hit, a block or a stopped blow turns only his head, and sword, arm and pole stay at least 0.35 cm clear, at three times the angles too; an unmet slash costs 2.8 to 5.3 ms in all, from 13.7 to 25.2, its dearest frame still up to 0.94 ms; parry 72/75 and 73/75 as before; tests for the standard's part of the clearance, the way back of a guard and the melee clock, each seen to fail without its rule. All gates pass. Not met, by a sweep of every half degree: the right guard goes up to 5.2 cm into the horse with the chest at 31.5 to 34.5 degrees, the low one 1.6 cm at -25.5 to -32.5, the left one 0.4 cm at -33.5; with the chest turning at up to 120 degrees/s, about a quarter of random trials go in, up to 20 cm.
- Review of `09e59960..c2af3d7c` (independent, 2026-12-30): changes needed, for the reactions and three gaps in the tests; holds: lancers identical over 3,600 ticks of a coop battle, 1 thread as 4, men on foot land blows from 1.04 m at the least, guards without reactions clear in 784 cases. Probes in `gpc21:/scratch/agent2/horse-and-sword/U-FBXKSOR4MSQDLKQC-review2/`.
- Guards at `c2af3d7c` (pushed, main `1d79a4a9` in it; the coder's figures, under review; pictures and clips in `gpc21:/scratch/agent2/horse-and-sword/U-FBXKSOR4MSQDLKQC-coder2/media/`): the four guards go out to the man's side and stay at least 0.29 cm clear of horse, pole, arm and body at 25 yaws and 18 places of the man; parry 72/75 against the slash from the right and 73/75 from the left, at 1.1, 1.2 and 1.5 m (at the 0.8, 1.0 and 1.3 m of the other rigs the slash from the right gives 59/75); client against forms 0.0029 mm; swept contact 1.58 %; all gates pass. Not met: with a reaction on top, the sword goes up to 10.9 cm into the horse after a block at 50 to 60 degrees and up to 25.6 cm after a hit, and the pole up to 13.1 cm into the rider. A slash that cannot be met costs up to 0.97 ms in a frame.
- Tune at `897bc5da` (pushed; logs and pictures in `gpc21:/scratch/agent2/horse-and-sword/U-FBXKSOR4MSQDLKQC-coder2/`), not reviewed yet: median hit at 1.220 m, stands at 1.220 m with the foe 49.2 degrees to the side; blows reach 1.504 to 1.565 m and meet the trunk at 1.20 and 1.35 m and a rider at 1.40 m; 5,800 poses of blows and held guards clear; parry 75/75 on both slashes; client against forms 0.0029 mm; swept contact at most 2.04 %; weapon in motion 2.81 cm; corpses 8/8; all gates pass. Not met: the side guards while they stop a slash.
- Before the tune, for the first sheet:
- Branch `mounted-bearer-sword` at commit `bf873b18` (pushed to `origin/mounted-bearer-sword`, merged `origin/main` `d6577793`, 19 changed files, zero production `.pmr` changes outside tests/fixtures).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) code review Verification Pass 1: **`VERDICT: APPROVE` (`0 High, 0 Medium, 0 Low`)**.
- Reach (`674909b1` `gpc21:/scratch/agent1/horse-and-sword/scratch/U-FBXKSOR4MSQDLKQC-coder/proofs-resume.log`, `content/` unchanged at `bf873b18`): `67/67` shipped blow paths pass; `horse_standard` sword reaches `1.648–1.710 m` (bound `[1.55, 1.75] m`).
- Fix Round 1 proofs (`bf873b18` `gpc21:/scratch/agent1/horse-and-sword/scratch/U-FBXKSOR4MSQDLKQC-coder/proofs-resume-fix1.log`):
  - Parry: `75/75` on both slashes (bound `>= 70/75`).
  - Full-lean parity: `460` full-lean poses × `2` signs (`+lean` / `-lean`) = `920` checks across all `37/37` contact-bearing blocks of `44` (including all `3` mounted pinned blocks, zero skipped); max error `+0.001998 mm` / `-0.001980 mm` (bound `<= 5.0 mm`); swept contact disagreement `1.47%` (bound `<= 2.5%`); median weapon-in-motion gap `2.812 cm`, max `2.998 cm` (bound median `<= 5.0 cm`).
  - Clearance & attachment: 25-yaw sweep (`-60..+60 deg`, `1,500` poses) worst pen `-0.73 cm`, stretch `61.59 cm`, pole drift `0.0 mm`; full idle `-2.60 cm`, partial blend `-2.70 cm`, rearing (`0.77 m` lift) `-1.00..-4.32 cm`; attach `<= 0.0009 mm` overall (`<= 0.0008 mm` rearing), zero over-extension.
  - Corpses: Part A `8/8`, Part B `lay_one` `8/8` rider AND `8/8` horse × sprawl pass (`0` fails), `blade_y [0.000, 0.082] m`, `off_y [0.000..0.010, 0.160] m`, zero penetration; Part C severed `off_arm` passes blade flatness (`axis 8.94e-08`), grounding, outward tip, and clearance (`horse_pen -131.32 cm`, `rider_pen -60.31 cm`).
- Gates (`bf873b18` `gpc21:/scratch/agent1/horse-and-sword/scratch/U-FBXKSOR4MSQDLKQC-coder/gates-resume-fix1.log`): `mise run check`, cross-OS `pomar check . --os <os> --deny-warnings --time` (`linux 334`, `macos 334`, `windows 331` modules), `fmt`, `check-line-starts`, `reuse lint --lines`, `dp check`, `save:resume` (`4/4` pass, byte-identical final saves) all PASS.
- Owner visual review `dert` sheet (`astra` `VERDICT: ENDORSE`, `covers: 04fbe07c4f6a0411`): `gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-30-mounted-bearer-sword/mounted-bearer-sword.ask.json`.

## Harvest
- [ ] learning: Pinned off-arm `elbow0` outward/rearward placement and `Rx(tilt)*Rz(roll)` block authoring rule; expanding a mounted rig from 2 blows (235 poses) to 4 blows (465 poses) with 12 `trunk` blocks raises shipped `forms.solids` to `81,673` and tips `test_save_v30`'s 34-room arena over `512 MB` (`core/save/host_test.pmr`).
- [ ] backlog: Scope `core/save/host_test.pmr#host_refusal_with_digest` corrupt-case loop iterations to a per-call scratch arena so 30 calls in `test_save_v30` do not accumulate ~15 MB each in the caller's test arena.
- [ ] decision: a mounted sword stands side-on to its foe at an angle the content sets (`mounted_flank_deg`) and has its own reach (`mounted_reach`)
- [ ] learning: check guards while they move to meet a blow, not only when held; the side view hid the sword in the horse, the front and top views showed it
- [ ] backlog: a mounted bearer never stands still against one man on foot (he wants 1.19 m, the man backs off to 1.32 m: 18 m of drift in 40 s), and chases a foe who backs away at 1.8 m/s for up to 36 s with 7 hits in 121 swings; against another mounted bearer his left guard, chest at -50 degrees, meets 13 of 28 slashes
- [ ] backlog: riders' capes sink up to 20 cm into the horse's rump, on every rider
- [ ] backlog: the bearer on foot drives his left guard's fist up to 23.5 cm through his own trunk at 13 of 27 places of the foe (`swordsman_bare` 25.9 cm at 12 of 27); try `keeps_clear` on both
