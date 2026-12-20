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
Await owner confirmation on Round 2 dert review sheet (`building-grammar-r2.ask.json`: reworked command `pavilion`, cool daylight leaded glass with tavern-only hearth glow, and merge cleanup scope for the 3 unchosen A/B-only prototypes), then record the `dev-proc` decision and finalize/merge.

## Evidence
- `62a9aee`: Engine & shader support for `Plaster`/`Timber`/`Thatch`/`Shingle`/`Masonry`/`Window`/`Ember` surfaces, `emissive` output before fog, `BODIES_MOST = 128`, `BLOCKS_MOST = 80`, optional `roll_deg` with `test_roll_deg_orthonormal_pose`.
- Round 1 owner answers (`building-grammar.ask.json`, 5/5): `pitched-regional` (38° lowland / 50° steep northern), `tiered-scale` (compact ~1.9 m homes + generous 2.3–2.9 m halls/gates), `spectrum-works` (with request to rework the old stepped-box `pavilion` tent in War Camp), `rich-cool-daylight` (rich half-timbering + cool dark leaded glass in daylight, warm glow reserved for taverns/dusk), `materials-solid` (all 7 architectural surfaces accepted as-is).
- Round 2 polish: reworked `pavilion` across all scenarios into a ridged heraldic command pavilion (alternating `tent_a`/`tent_b` pitched roof gores, continuous valance + gold hem, flush diagonal gable borders, wrap-around mud skirt, open parted doorway with dark recess, 6 taut hemp guy-ropes & stakes, brass ridge finials, flying pennant; LOD0=79, LOD1=9, LOD2=3), added 4 taut guy-ropes to `camp_tent` (LOD0=26), and switched cottages, townhouses, `town_hall`, and `stone_gatehouse` to cool dark `window_glass` while reserving `window_warm` for `hamlet_longhouse` (rural tavern).
- `mise run check`: 33 core tests + 8 client tests passed (0 failed), `pomar fmt --check`, `reuse lint`, `shellcheck`, and `dp check` all green.
- Visual GPU inspection (RTX 3080 Ti, `gritty_lowfi`, 1600×900): all 11 `building_grammar` shots (including dedicated 3/4 Command Pavilion close-up at 40 s) plus `cloth_and_folk` (verifying East blue-and-cream pavilion) verified spotless.
- Benchmarks (RTX 3080 Ti, 1920×1080, 4× MSAA, `gritty_lowfi`, tiered):
  - `building_grammar` (103 agents, 20 building kinds + reworked `pavilion`): frame 1.18 / 2.52 ms p50/p99 (851 / 396 fps), GPU 0.79 / 2.44 ms, peak 2,426 blocks.
  - `render_bench` (5,000 soldiers): frame 0.66 / 1.54 ms p50/p99 (whole-army 0.56 / 1.00 ms), GPU 0.74 / 1.18 ms — zero regression.

## Harvest
- [ ] decision: Record approved building grammar (`pitched-regional` roofs, `tiered-scale` story/door heights, `rich-cool-daylight` framing & leaded glass with hearth-only warm glow, 5-tier settlement spectrum, and reworked command `pavilion`) once Round 2 confirmation lands.
- [ ] learning: Flush diagonal verge-rafter trim beams paired with roof-tucked midpoint gable infill slices eliminate rigid-block stair-step notches cleanly without non-box geometry.
- [ ] learning: Always pivot rotated building parts around their own centre (or explicit hinge pivot) rather than `[0, 0, 0]`, or off-origin rotations orbit parts out of walls.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Added architectural surfaces (plaster, timber, thatch, shingle, masonry, window, ember) and optional Z-axis roll_deg with orthonormal pose test.
- 2026-12-20 Built 20 medieval settlement-spectrum building prototypes (camp, raider lair, hamlet, market town, fortification + roof/scale A/B pads), refined thatch/window shaders and gable geometry across two visual inspection rounds, verified `mise run check` (41 tests) and `building_grammar`/`render_bench` benchmarks.
- 2026-12-20 Applied Round 1 owner calls: reworked `pavilion` into a ridged striped command tent with guy-ropes & parted entrance, added `camp_tent` guy-ropes, switched default daylight windows to cool dark `window_glass` (reserving `window_warm` for `hamlet_longhouse` tavern), verified across `building_grammar` & `cloth_and_folk`, and published Round 2 confirmation sheet.
