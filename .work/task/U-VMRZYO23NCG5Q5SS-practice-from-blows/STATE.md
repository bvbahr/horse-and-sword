---
phase: execute
parent: U-QR225ZH2H6TNE3D3
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - 'A blow of a character''s own that takes health or is stopped by a guard is tallied for that person by weapon with its worth: the share it took, or would have taken, of a whole foe''s health, in two sums'
  - Felling one foe alone adds 1 with a quick weapon and with a slow one, and a hundred blows at one raised guard add 1 and no more; a blow at the air, at a fallen man, or from a soldier's body that the player took over adds nothing
  - The tally outlives a rejoin and a saved and resumed room, and stops while the seat is empty
  - After a live battle, also one the company withdrew from, the skill that the weapon belongs to has risen by the pack's foe_work and stopped_part, once and by no more than GROWTH_WORK_MOST of work, and says from how many blows and foes; a battle without such blows changes no score
  - The aftermath keeps what this battle taught to whom, and never what an earlier one did, through digest, save and row
  - The most blows a tally can hold go through save and row, and both refuse one more
  - Both packs, a refused pack for each new value out of its bounds, mise run check and run:campaign-smoke passed, and an independent review with nothing at medium or above
---

# task/practice-from-blows

## Purpose
A character gets better at a weapon's skill by the blows they strike in a battle, more by the better ones.

## Scope
In: step 4 of the slice's `PLAN.md`, as "Out of the battle" and "What a battle taught is kept with its aftermath" in its `DESIGN.md` describe it: the tally in the host's judge, `serve::BattleResult`, the pack's `foe_work` and `stopped_part`, the credit in `apply_combat_outcome`, the new counts of `GrowthCause.Battle`, the list in `PendingAftermath`, digest, save and rows.
Out: practice for each kind of weapon and ranks (step 5), Scouting (step 6), drawing any of it (step 7), and the right size of `foe_work`, which step 8 measures. Until then `foe_work` 1.0 and `stopped_part` 0.25 in both packs.

## Context & constraints
- `raise_skill` in `core/campaign_world/growth.pmr` is the only thing that raises a score, and nothing in play calls it yet. It asserts work above 0 and at most `GROWTH_WORK_MOST`.
- `battle_result_to_combat_outcome` in `core/campaign_world/battle_spec.pmr` maps the battle's result to the campaign's input; the spec it was built from says which campaign person each battle person is.
- The weapon of a blow is that of the striking body's own entry and slot at the time (`Pending.entry`, `Pending.weapon_slot`), never the troop's captain's: the slice for own gear (U-O6NZJNKZM5SGA3JB) gives characters a kit apart from their troop. For the same reason nothing here leans on `is_captain` in `BattleResult.capture`.
- No file in `core/battle/{contact,melee,sim,ai}.pmr` or `content/battle` changes.
- NET_VERSION 6 and SAVE_VERSION 6 of the campaign belong to this branch already, so a changed form needs no new number. The save version of the battle's own room goes up if its form changes.
- Decisions: D-7L52R77YM5E56AE5, D-276EKLXEQU6ORKZO, D-UDVIVHE7ZSLQRODQ.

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
