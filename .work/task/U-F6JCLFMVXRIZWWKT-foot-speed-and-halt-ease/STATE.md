---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-27
success_criteria:
  - Foot soldier max speeds are tuned down by approximately 50% in content while mounted speeds stay unchanged (owner confirmed keep-50 on drive-calls/2026-12-28-foot-speed-and-halt-ease; cavalry speed and quick march deferred to fatigue)
  - Formation/slot arrival smoothly reduces speed and turn rate over arrival_ease_m = 0.5 m without bang-bang wheel_deadzone_rad chatter or inner-wing velocity reversals, so a halting company eases into its target position without overshooting, sliding back, or walking stutter
  - Save v28 sub-ULP formation residuals validate exact direction-specific representable spacing (`f32(f64(raw) + f64(sub)) == raw`, zero at `raw == 0.0`) on both axes so restored slow steps can never reverse direction
  - Effects on battle pace, steering/formation tests, net:hash, save:resume, and smoke are measured and reported
  - Owner has seen fresh non-stuttering before-and-after halt clips at arrival_ease_m = 0.5 m on a dert sheet and approved the shorter halt feel
awaiting: owner
awaiting_since: 2026-12-29
---

# task/foot-speed-and-halt-ease

## Purpose
Try lowering foot soldier speeds by ~50% and braking over the last 0.5 m (`arrival_ease_m = 0.5`) so companies ease smoothly into their target position without overshooting, sliding back, or walking stutter (owner feedback on drive-calls/2026-12-26e-steps-back, drive-calls/2026-12-28-foot-speed-and-halt-ease, and drive-calls/2026-12-28-halt-ease-05m).

## Scope
In: tuning foot soldier speeds down by ~50% in content (`content/battle/units.json`), adding content-configured deceleration (`arrival_ease_m = 0.5 m`) and continuous smooth wheeling/eased arrival turning in `core/battle/drill.pmr` (eliminating bang-bang `wheel_deadzone_rad` chatter and inner-wing reversal during eased March arrival), Save v28 exact direction-specific compensated sub-ULP formation residuals in `core/save/battle.pmr`, measuring battle/gate/stutter effects, and filming fresh non-stuttering before/after halt clips for a dert sheet.
Out: mounted cavalry speeds, combat strike timing/reaches, and merging before the owner judges the clips.

## Context & constraints
- Requested by the owner on `drive-calls/2026-12-26e-steps-back` (2026-12-27, question `halt`), narrowed to `keep-50` + `arrival_ease_m = 0.5 m` on `drive-calls/2026-12-28-foot-speed-and-halt-ease` (2026-12-28), and refined after owner's defect comment on `drive-calls/2026-12-28-halt-ease-05m` (2026-12-28T23:31:34Z): *"why is the \"ease\" actually making the walking stutter?"*.
- Current foot `max_speed` in `content/battle/units.json`: `rabble`/`spearman` 3.2 m/s, `swordsman`/`household_guard`/`swordsman_bare` 3.6 m/s (halved to 1.6 and 1.8 m/s).
- Pairs with `U-P7FA2GQGFM5AUHLE` (`task/steps-back-at-a-halt`, branch `steps-back-at-a-halt` `94545df`, `gives_ground_m = 2.0`).

## Next
Hold: Awaiting owner review of non-stuttering 0.5 m halt-ease clips on drive-calls/2026-12-29-halt-ease-05m-smooth/halt-ease-05m-smooth.ask.json

Branch `foot-speed-and-halt-ease` (`b080c4f3`, pushed to `origin/foot-speed-and-halt-ease`, unmerged) is code-approved (`astra`, 0H/0M/0L) with all 7 gates passing and fresh non-stuttering 30.00 fps comparison clips published on `drive-calls/2026-12-29-halt-ease-05m-smooth/halt-ease-05m-smooth.ask.json` (http://10.11.1.21:8765/_/s/uovbogi5nh). Merge alongside `steps-back-at-a-halt` (`94545df0`) once the owner answers.

## Evidence
- Owner commented on `drive-calls/2026-12-28-halt-ease-05m/halt-ease-05m.ask.json` (2026-12-28T23:31:34Z, `choice: null`): *"why is the \"ease\" actually making the walking stutter?"*. Root-cause diagnosis on `ordered-halt-05m.webm`: (1) discontinuous bang-bang deadzone step at `core/battle/drill.pmr:893-896` snaps `raw_turn.omega` from `0` to full `turn_omega_cap` at `abs(wanted) > wheel_deadzone_rad`, causing a 3-tick `[wheel, wheel, straight]` chatter that drops inner-wing `slot_vx` by 95% (`+1.44 -> +0.075 m/s`, `3.0x–3.4x` foreground pixel-diff lurches every 3rd frame while outer wing stays smooth); (2) inside `rem < arrival_ease_m` on `March`, `base_speed` eases toward `0` while `raw_turn.omega` does not ease, so `combined_budget` accelerates `omega` right before stopping and reverses inner-wing `slot_vx` down to `-1.21 m/s`. Releasing hold to fix both + `astra`'s `core/save/battle.pmr:316-319` Medium and re-film clean clips.
- Owner answered `drive-calls/2026-12-28-foot-speed-and-halt-ease/foot-speed-and-halt-ease.ask.json` (2026-12-28T14:18:42Z): accepted ~50% foot speeds (`keep-50`, revisiting infantry/cavalry speeds and quick march when fatigue lands) and requested trying a much shorter `arrival_ease_m = 0.5` m (`shorter-ease`).
- Rebased `foot-speed-and-halt-ease` cleanly onto `main` (`171acf7a`) with Save v27→v28 (`2192ebfb`), tuned `arrival_ease_m = 0.5` m (`497c41e8`), and added compensated sub-ULP formation residuals `sub_x`/`sub_y` persisted & hashed in Save v28 plus tightened mounted heading resume assertions (`dcf80257`).
- Fresh probe metrics on `dcf80257` (`gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-28-halt-ease-05m/evidence/probe-05m.log`, pre-declared bounds in `bounds.txt`): straight Hold stops in `21` ticks (`0.70 s`, `0.476 m`) for swordsmen and `24` ticks (`0.80 s`, `0.479 m`) for spearmen; ordered 200-man March overshoot `0.0000 m`, `0/200` `< -0.05 m/s`; all 11 sampled `army_refused_flank` Holds stop in `20–21` ticks with `0.000015–0.01173 m` max slot overshoot and `0` `< -0.05 m/s`; controlled 35°/80° foot wheeling Holds `0.01575 m` / `0.00003 m`, `0/200`; galloping 35° cavalry Hold `1.41 m` (`58/100`, down 32% from `main`'s `2.07 m`).
- Battle-pace over 3600 ticks (`main` `171acf7a` -> `dcf80257`): `four_tiers` contact `30.5 -> 40.8 s`, dead `[389, 373] -> [302, 315]`; `coop_adaptive` contact `40.9 -> 39.2 s`, dead `[541, 499] -> [169, 30]`; `army_refused_flank` contact `66.4 -> 99.8 s`, dead `[233, 220] -> [1, 27]`, `0` stalls.
- All 7 gates passed on `dcf80257` (`gpc21:/scratch/agent1/horse-and-sword/scratch/U-F6JCLFMVXRIZWWKT-05m/gates/`): cross-OS `pomar check` (0 warnings across linux/macos/windows), `check-line-starts.sh` + `reuse lint`, `mise run check` (`694/694`), `check:traps` (`405/405`), `net:hash` (`1t/4t` identical `0xc5a49b0c81c40cc7`), `save:resume` (`4/4` byte-identical with `four_tiers --bearer-falls --save-at 2650`), `smoke` (`smoke-resume` pass, `0` drops, worst miss `0.066 m`).
- Deterministic 30.00 fps comparison clips (`ordered-halt-05m.webm`, `refused-flank-halt-05m.webm`) and contact sheets published on `drive-calls/2026-12-28-halt-ease-05m/halt-ease-05m.ask.json` (http://10.11.1.21:8765/_/s/atx6yr5hyx).
- Independent `astra` Verification Pass 1 (`drive-calls/2026-12-28-halt-ease-05m/reviews/astra-review.md`): **Sheet Recommendation Verdict: ENDORSE** (all 5 sheet edits verified, `keep-05m` endorsed first for owner evaluation; `dert check`: sound); **Code Verdict: REQUEST CHANGES** on 1 remaining Medium (`core/save/battle.pmr:316-319` symmetric ULP residual bound admits impossible downward residuals at powers of two like `x = 65536 m` and multiple ULPs via `+1e-6` at small coordinates — fix pre-merge after owner answer).
- Fixed both walking-stutter root causes and Save v28 sub-ULP validation on rebased branch `foot-speed-and-halt-ease` (`0316575a` + Fix Round 1 `b080c4f3`, base `090f43d1`, pushed to `origin/foot-speed-and-halt-ease`, unmerged): C^0 `wheel_deadzone_rad` ramp + unified non-pivot `March` turn cap (`core/battle/drill.pmr`), exact IEEE-754 direction-specific Save v28 `sub_x`/`sub_y` check (`core/save/battle.pmr`), and regression suites (`core/battle/drill_test.pmr`, `core/save/battle_test.pmr`).
- Independent `astra` code Verification Pass 1 on `b080c4f3` (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.foot-speed-smooth-review.01MB0N0YN8BCTGQGX0W3SD4R3D.11.md`): **APPROVE — 0 High / 0 Medium / 0 Low** across Criteria 1–4 (Criterion 5 owner-gated).
- All 7 gates passed on `b080c4f3`: cross-OS `pomar check . --os linux|macos|windows --deny-warnings` exit 0 (`lead-verify.log`), `fmt`/`line-starts`/`reuse`/`dp check` clean, `mise run check` (`418/274/2/91/2/3/4` in `241.18 s`), `check:traps` (`418/418`), `net:hash` (`1t == 4t == 0x1481573aa3e0dbf3`), `save:resume` (`4/4` byte-identical), `smoke` (`403` ticks, `0` starved, `0` misses `> 0.25 m`, `smoke-resume` PASS).
- Fresh non-stuttering 30.00 fps comparison clips (`ordered-halt-05m.webm`, `refused-flank-halt-05m.webm`), contact sheets, and probe/smoothness evidence (`max/med` `1.156x` & `1.085x`, 10 Hz phase ratio `1.009x` & `1.001x`, `0.000061 m` ordered overshoot, `0` foot reversals `< -0.05 m/s`) published on `drive-calls/2026-12-29-halt-ease-05m-smooth/halt-ease-05m-smooth.ask.json` (http://10.11.1.21:8765/_/s/uovbogi5nh; raw evidence http://10.11.1.21:8765/_/s/npmfmsdaeo), independently reviewed and **ENDORSED** by `astra` (`drive-calls/2026-12-29-halt-ease-05m-smooth/reviews/astra-review.md`, digest `362edf3deb22bb2a`, `dert check`: sound). Superseded sheet `drive-calls/2026-12-28-halt-ease-05m/halt-ease-05m.ask.json` marked applied.

## Harvest
- [ ] learning: `slow.so` filming drops frames before `SLOW_FROM` when PNG saving takes ~80 ms/frame; set `SLOW_FIRST=$SLOW SLOW_FROM=0 SLOW=$SLOW` for uniform 30.00 fps capture.
- [ ] learning: Recovering `formation.vel_x/vel_y` from `(next_x - prev_x) / dt` quantizes velocity to f32 position ULP / dt and defeats slow braking at large valid field coordinates; store exact intended velocity (clamped only on arena-edge clipping) and scale any terminal arrival speed floor with local f32 position ULP up to `content.pmr`'s 100000 m field bound.
- [ ] decision: Document `arrival_ease_m` and coupled linear+angular formation Hold braking (once owner settles the feel call and code lands).
