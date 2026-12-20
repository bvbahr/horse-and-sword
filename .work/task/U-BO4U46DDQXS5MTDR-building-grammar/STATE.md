---
phase: finalize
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
Close `U-BO4U46DDQXS5MTDR`, commit the harvested decision and learnings, update the visual notebook to **Chosen**, and open the PR to `main`.

## Evidence
- `62a9aee`: Engine & shader support for `Plaster`/`Timber`/`Thatch`/`Shingle`/`Masonry`/`Window`/`Ember` surfaces, `emissive` output before fog, `BODIES_MOST = 128`, `BLOCKS_MOST = 80`, optional `roll_deg` with `test_roll_deg_orthonormal_pose`.
- Round 1 owner answers (`building-grammar.ask.json`, 5/5): `pitched-regional` (38° lowland / 50° steep northern), `tiered-scale` (compact ~1.9 m homes + generous 2.3–2.9 m halls/gates), `spectrum-works` (with request to rework the old stepped-box `pavilion` tent in War Camp), `rich-cool-daylight` (rich half-timbering + cool dark leaded glass in daylight, warm glow reserved for taverns/dusk), `materials-solid` (all 7 architectural surfaces accepted as-is).
- Round 2 polish & owner sign-off (`building-grammar-r2.ask.json`, 3/3): `pavilion-passes` (reworked ridged striped command `pavilion` across all scenarios, LOD0=79, LOD1=9, LOD2=3, plus 4 taut guy-ropes on `camp_tent`), `windows-pass` (cool dark `window_glass` across cottages, townhouses, `town_hall`, and `stone_gatehouse`; `window_warm` reserved for rural tavern `hamlet_longhouse`), `prune-ab-and-merge` (prune the 3 unchosen A/B-only prototypes `cottage_stepped`, `townhouse_generous`, `townhouse_lean`).
- Pruned catalog (`content/render/bodies.json`: 50 bodies/kinds — 17 new medieval settlement-spectrum building kinds across 5 tiers + reworked `pavilion`), cleaned `building_grammar` showcase scenario & camera path (10 shots, including regional 38° vs 50° roof pitch pair and 3/4 command pavilion close-up), and verified `mise run check` (33 core + 8 client tests, `pomar fmt --check`, `reuse lint`, `shellcheck`, `dp check`) all green.
- Benchmarks (RTX 3080 Ti, 1920×1080, 4× MSAA, `gritty_lowfi`, tiered):
  - `building_grammar` (89 agents, 18 building kinds): frame 0.88 / 1.77 ms p50/p99 (1,141 / 564 fps), GPU 0.96 / 1.47 ms, peak 1,971 blocks.
  - `render_bench` (5,000 soldiers): frame 0.66 / 1.54 ms p50/p99 (whole-army 0.56 / 1.00 ms), GPU 0.74 / 1.18 ms — zero regression.

## Harvest
- [x] decision: Record approved building grammar (`pitched-regional` roofs, `tiered-scale` story/door heights, `rich-cool-daylight` framing & leaded glass with hearth-only warm glow, 5-tier settlement spectrum, and reworked command `pavilion`).
- [x] learning: Flush diagonal verge-rafter trim beams paired with roof-tucked midpoint gable infill slices eliminate rigid-block stair-step notches cleanly without non-box geometry.
- [x] learning: Always pivot rotated building parts around their own centre (or explicit hinge pivot) rather than `[0, 0, 0]`, or off-origin rotations orbit parts out of walls.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Added architectural surfaces (plaster, timber, thatch, shingle, masonry, window, ember) and optional Z-axis roll_deg with orthonormal pose test.
- 2026-12-20 Built 20 medieval settlement-spectrum building prototypes (camp, raider lair, hamlet, market town, fortification + roof/scale A/B pads), refined thatch/window shaders and gable geometry across two visual inspection rounds, verified `mise run check` (41 tests) and `building_grammar`/`render_bench` benchmarks.
- 2026-12-20 Applied Round 1 owner calls: reworked `pavilion` into a ridged striped command tent with guy-ropes & parted entrance, added `camp_tent` guy-ropes, switched default daylight windows to cool dark `window_glass` (reserving `window_warm` for `hamlet_longhouse` tavern), verified across `building_grammar` & `cloth_and_folk`, and published Round 2 confirmation sheet.
- 2026-12-20 phase execute → finalize
- 2026-12-20 Owner approved Round 2 (`pavilion-passes`, `windows-pass`, `prune-ab-and-merge`); pruned unchosen A/B-only prototypes (`cottage_stepped`, `townhouse_generous`, `townhouse_lean`), verified 41/41 tests and `building_grammar` benchmark (0.88 / 1.77 ms p50/p99).
