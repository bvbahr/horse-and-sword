---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-27
success_criteria:
  - Foot soldier max speeds are tuned down by approximately 50% in content while mounted speeds stay unchanged (owner confirmed keep-50 on drive-calls/2026-12-28-foot-speed-and-halt-ease; cavalry speed and quick march deferred to fatigue)
  - Formation/slot arrival smoothly reduces speed over a short content-configured distance (arrival_ease_m = 0.5 m per owner feedback on drive-calls/2026-12-28-foot-speed-and-halt-ease) so a halting company eases into its target position without overshooting and sliding back
  - Effects on battle pace, steering/formation tests, net:hash, save:resume, and smoke are measured and reported
  - Owner has seen before-and-after halt clips at arrival_ease_m = 0.5 m (including with steps-back-at-a-halt's 2 m backing rule) on a dert sheet and approved the shorter halt feel
awaiting: owner
awaiting_since: 2026-12-28
---

# task/foot-speed-and-halt-ease

## Purpose
Try lowering foot soldier speeds by ~50% and braking over the last 3 m so companies ease smoothly into their target position instead of overshooting and sliding back (owner feedback on drive-calls/2026-12-26e-steps-back, halt).

## Scope
In: tuning foot soldier speeds down by ~50% in content (`content/battle/units.json` and any related walk/march pacing in content), adding content-configured deceleration over the last 3 m into a formation/slot target position in `core/battle/sim.pmr` (and client prediction `core/net/predict.pmr` if affected), measuring battle/gate effects, and filming before/after halt clips (with `steps-back-at-a-halt`'s `gives_ground_m = 2.0`) for a dert sheet.
Out: mounted cavalry speeds, combat strike timing/reaches, and merging before the owner judges the clips.

## Context & constraints
- Requested by the owner on `drive-calls/2026-12-26e-steps-back` (2026-12-27, question `halt`): *"the soldiers are unnaturally eased back into the target position. let's try: 1) overall tuning down foot soldier speeds by approx 50% 2) let the soldiers decrease speed the last 3 meters and ease _into_ the target position"*.
- Current foot `max_speed` in `content/battle/units.json`: `rabble`/`spearman` 3.2 m/s, `swordsman`/`household_guard`/`swordsman_bare` 3.6 m/s (so ~50% reduction is ~1.6 and ~1.8 m/s — also check gait/stride scaling in `content/render/` and idle settle thresholds so animations look natural at half speed!).
- Pairs with `U-P7FA2GQGFM5AUHLE` (`task/steps-back-at-a-halt`, branch `steps-back-at-a-halt` `94545df`, `gives_ground_m = 2.0`).

## Next
Hold: Awaiting owner review of 0.5 m halt ease clips on drive-calls/2026-12-28-halt-ease-05m/halt-ease-05m.ask.json

Published independently reviewed sheet: http://10.11.1.21:8765/_/s/atx6yr5hyx (`astra` endorsed `keep-05m` first; `dert check`: sound).
Once owner answers: apply the single remaining `astra` Verification Pass 1 Medium on branch `foot-speed-and-halt-ease` (`dcf80257`, `core/save/battle.pmr:316-319` — direction-specific ULP residual validation via exact `f32(f64(raw) + f64(sub)) == raw` + malformed-save regressions for both axes) and re-review before merging alongside `task/steps-back-at-a-halt` (`94545df0`).

## Evidence
- Owner answered `drive-calls/2026-12-28-foot-speed-and-halt-ease/foot-speed-and-halt-ease.ask.json` (2026-12-28T14:18:42Z): accepted ~50% foot speeds (`keep-50`, revisiting infantry/cavalry speeds and quick march when fatigue lands) and requested trying a much shorter `arrival_ease_m = 0.5` m (`shorter-ease`).
- Rebased `foot-speed-and-halt-ease` cleanly onto `main` (`171acf7a`) with Save v27→v28 (`2192ebfb`), tuned `arrival_ease_m = 0.5` m (`497c41e8`), and added compensated sub-ULP formation residuals `sub_x`/`sub_y` persisted & hashed in Save v28 plus tightened mounted heading resume assertions (`dcf80257`).
- Fresh probe metrics on `dcf80257` (`gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-28-halt-ease-05m/evidence/probe-05m.log`, pre-declared bounds in `bounds.txt`): straight Hold stops in `21` ticks (`0.70 s`, `0.476 m`) for swordsmen and `24` ticks (`0.80 s`, `0.479 m`) for spearmen; ordered 200-man March overshoot `0.0000 m`, `0/200` `< -0.05 m/s`; all 11 sampled `army_refused_flank` Holds stop in `20–21` ticks with `0.000015–0.01173 m` max slot overshoot and `0` `< -0.05 m/s`; controlled 35°/80° foot wheeling Holds `0.01575 m` / `0.00003 m`, `0/200`; galloping 35° cavalry Hold `1.41 m` (`58/100`, down 32% from `main`'s `2.07 m`).
- Battle-pace over 3600 ticks (`main` `171acf7a` -> `dcf80257`): `four_tiers` contact `30.5 -> 40.8 s`, dead `[389, 373] -> [302, 315]`; `coop_adaptive` contact `40.9 -> 39.2 s`, dead `[541, 499] -> [169, 30]`; `army_refused_flank` contact `66.4 -> 99.8 s`, dead `[233, 220] -> [1, 27]`, `0` stalls.
- All 7 gates passed on `dcf80257` (`gpc21:/scratch/agent1/horse-and-sword/scratch/U-F6JCLFMVXRIZWWKT-05m/gates/`): cross-OS `pomar check` (0 warnings across linux/macos/windows), `check-line-starts.sh` + `reuse lint`, `mise run check` (`694/694`), `check:traps` (`405/405`), `net:hash` (`1t/4t` identical `0xc5a49b0c81c40cc7`), `save:resume` (`4/4` byte-identical with `four_tiers --bearer-falls --save-at 2650`), `smoke` (`smoke-resume` pass, `0` drops, worst miss `0.066 m`).
- Deterministic 30.00 fps comparison clips (`ordered-halt-05m.webm`, `refused-flank-halt-05m.webm`) and contact sheets published on `drive-calls/2026-12-28-halt-ease-05m/halt-ease-05m.ask.json` (http://10.11.1.21:8765/_/s/atx6yr5hyx).
- Independent `astra` Verification Pass 1 (`drive-calls/2026-12-28-halt-ease-05m/reviews/astra-review.md`): **Sheet Recommendation Verdict: ENDORSE** (all 5 sheet edits verified, `keep-05m` endorsed first for owner evaluation; `dert check`: sound); **Code Verdict: REQUEST CHANGES** on 1 remaining Medium (`core/save/battle.pmr:316-319` symmetric ULP residual bound admits impossible downward residuals at powers of two like `x = 65536 m` and multiple ULPs via `+1e-6` at small coordinates — fix pre-merge after owner answer).

## Harvest
- [ ] learning: `slow.so` filming drops frames before `SLOW_FROM` when PNG saving takes ~80 ms/frame; set `SLOW_FIRST=$SLOW SLOW_FROM=0 SLOW=$SLOW` for uniform 30.00 fps capture.
- [ ] learning: Recovering `formation.vel_x/vel_y` from `(next_x - prev_x) / dt` quantizes velocity to f32 position ULP / dt and defeats slow braking at large valid field coordinates; store exact intended velocity (clamped only on arena-edge clipping) and scale any terminal arrival speed floor with local f32 position ULP up to `content.pmr`'s 100000 m field bound.
- [ ] decision: Document `arrival_ease_m` and coupled linear+angular formation Hold braking (once owner settles the feel call and code lands).
