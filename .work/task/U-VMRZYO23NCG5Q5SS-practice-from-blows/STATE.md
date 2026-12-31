---
phase: finalize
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
- Commits 7a63597c, 01bef780, a885a3d0, 560e2a9e, 5cb07562, 63fa4db1, ca63708b on `campaign-skills-blows`, from 53548766. Each new test was seen to fail on code broken by hand.
- Tallied by person and weapon in two sums (1): `test_the_blows_of_a_player_count_for_the_person_who_struck_them` in `core/net/room_test.pmr`, and the worth of a blow in `core/net/tally_test.pmr`.
- What a foe is worth (2): `test_a_foe_felled_is_worth_one_with_any_weapon`, `test_a_guard_beaten_upon_is_worth_one_foe_and_no_more`, `test_a_foe_made_whole_again_is_worth_one_but_not_felled`, `test_what_teaches_nobody_is_not_counted`.
- What a tally outlives (3): `test_a_tally_outlives_a_fall_and_a_seat_left`, `test_a_room_resumed_goes_on_with_its_tallies`, `test_a_save_keeps_the_tallies_by_name`.
- The credit (4): in live battles `test_battle_makes_who_strikes_in_it_better` and `test_battle_that_is_left_makes_who_struck_in_it_better`; besides them `test_the_result_tells_the_blows_of_a_battle_decided_or_left`, `test_a_battle_teaches_what_its_blows_were_worth`, `test_a_battle_without_worthy_blows_teaches_nothing`, `test_blows_that_cannot_be_are_refused`, `test_blows_are_credited_to_whoever_struck_them`, `test_the_blows_of_all_weapons_of_a_skill_count_together`.
- The aftermath (5): `test_the_aftermath_tells_of_its_own_battle_alone`, `test_what_a_battle_taught_comes_back_with_its_aftermath`, `test_view_tells_what_a_battle_taught_to_the_company_alone`.
- The bounds (6): `test_the_most_blows_go_through_a_save_and_one_more_does_not`, `test_a_save_with_tallies_that_cannot_be_is_refused`, `test_a_save_with_a_lesson_that_cannot_be_is_refused`, `test_a_mirror_takes_no_lesson_that_cannot_be`.
- The packs (7): `test_the_loader_wants_a_rate_of_learning_within_bounds`; the tests of the credit run on both packs.
- `mise run check` passed on ca63708b.
- `mise run run:campaign-smoke` on ca63708b, on gpc21 at a load of 78 to 113: timed out twice after 60 s before its battle began, passed the third time (41 battle frames, aftermath, no GL errors). The base passed all 6 of its runs there, at mostly lower loads, so both builds were run in turn on one processor of deb19, with an empty shader cache each: beside one busy loop both passed 3 of 3 (renderer warm in 8.3 to 9.1 s and 8.3 to 8.5 s), beside two both timed out 3 of 3 after the same 44 or 45 frames. With the whole of deb19 the branch passed 3 of 3 in 15 s.
- What a live battle came to (vale, `foe_work` 1.0, `stopped_part` 0.25): one character against 2 raiders, won with 18 blows landed, 3 stopped and 2 felled, was 2.08 of work and took a score of 48.0 to 48.64; left after the first wound, 0.12 of work and 48.0 to 48.04.
- Independent review by a Claude who had not worked on it, 2026-12-31, of the branch with `campaign-skills` merged in: nothing at medium or above. Its three low findings are mended: a blow is tested to count for the weapon it was struck with (3dd589db), a guard for which there is no room is worth nothing, and nothing counts at one's own side (661952ef). The room's saves are of version 33, since main uses 32 for something else (8615b79e).
- `mise run check` passed on 9459a235, and `mise run run:campaign-smoke` on 8615b79e, which differs from it in tests alone.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] (L-UTSUISXULLBOMNZW) learning: a test client that confirms no tick is out of reach for the battle's host and hears of no blow, so a test that strikes has to send `uplink::Ack` with its input.
- [x] (L-UTSUISXULLBOMNZW) learning: a test that steps the shipped battle's room costs seconds a blow on a loaded host, near the 60 s a test may take. Fell those it does not need first, and set `room.start` to who is left, since health set by hand does not change `formation.alive`.
- [x] (nothing new: L-PUYFYANPURGO4E47 says to run the two in turns) learning: two builds are compared at an equal load only when they run in turn on one processor beside the same busy loops; at the changing load of gpc21 a build looked worse than its base that was not.
- [x] (B-OMOJ4I7C5Q4ME5XO) backlog: the campaign's smoke times out after 60 s on a host with little processor time, before its battle begins. Likely the host gives up preparing after 15 s (`DEFAULT_PREPARE_TIMEOUT_S`) while the client still warms up its renderer, and the smoke asks for its battle only once; not proven. A limit that counts from the first frame and a second asking would tell a slow host from a broken battle.
