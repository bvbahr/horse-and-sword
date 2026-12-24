---
created: 2026-12-24
---

# B-LYGJ6CQ735NQJDZE Prevent AI formation heading oscillation between two nearby enemy formations

## Why
Owner observed a computer-controlled formation stuck oscillating its heading roughly 20 degrees left then 20 degrees right without committing, as if torn between engaging two separate nearby enemy formations (drop `20261224-001541-5ddaf594`, 2026-12-24).

## Done-when
- Reproduced the dual-threat heading oscillation in a deterministic unit/integration test in `core/battle`
- Identified whether the oscillation originates in Layer 2 threat facing/wheeling (`core/battle/company.pmr`), Layer 3 target selection/retargeting (`core/battle/ai.pmr`), or their interaction
- Added target/facing hysteresis or decisive commitment so an AI formation commits cleanly instead of oscillating left/right
- Determinism (1t == 4t) and existing battle/tactical/commander tests continue to pass

## Notes
- Queued by the owner (2026-12-24) via dert drop `gpc21:/home/agent2/.local/state/dert/drop/20261224-001541-5ddaf594/image.png`.
- Archived screenshot on dert shelf: `http://10.11.1.21:8766/_/s/vp2p7nv4f2` (`backlog/formation-heading-oscillation.png`).
- Screenshot shows a red spearman formation beside red cavalry facing two adjacent active melee clashes (southwest and northwest) plus enemy cavalry to the west.
- Not to be picked: mended on the branch fluid-formations (831ad52), which waits for the owner as pull request 11.
