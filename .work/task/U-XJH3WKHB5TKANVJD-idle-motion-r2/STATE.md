---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Content-driven horse idle motion (head nods, neck/ear/tail flicks, pawing/stomping, rare restless weight shifts and rearing cues) works on mount bodies with grounded hooves and strict validation.
  - Environmental rustling (subtle travelling wind on banners, foliage/trees, and camp cloth) complements the shared 2D+t wind field without shimmering or breaking the 5,000-agent 60 fps render budget.
  - Looping 30 fps dert review clips and 5,000-agent render_bench measurements (with horse idle stacked on soldier idle) are audited and reviewed by the owner.
---

# task/idle-motion-r2

## Purpose
Extend Round 1's Hybrid Sparse + Simplex idle motion system (D-FWWZRFA3A4RE5KW7) to warhorses with saddle-locked mounted riders and to wind-coupled environmental foliage, banners, standards, and camp cloth, backed by 30 fps dert study clips and 5,000-agent benchmarks.

## Scope
In:
- Content-driven horse idle profiles and seated-rider idle profiles in `content/render/idle.json`, `client/bodies.pmr`, `client/idle.pmr`, `client/pose.pmr`, and `content/render/bodies.json` (barrel breathing, neck/head nods, independent ear flicks, tail swishes, grounded foreleg pawing/stomping, hind resting weight shifts, rare grounded rearing with saddle-carry rider coupling, and post-halt horse+rider settle).
- Content-driven environmental wind/rustling parameters in `content/render/idle.json` wired into `client/render.pmr`, `client/shaders.pmr` (synchronized `SHADOW_VERT` + `BLOCK_VERT`), `client/main.pmr`, and hanging camp cloth flaps (tents, pavilions, lean-to awnings) moving in the same 2D+t wind direction.
- Locked-camera study scenarios, grounding & kinematic unit tests, 30 fps looping H.264 MP4 clips, 5,000-agent `render_bench` measurements, and an independently audited dert review sheet under `idle-motion-r2/`.
Out:
- Modifying `content/render/poses.json` or `client/telegraph.pmr` (active sibling tasks on `main`).
- Changing Round 1 soldier idle parameters or simulation gameplay state.

## Context & constraints
- Follows `D-FWWZRFA3A4RE5KW7` (Hybrid Sparse + Simplex at `1.0x`, `max_tier=1`), `L-L2VHVQYJHXXB5LYR` (fast-exit slots before simplex + skip tier-1 lower-body math), `D-72I46HZRUHYPB4CC` (chunky-under-jaw warhorse geometry), and `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms; zero silent fallbacks).
- All build outputs stay under `$HAS_BUILD`; temporary capture frames stay under `gpc21:/scratch/agent2/horse-and-sword/idle-motion-r2-frames/` and are cleaned up after MP4 verification.

### Origin
Promoted from backlog: B-47TAIWD4MBYPQKVL Idle motion Round 2: horses and environmental cloth/foliage rustling

### Why
Round 1 (U-J3RZPXZU2H7HKHGB) delivered soldier and formation idle motion and deferred mount and environmental idle layers so each merge stays small and verifiable (owner call round1-sequencing = merge-then-round2).

### Done-when
- Content-driven horse idle motion (head nods, neck/ear/tail flicks, pawing/stomping, rare restless weight shifts and rearing cues) works on mount bodies with grounded hooves and strict validation.
- Environmental rustling (subtle travelling wind on banners, foliage/trees, and camp cloth) complements the shared 2D+t wind field without shimmering or breaking the 5,000-agent 60 fps render budget.
- Looping 30 fps dert review clips and 5,000-agent render_bench measurements (with horse idle stacked on soldier idle) are audited and reviewed by the owner.

### Notes
Origin: idle-motion/idle-motion.ask.json (round1-sequencing = merge-then-round2, U-J3RZPXZU2H7HKHGB).


## Next
Harvested `D-ORGCN2ZFPWKCNTHR`, `L-Q6YLI5KWYQJF77DR`, and `B-G77JELBPD5FO6JU7`; closing `U-XJH3WKHB5TKANVJD` and merging `idle-motion-r2` to `main`.

## Evidence
- Horse + seated-rider + camp-cloth CPU idle engine landed with strict profile-family validation (`client/bodies.pmr`, `client/idle.pmr`, `client/pose.pmr`, `content/render/idle.json`, `content/render/bodies.json`): `mise run check` passed (39 core + 46 client tests, including tightened lowest-rotated-corner hind-hoof + saddle-lock rearing kinematics).
- Hoisted `idle_frames` out of the per-body posing loop with a `u32` `idle_mask` bitmask, outlined `apply_human_idle` / `apply_horse_idle` / `apply_cloth_idle` so `pose()` stays compact (`17.9 KB`, matching `main`), split the plain-part hot loop, gated `sample_wind_gust` on non-zero wind weights while fixing double `environment.scale` on horse tails (`client/pose.pmr`, `client/idle.pmr`), and moved wind direction normalization and gust-sharpness shaping out of `SHADOW_VERT`/`BLOCK_VERT` onto CPU uniforms (`client/render.pmr`, `client/shaders.pmr`).
- Synchronized 2D+t wind uniforms (`env_wind`, `env_gust`, `env_cloth`) wired into `SHADOW_VERT` and `BLOCK_VERT` (`client/shaders.pmr`, `client/render.pmr`) plus `--wind-scale` and `--idle-rear-scale` CLI flags (`client/main.pmr`); `build:client-release` compiled and rendered cleanly offscreen on NVIDIA RTX 3080 Ti.
- Added locked-camera study scenarios (`idle_horses_closeup`, `idle_cavalry_line`, `idle_horses_halt`, `idle_env_rustling`) to `content/render/{scenarios,cameras}/` and `client/scenario_test.pmr`, ordered scenic `folk` props before cavalry in `idle_cavalry_line.json` so one default-1.0x rear (`agent 21`) fires naturally at `t = 0.26..2.63 s` inside un-sliced `0..10 s`, tuned `horse_settle`, and rendered + visually verified all 7 30 fps H.264 MP4 clips under `gpc21:/opt/coding/share/horse-and-sword/idle-motion-r2/clips/`.
- 3-repeat interleaved headless benchmarks on `gpc21` (RTX 3080 Ti, 1920x1080 4x MSAA, `gritty_lowfi`, zero culling, commit `5f1f464` vs paired `main` `4947375`; raw log `gpc21:/opt/coding/share/horse-and-sword/idle-motion-r2/bench-gpc21.txt`, medians p50 / p99):
  - `render_bench` (4,000 foot + 1,000 cavalry): `main` default `0.75 / 3.17 ms` (1341 / 315 fps); R2 default `hybrid max_tier=1 + wind` `1.06 / 4.42 ms` (939 / 226 fps); R2 `--detail full` (all 5,000 agents / 116k blocks Tier 0) `6.55 / 9.93 ms` (153 / 101 fps).
  - `gfx_bench_5k` (3,400 foot + 200 bannermen + 1,000 cavalry + 300 folk + 56 trees + 16 camp pavilions): R2 wind-only `2.28 / 3.69 ms` (439 / 271 fps, ~0.00 ms GPU delta vs wind 0.0x `2.35 / 3.67 ms`); R2 full Round 1 + Round 2 default stack `2.54 / 4.64 ms` (394 / 216 fps across all 3 repeats).
- Independent audit (`gpc21:/opt/coding/share/horse-and-sword/idle-motion-r2/reviews/idle-motion-r2.md`) returned **Approve** (`dert digest` `9c55ce4f3099f2fb`); `dert check` reported `sound` with zero warnings on `gpc21:/opt/coding/share/horse-and-sword/idle-motion-r2/idle-motion-r2.ask.json`.
- Applied all 7 owner answers from `idle-motion-r2.answers.jsonl`: disabled passive standing rearing (`warhorse.rear_prob = 0.0`, keeping event-ready rearing kinematics intact), gave `horse_settle` dedicated deceleration timing (`halt_speed_mps = 1.08`, `move_speed_mps = 1.30`, `duration_s = 1.22`, `delay_max_s = 0.30` via `step_track_horse` and mounted saddle `gait` carry so settle engages ~150 ms earlier during trot braking without changing foot `settle`), softened all `horse_settle` amplitudes and mounted rider `settle_scale` by ~15%, visually verified tuned clip `gpc21:/opt/coding/share/horse-and-sword/idle-motion-r2/clips/03b-horses-halt-tuned.mp4`, merged `origin/main` (`9a4c325`), and verified `mise run check` (86/86 tests green) and `mise run build:client-release`.

## Harvest
- [x] decision: D-ORGCN2ZFPWKCNTHR — Warhorse, seated-rider, and environmental wind idle motion extend Hybrid Sparse + Simplex at 1.0x with event-only rearing
- [x] learning: L-Q6YLI5KWYQJF77DR — Outline per-family idle joint builders and precompute shader wind uniforms to keep pose() stack compact and GPU wind overhead near zero
- [x] backlog: B-G77JELBPD5FO6JU7 — Event-triggered warhorse rearing for player emote cue and involuntary rear when stopped by braced spears

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 implemented content-driven horse, seated-rider, and camp-cloth idle motion with saddle-carry coupling and grounding tests (85/85 tests green)
- 2026-12-21 wired content-driven 2D+t wind uniforms into SHADOW_VERT and BLOCK_VERT + CLI overrides (--wind-scale, --idle-rear-scale), verified on RTX 3080 Ti
- 2026-12-21 added 4 Round 2 study scenarios + cameras, tuned horse_settle amplitude, and rendered + visually verified all 7 30 fps H.264 MP4 clips
- 2026-12-21 ran pre-warmed 5,000-agent render_bench suite on gpc21 (default hybrid max_tier=1 + wind: 727 / 199 fps p50/p99; full detail 5k: 122 / 98 fps; GPU wind delta 0.00 ms)
- 2026-12-21 addressed independent audit findings: hoisted pose.pmr idle_frames with u32 idle_mask (zero dead stack copies), scaled sample_wind_gust by environment.scale, tightened rotated hoof-corner test, and updated idle_cavalry_line for natural 0..10s single rear
- 2026-12-21 outlined apply_*_idle helpers and split plain-part hot loop in client/pose.pmr (shrinking p_pose_pose from 25.9 KB / 15.3 KB stack back to 17.9 KB / 8.0 KB stack matching main), gated sample_wind_gust and fixed double environment.scale on horse tails, and simplified wind shader uniforms to eliminate vertex pow()/length() overhead
- 2026-12-21 re-rendered cavalry (02-*) and env wind (04-*) clips on 5f1f464, verified center front-rank default-1.0x rear (t=0.3..2.6s) and uniform 0.0x wind freeze, and recorded 3-repeat interleaved render_bench + gfx_bench_5k + paired main (4947375) benchmarks in bench-gpc21.txt
- 2026-12-21 passed independent re-audit (Approve, digest 9c55ce4f3099f2fb, dert check sound with zero warnings); published dert review sheet and pushed branch + shelf
- 2026-12-21 applied owner review answers: disabled standing rear_prob (0.0), added dedicated horse_settle deceleration timing (~150 ms earlier via step_track_horse + saddle gait carry) and softened horse/rider halt settle amplitudes by 15% (85/85 tests green)
- 2026-12-21 visually verified tuned cavalry post-halt clip (03b-horses-halt-tuned.mp4), merged origin/main (9a4c325), and passed full mise run check (86/86 tests) + client-release build
- 2026-12-21 phase execute → finalize; harvested D-ORGCN2ZFPWKCNTHR, L-Q6YLI5KWYQJF77DR, and B-G77JELBPD5FO6JU7
- 2026-12-21 phase execute → finalize
