---
date: 2026-12-31
read_if:
  - you keep a value ready that is worked out from skills, companions or a party's make-up
  - you add a way for a skill to change in play
refs:
  - core/campaign_world/growth.pmr#raise_skill
  - core/campaign_world/growth_test.pmr
  - core/campaign_world/indexes.pmr#rebuild_most_scouting
---

# L-O4NIMUVQSWNII557 What the world keeps ready from a skill must be renewed by the function that raises it, since loading a save hides the difference

## Observation
A party's power and sight and the highest Scouting of all are worked out once and kept. They were true only while nobody learned anything. Loading a save works them out again, so a test that saves, loads and looks at the result finds them right, while the running game goes on with the old ones.

## Why it matters
Host and a resumed game then differ, and nothing says so. A test has to raise the skill in a running world and compare what is kept with what a fresh reckoning gives, as `growth_test.pmr` does.
