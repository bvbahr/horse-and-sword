---
created: 2026-12-24
---

# B-553ORL46FD3FI3UG Army commander Slice 2: frozen dynamic reserve cohort, RefusedFlank, and opening variety

## Why
Slice 1 of slice/s-army-commander intentionally deferred dynamic mid-battle reserve creation, delayed-wing RefusedFlank repositioning, and optional seeded opening variety per the Astra 6.3 architectural review so the core PlanIntent boundary and three plan families could ship cleanly first.

## Done-when
- Initial dynamic reserve allocation (frozen cohort) lets armies without authored reserve groups still hold back a deliberate operational reserve when their persona calls for it
- Refused-Flank repositioning and massed Center-Breakthrough echelon options extend operational plan families cleanly through PlanIntent
- Optional deterministic seeded plan variety (non-argmax) gives replays variety without breaking bit-identical determinism

## Notes
Harvested at finalize of slice/s-army-commander (U-IX3BEL3I5IEH7PXV, merged in PR #9 at 5da4cb4). Lower priority than Fluid Formations (B-O67ENFMRSE4R4ODY), heading-oscillation fix (B-LYGJ6CQ735NQJDZE), and Layer 1 individual soldier brains (B-BRJRCT7LUADWGP3N).
