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
Capture 30 fps looping MP4 clips for all four study scenarios, verify them visually, and benchmark 5,000-agent `render_bench` (`off`, `max_tier=0`, `max_tier=1`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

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
- 2026-12-20 Implemented content-driven idle motion engine (client/idle.pmr, content/render/idle.json), hierarchical idle posing in client/pose.pmr, clip frame numbering in client/stage.pmr, and idle part tags on soldier bodies; mise run check passed (39 core + 24 client tests).
- 2026-12-20 Added and visually framed four locked-camera study scenarios (idle_company, idle_closeup, idle_halt, idle_discipline) with full scenario test coverage.
