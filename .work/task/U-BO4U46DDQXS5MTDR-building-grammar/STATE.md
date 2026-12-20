---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - Engine supports architectural surfaces (plaster, timber, thatch, shingle, masonry, window) and optional Z-axis roll_deg without regressing existing bodies or benchmarks
  - Settlement-spectrum building prototypes (camp, raider lair, hamlet, town, fortification) plus roof-grammar and scale A/B comparisons render cleanly beside 1.8 m folk and soldiers
  - mise run check passes with tests covering new surfaces, roll_deg, and building_grammar scenario
  - Owner review sheet published on dert shelf and visual notebook updated to Studying
---

# task/building-grammar

## Purpose
Explore medieval building grammar, architectural materials, roof/eave geometry, and human-scale readability in gritty_lowfi across the full medieval settlement spectrum (camps, raider lairs, rural hamlets, market towns, and fortifications).

## Scope
In: Architectural surface shaders (`plaster`, `timber`, `thatch`, `shingle`, `masonry`, `window`, `ember`), optional Z-axis `roll_deg` pose rotation, architectural colour palette in `sides.json`, 20 medieval settlement-spectrum rigid-block building prototypes (war camp, raider lair, rural hamlet, market town, fortification) plus roof-grammar and human-scale A/B studies in `bodies.json`, `building_grammar` scenario & camera path, tests, benchmarks, and dert owner review sheet.
Out: Interior walk-in geometry, destructible buildings, procedural town layout generation, and changes to battle simulation or main-branch M2 work.

## Context & constraints
- Rigid-block aesthetic (D-2LJ2I6WHLDORPTKO), `gritty_lowfi` battle art direction (D-ZH3RZGOSY5JDPI3L), grounded historical medieval world with original names/look (D-RKB3FDOC64LEBHNY), and content-holds-values architecture (PILLARS.md).
- Keep 5,000-agent `render_bench` performance unregressed (`roll_sin == 0.0` fast path, `surface >= 18u` guard skipping soldier mud splatter).
- Never touch `/home/agent2/devel/horse-and-sword` (owned by parallel M2 session); all work runs in worktree `/scratch/agent2/horse-and-sword/building-grammar` on branch `building-grammar`.

## Next
Publish Round 1 owner review sheet (`building-grammar.ask.json`) and WebP renders on the dert shelf, move `Building grammar & scale` to **Studying** in the visual notebook, and await owner calls before refining or deciding on merge scope.

## Evidence
- `62a9aee`: Engine & shader support for `Plaster`/`Timber`/`Thatch`/`Shingle`/`Masonry`/`Window`/`Ember` surfaces, `emissive` output before fog, `BODIES_MOST = 128`, `BLOCKS_MOST = 80`, optional `roll_deg` with `test_roll_deg_orthonormal_pose`.
- `mise run check`: 33 core tests + 8 client tests passed (0 failed), `pomar fmt --check`, `reuse lint`, `shellcheck`, and `dp check` all green.
- Visual GPU inspection (RTX 3080 Ti, `gritty_lowfi`, 1600×900, 10 shots at 0–36 s): all 5 settlement tiers (camp, raider lair, hamlet, market town, fortification), Roof Grammar A/B/C, Human Scale & Framing A/B/C, material close-up, and commander overviews verified clean after Round 2 geometry/shader polish (seamless flush gable verge rafters, clean building spacing along the winding cart road, deepened thatch courses, balanced warm hearth-lit leaded windows).
- Benchmarks (RTX 3080 Ti, 1920×1080, 4× MSAA, `gritty_lowfi`, tiered):
  - `building_grammar` (102 agents, 20 building kinds): frame 1.13 / 3.65 ms p50/p99 (881 / 274 fps), GPU 1.02 / 1.48 ms, peak 2,324 blocks.
  - `render_bench` (5,000 soldiers): frame 0.94 / 4.72 ms p50/p99 (1,064 / 212 fps), whole-army 0.89 / 2.20 ms (1,120 / 455 fps), GPU 0.97 / 1.10 ms — zero regression.

## Harvest
- [ ] decision: Owner call on roof grammar (pitched 38° / steep northern 50° / stepped blocks / regional mix), human scale & story proportions, framing density, and warm window emissive policy.
- [ ] learning: Flush diagonal verge-rafter trim beams paired with roof-tucked midpoint gable infill slices eliminate rigid-block stair-step notches cleanly without non-box geometry.
- [ ] learning: Always pivot rotated building parts around their own centre (or explicit hinge pivot) rather than `[0, 0, 0]`, or off-origin rotations orbit parts out of walls.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Added architectural surfaces (plaster, timber, thatch, shingle, masonry, window, ember) and optional Z-axis roll_deg with orthonormal pose test.
- 2026-12-20 Built 20 medieval settlement-spectrum building prototypes (camp, raider lair, hamlet, market town, fortification + roof/scale A/B pads), refined thatch/window shaders and gable geometry across two visual inspection rounds, verified `mise run check` (41 tests) and `building_grammar`/`render_bench` benchmarks.
