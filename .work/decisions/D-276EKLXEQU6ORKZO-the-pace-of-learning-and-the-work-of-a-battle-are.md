---
status: accepted
date: 2026-12-31
read_if:
  - you change what practice is worth, or how fast skills grow
  - you change the highest score, or what a pack may set about learning
refs:
  - core/campaign_world/growth.pmr#raise_skill
  - core/battle/skills.pmr#SCORE_MOST
---

# D-276EKLXEQU6ORKZO The pace of learning and the work of a battle are bounded, so that no game comes to a score its own save refuses

## Context
Skills have no highest score (D-NI7THLLXTDZ7TRCR), but a save, a row to the client and a battle each refuse one past a guard, since a number from outside must not be trusted. A rule that raises scores for ever comes to that guard some day, and the game would then write a save that it refuses to read.

## Decision
The loader bounds how fast a pack may let people learn, and the code bounds what one battle may count as practice. Both are chosen so that ten thousand battles at the most of each end below the guard with room. Whoever reckons the work of a battle stops at the bound; the rule itself takes no more.

## Why
A ceiling in the rule would be the cap that the design does without. Accepting any score from outside would give up the guard. Lifting the guard alone moves the day and does not remove it, because one battle could count without end. The bound on a battle has to be a rule of reckoning and not a silent cut in the function that raises a score, or practice would vanish unseen.

## Consequences
A pack that wants faster learning than the bounds allow, or a kind of practice that is worth more, needs the guard and the bounds looked at together, with the test of many battles.
