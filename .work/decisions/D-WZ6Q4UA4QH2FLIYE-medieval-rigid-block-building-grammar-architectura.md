---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are adding or revising medieval buildings, tents, fortifications, architectural surface shaders, regional architecture variants, or block pose rotations
refs:
  - content/render/bodies.json
  - content/render/sides.json
  - client/bodies.pmr
  - client/pose.pmr
  - client/shaders.pmr
  - client/stage.pmr
---

# D-WZ6Q4UA4QH2FLIYE Medieval rigid-block building grammar, architectural surfaces, and five-tier settlement spectrum

## Context
Two owner review rounds on branch building-grammar (building-grammar and building-grammar-r2 on the dert shelf) explored how rigid-block architecture in gritty_lowfi (D-2LJ2I6WHLDORPTKO, D-ZH3RZGOSY5JDPI3L, D-RKB3FDOC64LEBHNY) should cover the full grounded medieval settlement spectrum beside 1.8 m folk and mounted cavalry without looking like castles only or voxel blocks.

## Decision
Adopt pitched rigid-block slab roofs with regional pitch variation (38 deg lowland cottages and townhouses, 50 deg steep northern cottages with crossed gable finials), optional Z-axis roll_deg block rotation (fast-pathed when unrolled), and seven dedicated architectural surfaces (Plaster, Timber, Thatch, Shingle, Masonry, Window, Ember) alongside pre-fog emissive shading, expanded bodies::BODIES_MOST and bodies::BLOCKS_MOST caps, and per-roster instance buffer sizing in stage::show so high-block buildings never inflate memory for soldier-only battles.

Use tiered human scale across buildings: compact domestic proportions (~1.9 m doorways, ~2.4-2.6 m stories) for cottages and townhouses, and generous civic and military clearances (2.0-3.1 m doors, halls, and gate arches) for command pavilions, taverns, town halls, and gatehouses. Keep rich half-timbering (corner braces, jetty corbels, shutters, framing timbers) with cool dark leaded glass (window_glass) by default in daylight, reserving warm hearth glow (window_warm) for hearth-heavy landmarks such as taverns or future dusk and night states. Maintain a five-tier medieval settlement spectrum (war/travelling camp with ridged striped command pavilions and guy-roped A-frame tents, raider lair, rural hamlet, market town, and timber/stone fortifications).

## Why
The owner approved all five architectural dimensions in Round 1 and confirmed the reworked ridged command pavilion, cool dark daylight leaded glass, and pruning of unchosen A/B-only prototypes (cottage_stepped, townhouse_generous, townhouse_lean) in Round 2. Pitched slabs with flush diagonal verge rafters read unmistakably as medieval thatch, oak shingle, slate, and taut canvas while per-roster block bounds keep 100k-agent battle allocations inside the setup arena and 5,000-soldier render_bench frame times unregressed.

## Consequences
Future cultural and regional building studies (such as tribal/barbaric, Mediterranean, and Middle Eastern settlements) inherit this rigid-block pitch, roll_deg, architectural surface, and tiered-scale foundation in content (bodies.json and sides.json). Any new colour keys added to sides.json must be used by at least one active block in bodies.json, and architectural surfaces (Plaster through Ember) skip soldier boot-mud splatter automatically without suppressing mud splatter on future character or mount surfaces.
