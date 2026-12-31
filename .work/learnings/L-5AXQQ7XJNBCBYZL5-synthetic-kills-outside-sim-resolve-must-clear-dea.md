---
date: 2026-12-28
read_if:
  - you kill agents synthetically in a bench, test, or save-resume harness outside sim::resolve
  - a resumed save fails with Corrupt fallen agent carries active combat or brain state
refs:
  - bench/save-resume/main.pmr#strike_down
  - core/battle/world.pmr#clear_dead_combat
  - core/battle/world.pmr#cancel_ai_cocks_on
---

# L-5AXQQ7XJNBCBYZL5 Synthetic kills outside sim::resolve must clear dead combat state and AI cocks before saving

## Observation
Setting an agent's health to zero directly in a harness outside combat resolution leaves active guard, wind, and dependent AI cock state on the fallen agent whenever no natural combat kill sweeps dead state before a save, causing save reload to reject the save as corrupt.

## Why it matters
Any harness or test that forces agent deaths before a save must route them through dead-combat cleanup and dependent AI-cock cancellation (as `bench/save-resume/main.pmr#strike_down` does) rather than zeroing health alone; otherwise early pre-clash saves fail reload with false corruption. Stops being true only if save encoding or tick resolution unconditionally sweeps all fallen agents regardless of whether combat caused a death that tick.
