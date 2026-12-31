---
phase: execute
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
- Starts from the merge of practice from blows (80f99b0f). There `BattleResult.tallies` is already for each person and weapon; `blows_by_skill` in `core/campaign_world/battle_spec.pmr` sums weapons into skills, and the kind of a weapon is `base.skills.weapons[weapon].proficiency`. Two weapons of one kind add up, as two of one skill do.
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
Built on branch `campaign-skills-familiarity`. Next is an independent review, then the merge into `campaign-skills`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Commits 22a5bc7c, 35f29d02, cfcba989 and 524b46e8 on `campaign-skills-familiarity`, from 4682b979, and 3f53f1d9, which tidies comments. The code was broken by hand in 56 places, one at a time, and each time at least one of the tests below failed; each new test failed at least once.
- The practice (1): `test_a_battle_teaches_what_its_blows_were_worth`, `test_a_battle_without_worthy_blows_teaches_nothing`, `test_the_blows_of_all_weapons_of_a_kind_and_of_a_skill_count_together` (rules of the test's own, with two weapons of one kind), `test_practice_ends_at_the_most_that_is_kept`, `test_practice_is_told_from_what_nobody_can_have_had`, `test_blows_that_cannot_be_are_refused` in `core/campaign_world/growth_test.pmr`; `test_blows_of_nobody_and_with_no_weapon_are_refused` in `battle_spec_test.pmr`. In live battles `test_battle_makes_who_strikes_in_it_better` and `test_battle_that_is_left_makes_who_struck_in_it_better`.
- The rank (2): `test_a_rank_begins_where_the_pack_says`, on both packs, which also holds that the most practice makes no master.
- The pace (3): `test_a_character_fights_by_their_rank_with_the_weapon_in_their_hands` (spear, sword and lance, by the troop they ride with) and `test_a_bar_passed_in_one_battle_makes_the_next_faster` in `battle_spec_test.pmr`, `test_a_character_strikes_by_their_score_and_rank_for_the_host_and_for_the_client` in `campaign_client/battle_mode_test.pmr`, all on both packs; with a client that joins a live battle `test_stage6c_r2_interactive_recovery_reentry_and_subsequent_battle`. Ranks that cannot be: `test_a_battle_is_refused_for_what_is_wrong_with_its_people` for the host, `test_a_mirror_takes_no_battle_with_people_that_cannot_be` for the wire.
- What is kept and told (4): digest and save `test_what_people_learned_comes_back_from_a_save` (both packs, run on alike afterwards), `test_another_growth_is_another_digest`, `test_a_save_with_practice_that_cannot_be_is_refused`; the row `test_view_tells_skills_to_the_company_alone`, `test_a_mirror_takes_no_practice_that_cannot_be`, `test_view_patch_holds_nothing_private`; the aftermath `test_what_a_battle_was_practice_with_comes_back_with_its_aftermath`, `test_a_save_with_a_battles_practice_that_cannot_be_is_refused`, `test_view_tells_what_a_battle_was_practice_with_to_the_company_alone`, `test_a_mirror_takes_no_battles_practice_that_cannot_be`, `test_the_aftermath_tells_of_its_own_battle_alone`.
- The packs (5): `test_the_loader_wants_ranks_that_practice_leads_up_to`, on both packs.
- The old way is gone (6): `git grep familiar_rank` finds it in records alone, and D-O6FWF2GJDJIBYTJA takes the place of D-M76JQUHIF7LXDLQJ.
- The runs (7): `mise run check` passed on d1b57d9f, and `mise run run:campaign-smoke` on the same code passed at its first try, on gpc21 at a load of 39 (41 battle frames, aftermath, no GL errors).
- Review of 4682b979..2fe42aee by an independent Claude: nothing at medium or above, one low finding and nits. The reviewer broke the code in 27 places; tests caught 26, and the one that got away (the length of the practice in the digest) costs nothing they could find. The low finding was that three tests stopped for bars which the loader takes; mended with the cheap nits in 3bb83316, and those tests pass with bars of 0.4, 12, 40 and of 70, 150, 400 in both packs.
- On the merged code, with `campaign-spike` at dbb4807f in it: `mise run check` passed on 41348ebf (core 824, client 399, campaign client among the rest), and the campaign smoke passed at its first try (41 battle frames, aftermath, no GL errors).
- Blows by contact, which came with that merge, are practice too: `test_a_players_blow_counts_where_it_reaches_a_foe` in `core/net/contact_blows_test.pmr`, seen to fail on four breaks of the code.
- Second review, of that merge and the mends, by the same reviewer: nothing at medium or above. Its low finding was that two tests also go by `foe_work` and by how far apart the bars are, which step 8 will move; mended, and both pass with `foe_work` at 0.1 and at 60 and with bars close together or far apart, in both packs. What it saw with contact switched on is B-MA7PDVIRPIGQOWNV. The rest are nits that cost nothing.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: done in 3bb83316: `world_at` in `campaign_client/picture_test.pmr` clears the scores and the last growth of whoever is not of the company, as a mirror never hears of them, but not their `weapon_practice`. The pictures need that once a practice is drawn (step 7).
- [x] backlog: written into step 7 of the slice's plan: ranks and kinds of weapon have ids and no names to show, in `skills.json` and in the packs (step 7).
- [x] learning: L-QO4X463ZO6BFNJI7: a decision whose refs name code that goes away has to be replaced in the commit that removes the code; the records' check refuses each of the two alone.
