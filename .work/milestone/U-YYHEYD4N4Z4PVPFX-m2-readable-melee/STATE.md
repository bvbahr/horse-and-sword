---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - The art branch's look (gritty_lowfi, D-ZH3RZGOSY5JDPI3L) is the game's renderer, with the avatar mark, order marks and controls card drawn in it; the render gate holds on gpc21 and the 1,000-agent bench on turd1
  - Each formation carries a banner of its own, and avatars look different from soldiers and from each other
  - The mouse looks freely in battle, in first person and third person, and orders to the ground under the cursor work in both
  - Melee is chop and thrust, aimed by looking up or down, with a 300 ms wind-up and a guard that drops when let go; soldiers read the guard they face by a chance; wind-ups, blows and guards read from the bodies, replacing the bars and plates
  - 'M0''s and M1''s gates hold: sim, render, serve without late ticks, save and resume'
  - 'Feel (owner): after a LAN playtest, the owner can read and stop blows aimed at them, and calls melee acceptable or says what to change'
---

# milestone/m2-readable-melee

## Purpose
Melee a player can read and answer: blows shown on the fighters' bodies in the chosen art (gritty_lowfi), aimed by where the player looks, as the owner asked after M1's playtest

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 owner added s-gore (step 5b) after s-chop-thrust: full graphic violence with a total-off switch (D-PVTOV3P2MKUUD6FJ)
