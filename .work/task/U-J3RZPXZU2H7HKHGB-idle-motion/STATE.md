---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Content-driven idle motion parameters and profiles live in content/render/idle.json with strict load validation and zero silent fallbacks
  - Posing supports deterministic sparse cooldown-slot idle beats, skewed per-agent personality, optional 2D+t simplex probability/sway modulation, and post-halt settling without breaking fight poses or far-tier budget
  - Side-by-side looping MP4 clips on a dert review sheet cover distribution A/B (frozen vs direct simplex vs sparse+simplex), restraint levels, close-up motion vocabulary + post-halt settle, and regulars vs levies
  - mise run check passes and 5,000-agent headless gpc21 bench confirms posing stays inside the 60 fps budget
  - Owner answers the review sheet and chosen scope is applied or cleanly handed off
---

# task/idle-motion

## Purpose
Explore soldier and formation idle motion (breathing, head glances, weight shifts, weapon/shield fidgets, post-halt settling, and regulars vs levies) with content-driven distributions and dert video clips for owner review.

## Scope
In:
- Content-driven soldier idle motion engine (`content/render/idle.json`, `client/idle.pmr`) wired into hierarchical posing (`client/pose.pmr`), stage tracking (`client/stage.pmr`), and CLI overrides (`client/main.pmr`).
- Four locked-camera study scenarios and cameras (`idle_company`, `idle_closeup`, `idle_halt`, `idle_discipline`) testing distributions (frozen vs direct Simplex vs sparse cooldown-slots vs hybrid sparse + Simplex mood/wind), restraint levels (`0.6x` / `1.0x` / `1.5x`), close-up vocabulary + post-halt ripple settling, and regulars vs levies.
- Looping 30 fps H.264 MP4 review clips + audited dert review sheet + 5,000-agent `render_bench` measurement.

Out:
- Horse idle motions (stomping, tail flicks, ear/neck fidgets, rearing) — deferred to a follow-up study.
- Environmental cloth/foliage shader rustling — deferred to a follow-up study.
- Any edits to `content/render/poses.json` or `client/telegraph.pmr` (owned by sibling work).

## Context & constraints
- `PILLARS.md`: content holds values (`content/render/idle.json`), code holds mechanisms (`client/idle.pmr`, `client/pose.pmr`); zero silent fallbacks.
- `L-5REH3S6WUC66HPSC`: still limbs skip trig and far tiers (`tier > max_tier`) pay zero idle posing cost; tier-1 combined body+legs stay grounded.
- `D-7CAS6HOYCL2TESCZ`: combat swings/guards suppress idle motion cleanly so melee telegraphs stay crisp.
- All build outputs live under `$HAS_BUILD`; temporary PNG captures live under `/scratch/agent2/horse-and-sword/idle-motion-frames/` and are cleaned up once MP4 clips are verified.

## Next
Wait for owner answers on the Round 1 dert review sheet (`idle-motion/idle-motion.ask.json`), apply chosen settings and scope, and either merge to `main` or proceed to Round 2 (horses + environmental rustling).

## Evidence
- Owner answered all 6 questions on the Round 1 dert review sheet (`idle-motion/idle-motion.ask.json`): `hybrid`, `moderate-10` (1.0x), `soften-halt` + ~150 ms earlier settle, `keep-profiles-and-study-kinds`, `max-tier-1` (`<= 200 m`), `merge-then-round2`.
- Applied post-halt tuning in `content/render/idle.json`, `client/idle.pmr`, `client/pose.pmr`, `client/idle_test.pmr`: raised `halt_speed_mps` (`0.18 -> 0.50`) and `move_speed_mps` (`0.25 -> 0.65`), tightened `delay_max_s` (`0.52 -> 0.34`) and `duration_s` (`1.4 -> 1.25`), decoupled `settle_weight` during late deceleration so the plant starts ~150-200 ms earlier right into the stop, softened settle amplitudes by ~35%, skipped `simplex3` in `step_track` on inactive far tiers, and verified visually in `clips/04c-post-halt-tuned.mp4`.
- Commit `39d472c`: content-driven idle engine (`content/render/idle.json`, `client/idle.pmr`), hierarchical idle posing (`client/pose.pmr`), frame sequence capture (`client/stage.pmr`), CLI overrides (`client/main.pmr`), soldier idle tags (`content/render/bodies.json`), unit tests (`client/idle_test.pmr`, `client/pose_test.pmr`); `mise run check` passed (39 core + 24 client tests).
- Commit `1fa051f`: four locked-camera study scenarios and cameras (`idle_company`, `idle_closeup`, `idle_halt`, `idle_discipline`) with `scenario_test.pmr` coverage and verified framing.
- Fast-exit optimization in `client/idle.pmr`: skips unused tier-1 stance/leg/torso/arm math and checks slot timing windows and probability bounds before evaluating `simplex3`, cutting `max_tier=1` `cpu pose` p99 nearly in half with identical visual output.
- 5,000-agent headless `render_bench` on `gpc21` (RTX 3080 Ti, 1920x1080, 4x MSAA, `gritty_lowfi`, 3,780 frames, zero culling):
  - `off` (`tiered`): `cpu pose` 0.36 / 0.71 ms, `frame` 1.02 / 1.77 ms (977 / 565 fps)
  - `hybrid`, `max_tier=0` (`<= 75 m`, `tiered`): `cpu pose` 0.38 / 1.51 ms, `frame` 0.67 / 1.88 ms (1489 / 531 fps)
  - `hybrid`, `max_tier=1` (`<= 200 m`, `tiered`): `cpu pose` 0.39 / 2.77 ms, `frame` 0.67 / 3.15 ms (1502 / 318 fps)
  - `hybrid`, `max_tier=1` (`detail=full`, all 5,000 at tier 0): `cpu pose` 1.97 / 5.03 ms, `frame` 4.31 / 6.90 ms (232 / 145 fps)
- Eight 30 fps H.264 MP4 study clips rendered and visually verified in `clips/` under the dert shelf (`idle-motion/`), temporary raw PNG frames deleted from `/scratch`.

## Harvest
- [ ] decision: Round 1 soldier and formation idle motion direction (Hybrid Sparse + Simplex, 1.0x moderate default, earlier/softer post-halt settle, Regulars/Levies profiles + study kinds, Tier-1 LOD <= 200 m)
- [ ] learning: Fast-exit cooldown slots and post-halt settle windows before evaluating 3D Simplex noise, and skip lower-body stance math on tier-1 LODs that have no tagged leg/torso blocks — keeps 5,000-agent idle posing > 300 fps at p99.
- [ ] backlog: Situational and morale-driven idle restlessness (modulate idle scale/cadence by veterancy, fatigue, or tactical stress such as facing a numerically superior enemy)
- [ ] backlog: Idle motion Round 2 — horse idle motions (stomping, tail/ear/neck fidgets, rearing) and environmental cloth/foliage rustling

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Implemented content-driven idle motion engine (client/idle.pmr, content/render/idle.json), hierarchical idle posing in client/pose.pmr, clip frame numbering in client/stage.pmr, and idle part tags on soldier bodies; mise run check passed (39 core + 24 client tests).
- 2026-12-20 Added and visually framed four locked-camera study scenarios (idle_company, idle_closeup, idle_halt, idle_discipline) with full scenario test coverage.
- 2026-12-20 Rendered and visually verified all 8 30 fps MP4 study clips, optimized idle evaluator fast exits, and benchmarked 5,000-agent render_bench (318 fps p99 at max_tier=1, 531 fps p99 at max_tier=0).
- 2026-12-20 Audited, published, and pushed Round 1 dert review sheet (idle-motion/idle-motion.ask.json, covers 4e8e613e5e26472a) and updated visual-notebook/README.md.
- 2026-12-20 Applied owner review answers (softer ~35% and ~150 ms earlier post-halt settle, far-tier step_track simplex skip) and verified clips/04c-post-halt-tuned.mp4.
