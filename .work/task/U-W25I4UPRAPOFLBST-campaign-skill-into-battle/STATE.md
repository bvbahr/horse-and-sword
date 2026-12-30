---
phase: finalize
parent: U-QR225ZH2H6TNE3D3
owner:
  - claude (agent2)
created: 2026-12-30
success_criteria:
  - 'In a campaign battle the body a player starts in fights with the battle scores of that player''s own character: the time between their blows, in the host''s world and in what the client''s resolver says, is the one the battle''s rule gives for that score, at 15, 50 and 90, and for a score above 100'
  - 'Battle seat b carries the character of the b-th connected player: with only the second player connected, that player''s character is the one in the battle; a seat without a character, everybody else on both sides and the leader of the other side stay neutral; a player who takes over another soldier fights as that soldier does'
  - BattleSpec carries for each battle seat the person's index and their battle scores, survives its copy and its wire form unchanged, is refused with a clear message when a score, an index or their number is wrong, and both sides build the same digest from it, which changes when a score does
  - Every fighter counts as familiar with the weapon they hold (applied is the plain score), by a rank of factor 1 that the pack loader requires of the battle's rules, never by a fixed name or place in the list
  - No development readout of the battle's skills shows in a campaign battle, and no file in content/battle or core/battle/{contact,melee,sim,ai}.pmr changes
  - 'The four small findings of the review of step 1 are done: the comment and the save''s bound of MAX_PARTY_MEN, one sum of what a company can carry, the Help skills table and its variable, the test names that say v4'
  - mise run check and mise run run:campaign-smoke pass on the committed code, and each new test has been seen failing with the code it guards broken
---

# task/campaign-skill-into-battle

## Purpose
Let a character's own skill decide how fast they strike when their player leads them into a campaign battle.

## Scope
In: step 3 of the slice's PLAN.md, as its DESIGN.md describes it ("Into the battle" and "Weapon familiarity"), on both packs, and the tidying named in the criteria.
Out: growth, practice and anything that comes back out of the battle, the row of scores to the client, what the player is shown, starting scores, weapon ranks for people, names for soldiers.

## Context & constraints
- Parent: U-QR225ZH2H6TNE3D3, whose lead merges this. Decisions: D-NI7THLLXTDZ7TRCR, D-UDVIVHE7ZSLQRODQ, D-2TXK4K2EY54BKE2O.
- Goes before step 2 because it needs only step 1. An answer of "now" on weapon familiarity would later add a rank to what the spec carries.
- Held by U-KP5QYBLBPWI2HXXB at this time: `load_initial_facts` in `core/campaign_world/load.pmr` and its test, `campaign_client/{land,squares,world_*}.pmr` and the `--bench` part of `campaign_client/main.pmr`.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Commits 700b1bbf, 191fb6ab, e484c5ab, 6dc05260, 1e4aa209, 59b35800, 3716598d. mise run check passed on 3716598d (core 713, client 359, campaign_client 33, dev 104 and the smaller suites; Python 5, 8, 24).
- The coder broke the guarded code for each new test and saw it fail: the save's bound of men, the loader's check of the rank, the rank found by name, every assignment to one group, a taken-over soldier given the person, each refusal of the builder and of the wire one by one, the host counting from the first seat, a copy that shares its scores, a wire that halves them, the wrong skill read, nobody assigned, a client that ignores the person. Not seen failing by itself: that the digest changes with the score, since those breaks trip an earlier assertion.
- Independent Claude review of 5a0d284a..3716598d: merge, five findings, all low. The empty evidence is mended here; the loader's own sum of a company's load and a comment on resolve_avatar go to the next step as tidying; the doubled checks in build_people stay, since they name the seat; the name of battle_mode_test.pmr stays.
- The coder's first smoke run beside the check timed out after 60 s before a battle was asked for; the next four passed in 16 to 21 s. Looked into: 49 runs beside a full check all passed, the slowest in 60 to 76 s; a run at the lowest priority on one processor timed out too, but later, with the battle asked for. So a slow host is likely and not proven. A timeout now prints how far the game came (3cad08bc).
- The check of 3cad08bc failed on three tests that passed their limit of 30 s, that of the merge 27c9d9a4 on two others and on a smoke tool's test that gives a process 1.2 s; no result was wrong, and each passes alone (3 to 16 s). Notes on B-UXWYHGG72VPYYI2K and B-6VX7SUBR4IPCL473.
- On the merged tree 4de3eb94, with campaign-spike 5f9a9a0c in it: mise run check passed as a whole (core 713, client 360, campaign client 45, dev 104 and the smaller suites; Python all OK), and mise run run:campaign-smoke passed on 27c9d9a4, the same game code.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
