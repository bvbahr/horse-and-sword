---
created: 2026-12-24
---

# B-O67ENFMRSE4R4ODY Fluid formations: reshaping, lateral shift, gap compaction, and full-contact wrap

## Why
Formations currently behave too rigidly (owner feedback, 2026-12-24):
1. Moving a formation keeps fixed dimensions instead of allowing frontage/depth to reshape as part of an order.
2. Small lateral ("sideways") shifts currently force a full-formation wheel and forward march instead of letting soldiers turn in place and sidestep/march sideways together.
3. As a formation suffers casualties, soldiers only close up within their own files rather than packing laterally/across the block to close gaps.
4. Partial/corner melee contact leaves most of the formation idle (e.g., 5 of 50 fighting while the rest stand about) instead of spurring the whole formation to flow into contact (Rome: Total War style).

## Done-when
- Move orders can reshape a formation's frontage/depth dimensions cleanly (both for player orders and AI orders)
- Short lateral moves let individual soldiers turn in place and shift the formation sideways without an unnecessary full-formation pivot-and-march
- Reduced formations pack/compact soldiers to close gaps across ranks and files rather than holding hollow footprints
- Partial contact spurs the full formation to advance/wrap into melee contact so idle rear/flank soldiers join the fight rather than standing idle
- Determinism (1t == 4t), Save/Resume compatibility, and battle sim tick budgets remain intact

## Notes
- Queued by the owner (2026-12-24) as the next piece of work after the inflight `slice/s-army-commander` (`U-IX3BEL3I5IEH7PXV`) lands.
- Touches Layer 2 formation geometry, marching, slot compaction, and melee engagement steering (`core/battle/march.pmr`, `core/battle/steer.pmr`, `core/battle/company.pmr`, order/UI drag or width controls).
- Natural synergy with `B-ANLBFXKR73JX2DYI` (terminology alignment to Formation) and `B-BWYM6DQX2K57FOVC` (less uniform formation spacing for rabble).
- Done on the branch fluid-formations, which waits for the owner as pull request 11. Its save has version 18, and so has main's since 8d269f7, for another layout: whoever merges raises it to 19, or a save of the one is misread by the other. Git sees no conflict there.
