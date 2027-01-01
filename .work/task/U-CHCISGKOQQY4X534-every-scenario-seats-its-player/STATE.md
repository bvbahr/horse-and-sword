---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - The scenario starts, with the player in the west-echelon
  - A test reads every file in content/render/scenarios with the battle it names, and fails when a seat is not there
  - mise run check passes on the merged code, and an independent review leaves nothing at medium or above
---

# task/every-scenario-seats-its-player

## Purpose
Every scenario in the game's content starts, and one whose player is seated where there is no man is found by a test and not by somebody who wants to play it.

`army_center_breakthrough` ends at its start with "battle.seat.member must be from 0.0 to 149.0": d341a8ea made its west-echelon 150 men where it was 160, and content/render/scenarios/army_center_breakthrough.json still seats the player as number 159. Of all the scenarios in content it was the only such one on 2026-12-31, and no test starts them.

## Scope
In: the player's seat in that scenario, and a test over every file of content/render/scenarios with the battle it names.
Out: how that battle is fought, its men and its numbers; playing each scenario in a test.

## Context & constraints
- The seat is in the west-echelon, in the man who stood where number 159 did as nearly as the 150 allow: a scenario to be looked at, whose view follows that man.
- The test reads scenarios by the product's own loader, so what it lets through is what the game starts.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
The coder builds both on the branch `every-scenario-seats-its-player`.

## Evidence

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
