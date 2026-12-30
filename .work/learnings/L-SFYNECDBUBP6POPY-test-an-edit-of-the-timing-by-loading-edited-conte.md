---
date: 2026-12-30
read_if:
  - you are testing what edited melee timing or poses do to a battle or a save
refs:
  - core/save/battle_test.pmr#test_a_blow_that_has_struck_strikes_nobody_again_under_a_shorter_strike
---

# L-SFYNECDBUBP6POPY Test an edit of the timing by loading edited content, not by patching a loaded world

## Observation
The poses of a strike are baked from the timing when the content is loaded. A test that patches the timing of a loaded world keeps the old poses, so it sweeps a strike no player could ever have, and can pass where an edited file would fail.

## Why it matters
A test of what an edit does writes an edited content folder and loads it, as the game would.
