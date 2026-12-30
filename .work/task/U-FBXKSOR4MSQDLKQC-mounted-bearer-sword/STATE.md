---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - content/battle/units.json equips horseman.bearer with arming_sword; content/render/bodies.json updates rider_standard LOD0/LOD1/LOD2 from lance to arming_sword (including a simplified sword at LOD2) with trunk, off_arm, and off_forearm limb tags, lies_as head/cape/off_arm/off_forearm/standard tags, outward-nudged saddle pole fixed in horse space with <= 65.5 cm off-arm stretch, and preserved 5.15 m / 2.9 x 1.9 LOD1/LOD2 banner dimensions; content/render/poses.json replaces bearer_lance with bearer_horse_sword declaring leans [25, 50] deg and pin (off_arm, off_forearm, hand_m); content/render/corpses.json and content/render/idle.json match the sword rig
  - core/battle/reach.pmr#check_weapon_reaches passes all 67 shipped blow paths with all 4 horse_standard sword blows in [1.55, 1.75] m; client/pose_test.pmr passes horse_standard weapon parry >= 70/75 on both slashes, client-vs-forms <= 5.0 mm same-origin agreement, <= 2.5% swept contact disagreement, <= 5.0 cm weapon-in-motion gap, LOD1 and LOD2 weapon-presence assertions, explicit all-8-fall/sprawl corpse outward/ground-height/clearance proof, and an explicit 25-yaw (-60..+60 deg, step 5 deg) zero-penetration clearance and rendered shoulder/elbow/hand-to-pole attachment (<= 1.0 mm) proof across all 4 blows and 4 guards while retaining the fixed saddle pole
  - All affected fixtures and test suites (client/{poses,pose}_test.pmr, core/battle/{forms,reach,contact}_test.pmr, core/shapes/units_test.pmr, core/net/testdata/sideways/render/poses.json, dev/fit_arms/ fixtures and tests) are updated; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, and mise run save:resume all pass
  - 'Owner visual gate: rendered review clips and stills (mounted bearer sword blows at side arcs -60/-45/+45/+60 deg, dead-ahead 0 deg, rearing, guards/parries, and corpse) are published on an independently reviewed dert sheet under drive-calls/ and approved by the owner before merging to main'
---

# task/mounted-bearer-sword

## Purpose
Equip the mounted standard bearer (horse_standard / rider_standard) with a one-handed arming_sword and the leaning bearer_horse_sword rig, update affected fixtures and tests, and produce owner review clips and stills for visual sign-off.

## Scope
In: `content/battle/units.json`, `content/render/{bodies,poses,corpses,idle}.json`, `client/{poses,pose}_test.pmr`, `core/battle/{forms,reach,contact}_test.pmr`, `core/shapes/units_test.pmr`, `core/net/testdata/sideways/render/poses.json`, `dev/fit_arms/` fixtures/tests, plus owner review media rendered into scratch/drive-calls.
Out: `core/battle/{sim,melee,strikes,world,runner,session}.pmr` (no combat rule changes), `client/{battle_view,served,observer}.pmr` (Slot 1), `Rig.pin` 2-bone IK mechanism (lands first in prerequisites `U-PG3WL4UI22ZU2L7N` `task/rig-pin-core-ik` and `U-PZ6DURQNNM7BT3CU` `task/rig-pin-client-pose`), remote mounted `trunk_yaw` wire replication (separate follow-up if owner wants Option 3), merging to `main` prior to owner visual approval on a `drive-calls/` `dert` sheet.

## Context & constraints
- Step 8 Task B of `slice/s-weapon-lengths` (`U-YSXROH2DZUKYP4PQ`); Task A (`leans` schema, `trunk_yaw` view/pose/glide/served/observer plumbing, `forms.pmr` head-on-trunk fix) and `U-D6JK4RE7QGT5V6NY` (2-DOF mounted contact frames & same-origin `pose_test.pmr` proofs) are both live on `main`.
- `astra` Round 1 (`%260`, idle for Verification Pass 1) returned `CHANGES_REQUESTED` (`0H/3M/0L`) on `bfbb6bec`: (M1) LOD2 dropped the lance without adding a simplified sword; (M2) unparented `off_arm`/`off_forearm` detached up to 50.0 cm from the rotated/leaned `trunk` left shoulder while keeping the pole fixed; (M3) corpse test checked only blade Y-axis tilt instead of all 8 fall/sprawl outward/ground-height/clearance bounds. Prerequisites `U-PG3WL4UI22ZU2L7N` (`task/rig-pin-core-ik`) and `U-PZ6DURQNNM7BT3CU` (`task/rig-pin-client-pose`) land declarative 2-bone IK pinning on `main` first so Fix Round 1 stays strictly within content/fixtures/tests/media.
- Verified geometry & rig design: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` and `candidate_rig.json` (do NOT apply stale Dec-25 `rider-sword.patch`).
- `rider_standard` LOD1/LOD2 MUST preserve `main`'s `5.15 m` pole and `2.9 x 1.9` banner cloth dimensions (`L-VXVBWVJJ3QIYXZGQ`).
- `core/net/testdata/sideways/render/bodies.json` symlinks live `content/render/bodies.json`, so `sideways/render/poses.json` must stay synchronized with `rider_standard`'s `trunk`/`off_arm`/`off_forearm` limb tags and `pin`.
- Owner-only gate (`AGENTS.md`): art direction, look, and feel require owner approval on an independently reviewed `dert` sheet under `drive-calls/` before merging.


## Next
Owner answered visual review sheet `2026-12-30-mounted-bearer-sword/mounted-bearer-sword.ask.json` with **`tune`** (`2026-12-30T10:43:40Z`, sheet marked applied `190fd8c`, hold released):
1. "a mounted sword wielder needs to get closer to the target in order to hit the target"
2. "also, the blocks look wonky"

Hold / handoff checkpoint (2026-12-30): Full quantitative tune investigation & engineering spec is complete and archived on the `dert` shelf at `m2-drive-handoff/U-FBXKSOR4MSQDLKQC-tune-plan-REPORT.md` (branch `origin/mounted-bearer-sword` pushed cleanly at `bf873b18`).
- **Part 1 (Option A1):** Optional `mounted_reach` on weapon items (`arming_sword.mounted_reach = 1.40` in `items.json`, foot `1.55` unchanged), `leashed_fight_point` using `unit.radius + target_radius` (`1.19 m` horse-vs-foot standoff), optional `mounted_flank_deg: 50.0` in `melee.json` on `sword`/`club` (`0.0` on `lance`), and optional `strike_dip` on `rig.leans` (`arm +18°` scaled by `lean_share`) so flank cuts hit footman `Trunk` at `y = 1.34–1.55 m` (`drawn_reach 1.51–1.59 m`) instead of skimming helmets at `1.67–1.89 m` behind a nose-first horse head.
- **Part 2 (block fixes):** Parent & size `rider_standard` mail skirt (`blk[5]`, `limb: trunk`), replace oversized X-crossed shoulder mantles (`blks[8..9]`) with `rider`'s neat plates, lower pinned left grip to `y = 1.20 m` with natural `elbow0 = [0.46, 1.13, -0.12]` and nudged pole (`<= -0.34 cm` SAT clearance across 1,500 poses, `-1.18 cm` rearing), re-pivot right `forearm`/`weapon` to remove the `8.2 cm` elbow overhang & `2.0 cm` fist step, relax `guard:low` wrist pitch `+115° -> +82°`, and sync `corpses.json`, `idle.json`, and LOD1/LOD2 (`5.15 m` pole & `2.9 x 1.9` banner preserved).

Next lead step: update `STATE.md` Scope/Criteria for Option A1 (note `AGENTS.md` pre-pre-alpha rule `8cbf8c5d`), merge `origin/main` into `mounted-bearer-sword`, dispatch coder implementing `m2-drive-handoff/U-FBXKSOR4MSQDLKQC-tune-plan-REPORT.md` (with its Section 3 disproving bounds), pass `astra` review + full gates, re-film updated clips/stills per Section 4, and publish a refreshed `astra`-endorsed `dert` sheet for owner approval before merging to `main`.

## Evidence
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
