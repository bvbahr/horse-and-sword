---
phase: initialize
parent: U-QR225ZH2H6TNE3D3
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - A person keeps the practice they have had with each kind of weapon of the battle, in the units of work that raise a score; it comes from the same blows, each kind of weapon with its own, stops at PRACTICE_MOST and is empty for whoever never fought
  - The rank is worked out from the practice and the pack's bars and kept nowhere; below the first bar it is the battle's default_rank, and in both packs nobody reaches master
  - In a live campaign battle a character strikes at the pace of their score and of their rank with the weapon in their hands, the same on host and client, and faster in the next battle once a bar has been passed
  - Practice goes through digest, save and the row to the company's seats and nobody else's; what a battle practised stands in its aftermath with the practice before and after; the most that can be goes through each, and one more is refused
  - A pack whose weapon_ranks do not rise, lie at 0 or below, end above PRACTICE_MOST, or name no rank of the battle or the same one twice is refused by name
  - familiar_rank is gone from code and tests, and a decision takes the place of D-M76JQUHIF7LXDLQJ
  - mise run check and run:campaign-smoke passed on the merged code, and an independent review with nothing at medium or above
---

# task/weapon-familiarity

## Purpose
A character gets used to the kind of weapon they fight with: practice raises their rank with it, and the rank makes them faster.

## Scope
In: step 5 of the slice's `PLAN.md`, as "Weapon familiarity", "What a battle taught is kept with its aftermath" and "Practice is bounded" in its `DESIGN.md` describe it: practice for each kind of weapon on a person, `weapon_ranks` in both packs' `vocab.json`, the rank, the ranks in `BattleSpec` and over its wire, the credit, the aftermath's list, digest, save and rows, the decision.
Out: drawing any of it (step 7), Scouting (step 6), the right height of the bars (step 8 measures; until then 2, 12 and 40 for novice, skilled and expert in both packs), a bar for Master (B-AXG5GSTEM4Y3IPCO), any change to the battle's ranks or factors.

## Context & constraints
- Starts from the merge of task U-VMRZYO23NCG5Q5SS. There `BattleResult.tallies` is already for each person and weapon; `blows_by_skill` in `core/campaign_world/battle_spec.pmr` sums weapons into skills, and the kind of a weapon is `base.skills.weapons[weapon].proficiency`. Two weapons of one kind add up, as two of one skill do.
- `credit_blows` in `growth.pmr` and `aftermath.learned` are what to extend. The bound of that list is seats times battle skills today and has to grow by seats times kinds of weapon.
- The work of a battle is held to `GROWTH_WORK_MOST` for a skill; the same bound holds for each kind of weapon.
- The practice of a person who never fought costs nothing: thousands of people have none.
- Everybody who is not at a battle seat stays neutral in a battle, as today. A soldier whom a player takes over fights with that soldier's skill and rank and teaches nobody.
- A rank is looked for in one place. Nothing in the battle's rules needs a rank of factor 1 any more, so the loader's demand for one goes with `familiar_rank`.
- `core/battle/{contact,melee,sim,ai}.pmr` and `content/battle` do not change; removing `familiar_rank` from `core/battle/skills.pmr` is allowed.
- NET_VERSION 6 and SAVE_VERSION 6 of the campaign belong to this branch, so a changed form needs no new number.
- The slice U-O6NZJNKZM5SGA3JB will let characters choose their weapon, so nothing may assume that a character's weapon is their troop's.
- Decisions: D-NI7THLLXTDZ7TRCR, D-4PMENRWYLJW5WRWO, D-276EKLXEQU6ORKZO, D-64BPC5EP6OYG72SU, and D-M76JQUHIF7LXDLQJ, which this task replaces.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Waits for the merge of U-VMRZYO23NCG5Q5SS into `campaign-skills`; then a coder starts on a branch of its own.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
