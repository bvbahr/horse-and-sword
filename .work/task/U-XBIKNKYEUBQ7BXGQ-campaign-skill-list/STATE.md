---
phase: execute
parent: U-QR225ZH2H6TNE3D3
owner:
  - claude (agent2)
created: 2026-12-30
success_criteria:
  - 'Nothing clamps a campaign skill and no person carries a fixed multiplier: SkillSpec.cap and skill_factors are gone from content, loader, world, save, bench, client and Help, with the old multipliers multiplied into the authored scores of both packs'
  - A pack skill may name the battle skill it stands for; the loader reads the battle's skill rules with the pack and refuses a name they do not have, and a battle skill that no skill or more than one names, each with a message that says what to fix; Melee (vale) and Blades (vale_alt) name one_handed
  - The battle's skill rules are part of the content digest, so a save or a client with other rules is refused
  - 'A witness with Scouting above 100 is found at the distance they see: the search is bounded by the highest Scouting anyone has, kept in the world, set when it is made or loaded and never found by a scan of all people in a tick'
  - The loader no longer needs a largest Command, and recruiting that would take a company's load capacity past MAX_LOAD_CAPACITY_KG is refused, by troop and by bundle, with a test for each and one that a company of any Command stays within the limits the world relies on
  - mise run check and mise run run:campaign-smoke pass on the committed code, and no file in content/battle or core/battle/{contact,melee,sim,ai}.pmr changes
---

# task/campaign-skill-list

## Purpose
Make the campaign pack's skill list the only one, with plain scores that no cap and no fixed multiplier touches, and tied by name to the skill the battle uses, so that a character's skill can go into a battle and grow.

## Scope
In: step 1 of the slice's PLAN.md, as its DESIGN.md describes it ("One list of skills, owned by the pack" and "A score is a score").
Out: growth, the row to the client, `BattleSpec`, weapon familiarity (ranks), starting scores other than the old ones with their multiplier in, any change of what a skill does.

## Context & constraints
- Parent: U-QR225ZH2H6TNE3D3, whose lead merges this. The task is the same whatever the owner answers on weapon familiarity.
- Outcomes change only where a cap or a multiplier did something; no authored score times its multiplier is above 100.
- `load_initial_facts` in `core/campaign_world/load.pmr` and its test belong to U-KP5QYBLBPWI2HXXB; so do `campaign_client/{land,squares,world_*}.pmr` and the `--bench` part of `main.pmr` at this time. Its lead agreed to the edits of the Help's skills table in `panels.pmr` and of `picture_test.pmr`.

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
