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
Owner answered `drive-calls/2026-12-28-foot-speed-and-halt-ease/foot-speed-and-halt-ease.ask.json` (2026-12-28T14:18:42Z):
- `foot-speed: keep-50` (*"we will revisit when we have fatigue, because we'll add a quick march then too. The cavalry should also get slower, but we'll revisit it then"*).
- `halt-ease: shorter-ease` (*"yes, the ease is way too long. let's try a really short one - e.g. 0.5 meter"*).

Next: on worktree `gpc21:/scratch/agent1/horse-and-sword/foot-speed-and-halt-ease` (branch `foot-speed-and-halt-ease`, `6f66f4f`), rebase onto current `main` (bumping Save `VERSION` above `main`), change `arrival_ease_m` to `0.5` m in `content/battle/tuning.json`, fix the 1 remaining `astra` Verification Pass 1 Medium (`core/battle/drill.pmr:922,1184` position-resolution-aware March ULP floor for valid fields up to `100000 m`), re-measure overshoot/battle-pace and film fresh 0.5 m halt comparison clips for a quick owner dert check, get `astra` code + sheet verification, then merge alongside `task/steps-back-at-a-halt` (`94545df`).

## Evidence
- Owner answered `drive-calls/2026-12-28-foot-speed-and-halt-ease/foot-speed-and-halt-ease.ask.json` (2026-12-28T14:18:42Z): accepted ~50% foot speeds (`keep-50`, revisiting infantry/cavalry speeds and quick march when fatigue lands) and requested trying a much shorter `arrival_ease_m = 0.5` m (`shorter-ease`).
- Commits on branch `foot-speed-and-halt-ease`: `0bf2034` (halved all 5 unmounted `max_speed` in `content/battle/units.json`, `arrival_ease_m = 3.0` in `content/battle/tuning.json` + `core/battle/drill.pmr`, removed 1-tick slot phase lead in `core/battle/sim.pmr`, Save v25) and `6f66f4f` (Fix Round 1: constrained arrived-March coasting in disciplined + Brawl, `step_position_and_vel` exact velocity stepping, coupled linear+angular wheeling Hold braking with `formation.omega` in Save v25 + `world::digest`, fail-closed velocity/omega Save v25 validation + `EditedContent` clamping).
- Pre-written bounds and raw probe logs (`gpc21:/scratch/agent1/horse-and-sword/scratch/U-F6JCLFMVXRIZWWKT-foot-speed/probe-fix1-final.log`): all 9 measured `army_refused_flank` Holds (including straight F1/F3/F5/F8/F10 and wheeling F8/F1), controlled 100-swordsman `halt_ordered`, and controlled 35°/80° foot wheeling Holds measured `0.000 m` overshoot and `0` soldiers `< -0.05 m/s`; wheeling cavalry Hold measured `0.00076 m` overshoot and `0` `< -0.05 m/s`.
- Battle-pace over 3600 ticks (`main -> 6f66f4f`): `four_tiers` contact `30.5 -> 41.2 s`, kill `37.4 -> 47.7 s`, dead `[389, 373] -> [314, 308]`; `coop_adaptive` contact `40.9 -> 39.1 s`, kill `44.4 -> 41.4 s`, dead `[541, 499] -> [178, 26]`; `army_refused_flank` contact `66.4 -> 99.3 s`, kill `72.7 -> 100.8 s`, dead `[233, 220] -> [2, 22]`.
- All 5 gates passed on `6f66f4f` (`gpc21:/scratch/agent1/horse-and-sword/scratch/U-F6JCLFMVXRIZWWKT-foot-speed/gates/`): `mise run check` (`520/520`), `check:traps` (`301/301`), `net:hash` (`1t/4t` agree), `save:resume` (`300/300` × 4 byte-identical), `smoke` (pass); lead directly ran `pomar test` on `content_test`, `drill_test`, `sim_test`, `battle_test` (`91/91` passed).
- Independent `astra` review (`drive-calls/2026-12-28-foot-speed-and-halt-ease/reviews/foot-speed-and-halt-ease.md`): **Sheet Recommendation Verdict: ENDORSE** (`keep-3m` and `keep-50` for owner evaluation; published at `http://10.11.1.21:8765/_/s/ag2rqj4dyx`, `dert check`: sound); **Code Verdict: REQUEST CHANGES** on 1 remaining Medium finding (`core/battle/drill.pmr:922,1184`: fixed `0.016 m/s` March floor still stalls below 0.5 ULP at `x = 65536..100000 m`, valid per `content.pmr:1517-1518`).

## Harvest
- [ ] learning: `slow.so` filming drops frames before `SLOW_FROM` when PNG saving takes ~80 ms/frame; set `SLOW_FIRST=$SLOW SLOW_FROM=0 SLOW=$SLOW` for uniform 30.00 fps capture.
- [ ] learning: Recovering `formation.vel_x/vel_y` from `(next_x - prev_x) / dt` quantizes velocity to f32 position ULP / dt and defeats slow braking at large valid field coordinates; store exact intended velocity (clamped only on arena-edge clipping) and scale any terminal arrival speed floor with local f32 position ULP up to `content.pmr`'s 100000 m field bound.
- [ ] decision: Document `arrival_ease_m` and coupled linear+angular formation Hold braking (once owner settles the feel call and code lands).
