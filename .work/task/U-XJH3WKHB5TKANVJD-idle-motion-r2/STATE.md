---
phase: execute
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
- All build outputs stay under `$HAS_BUILD`; temporary capture frames stay under `/scratch/agent2/horse-and-sword/idle-motion-r2-frames/` and are cleaned up after MP4 verification.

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
Run 5,000-agent `render_bench` benchmarks on `gpc21` (off/wind/tier-0/tier-1/full-detail) with horse idle stacked on soldier idle, record exact measurements, and publish an independently audited dert review sheet.

## Evidence
- Horse + seated-rider + camp-cloth CPU idle engine landed with strict profile-family validation (`client/bodies.pmr`, `client/idle.pmr`, `client/pose.pmr`, `content/render/idle.json`, `content/render/bodies.json`): `mise run check` passed (39 core + 46 client tests, including grounded hoof + saddle-lock rearing kinematics).
- Synchronized 2D+t wind uniforms (`env_wind`, `env_gust`, `env_cloth`) wired into `SHADOW_VERT` and `BLOCK_VERT` (`client/shaders.pmr`, `client/render.pmr`) plus `--wind-scale` and `--idle-rear-scale` CLI flags (`client/main.pmr`); `build:client-release` compiled and rendered cleanly offscreen on NVIDIA RTX 3080 Ti.
- Added locked-camera study scenarios (`idle_horses_closeup`, `idle_cavalry_line`, `idle_horses_halt`, `idle_env_rustling`) to `content/render/{scenarios,cameras}/` and `client/scenario_test.pmr`, tuned `horse_settle` for battle-distance readability, and rendered + frame-verified all 7 30 fps H.264 MP4 study clips in `/opt/coding/share/horse-and-sword/idle-motion-r2/clips/` (raw PNG captures deleted).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 implemented content-driven horse, seated-rider, and camp-cloth idle motion with saddle-carry coupling and grounding tests (85/85 tests green)
- 2026-12-21 wired content-driven 2D+t wind uniforms into SHADOW_VERT and BLOCK_VERT + CLI overrides (--wind-scale, --idle-rear-scale), verified on RTX 3080 Ti
- 2026-12-21 added 4 Round 2 study scenarios + cameras, tuned horse_settle amplitude, and rendered + visually verified all 7 30 fps H.264 MP4 clips
