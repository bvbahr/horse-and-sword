---
date: 2026-12-28
read_if:
  - you edit world::retune or live-reloadable unit fields
  - you add save-validation invariants on mounted or combat state
refs:
  - core/battle/world.pmr#retune
  - core/battle/world.pmr#clear_charge
  - core/save/battle.pmr#get_world_with_cancellations
---

# L-BFHCXQZ3IBDTTAUN Live retune must clear derived mounted state to match save validation

## Observation
Live content reload can change whether a unit is mounted while a battle is running, leaving active mounted charge or halt timers on an unmounted agent unless `world::retune` clears the same derived state that `world::arm` clears.

## Why it matters
Save restoration under `SameContent` enforces structural invariants on every live agent; if `retune` skips cleanup that `arm` performs, a battle reloaded mid-tick can save valid-looking runtime state that later fails to restore. This stays relevant as long as live content reload can change unit capabilities between ticks.
