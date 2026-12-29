---
date: 2026-12-30
read_if:
  - you add a Beside.in_range broadphase query or project world coordinates into an agent's local frame
refs:
  - core/battle/sim.pmr#is_cramped
  - core/battle/sim.pmr#Point.unit_face
  - .work/learnings/L-SAG26UYNULBIZRSI-performance-our-design-a-cheaper-contact-bound-mus.md
---

# L-SWIZWBQAWA6KV6VB Beside.in_range broadphase needs rounding slack and normalized facing

## Observation
A geometric broadphase using `Beside.in_range` can silently drop a corner neighbor when the raw reach lands on an exact multiple of `cell_size` across an IEEE-754 non-Sterbenz coordinate difference, or when an agent's stored facing vector read from world/save state is non-unit (`core/save/battle.pmr` admits arbitrary finite vectors), shrinking the local projection below the unit-length search radius.

## Why it matters
Following `L-SAG26UYNULBIZRSI`, any exact grid prefilter must prove soundness over the full domain rather than rely on battle digests. Adding coordinate-scaled rounding slack before calling `Beside.in_range` and normalizing stored facing vectors with a safe finite fallback keeps `is_cramped` and future contact prefilters free of false negatives on wide fields and non-unit saved states. This stops applying only if world/save loaders enforce unit facings everywhere and grid indexing uses exact widened cell margins internally.
