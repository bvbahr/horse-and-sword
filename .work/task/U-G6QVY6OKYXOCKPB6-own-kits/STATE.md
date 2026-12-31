---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - A scenario names a body by group and member and the pieces it wears, and that body fights with exactly those, whoever steers it
  - Picks from a file and picks from a person pass one function, with every refusal it had and a reason each
  - Host and client agree on the entry of every agent through joining, falling, taking over, leaving, rejoining and a save read back
  - A fighter with a kit of their own starts with the fighter's whole health and pace in any troop, and never bears the standard
  - A battle without own kits runs as it did, shown by an unchanged state digest over the shipped scenarios, and costs no more on deb38.lan
  - mise run check passed on the merged code, and an independent review with nothing at medium or above
---

# task/own-kits

## Purpose
One fighter can wear a kit of their own in a battle, whichever troop they lead. The campaign needs it so that players choose their
own gear (the owner, 2026-12-31, on the campaign skills sheet: "we should add inventory and gear so that the player may change and
choose for themselves which gear they have equipped"); a scenario can use it for any bout.

## Scope
In:
- Step 1: picks to a kit as a function without a file, split off `core/battle/content.pmr#Kit.read_kit`.
- Step 2: `own_kits` in a scenario, `fighter` in `content/battle/units.json`, one entry for each own kit at the end of the table of
  units, asked for wherever a body gets its health, kind, ammunition and look, on the host and in the client. A new scenario in which
  a levy's captain fights with sword and shield.

Out: bodies put together from parts (step 3, waits for the owner's answer `mixes`), a rider's kit, bows and second weapons
(B-FHJTPXX24ELDZAWF), weight, everything in the campaign.

## Context & constraints
- Design and plan are the slice own-gear, U-O6NZJNKZM5SGA3JB, on branch `own-gear`: its DESIGN.md ("One fighter, one entry of their
  own", "What a kit may be") and PLAN.md, steps 1 and 2. That slice belongs to the campaign line; this task is the part of it for main.
- `World.kind` is one byte (D-O5POPJ36FLPMY5D7). A kit whose items no standing body wears is refused by name.
- The kit belongs to the body, named by group and member, not to whoever steers it.
- No message and no save changes its form.
- Other open branches change nearby code: `mounted-bearer-sword` and `mounted-guard-clear` (`core/battle/{content,forms,items,sim}.pmr`),
  `player-rewind-contact` (`core/battle/{forms,world}.pmr`), `commander-keeps-his-order` (`core/battle/content.pmr`). Whoever lands
  later merges; keep the change to those files small.

## Next
Step 1, then step 2, by one coder on branch `own-gear-battle`; then an independent review.

## Evidence
Commits fcff9cce (step 1), 4dc2c865 and 8141c754 (step 2) and 941445f3, 8f425c02, eedd114c, 1e7368ad, a1c6b109 (its tests); after the
review 10880ed3, 26cc5f8d, 5ae0db4a, ea1a8e66, 7ec439e5, ca72c95d. Each new test was seen to fail with the code it holds broken by
hand: for step 2 that was 37 places, one at a time, and 9 for what the review found.

- **A body named by group and member fights with exactly those pieces, whoever steers it.** `core/battle/content_test.pmr`:
  `test_an_own_kit_is_an_entry_of_the_fighters_body_drawn_as_who_has_the_same_items`,
  `test_own_kits_that_cannot_be_worn_are_refused_by_name`; `core/battle/world_test.pmr`:
  `test_a_fighter_in_their_own_kit_starts_whole_and_keeps_it_whoever_steers_them`; what is drawn is what is struck at:
  `client/pose_test.pmr`: `test_the_rules_see_an_own_kit_as_it_is_drawn`. Its blows are the sword's in reach, wound and wait:
  `core/net/room_test.pmr`: `test_a_player_strikes_with_the_sword_of_their_own_kit_among_spears`. In the shipped scenario `own_kit`
  all four blows of the levies' captain hit. The last place in the unit table and a weapon that reaches nobody:
  `core/battle/content_test.pmr`: `test_an_own_kit_that_finds_the_unit_table_full_is_refused`,
  `test_a_weapon_that_reaches_nobody_is_refused_by_who_holds_it`.
- **One function for picks from a file and from a person.** `Kit.of`, and `Kit.of_fighter` on top of it, in
  `core/battle/content.pmr`; every refusal with its reason: `test_picks_that_break_a_rule_make_no_kit_and_say_which_and_why`,
  `test_picks_that_make_no_fighter_of_their_own_say_which_and_why`. The two refusals of a fifth kind of ammunition cannot be
  reached, since a kit holds no more weapons than there are kinds.
- **Host and client agree on every agent's entry.** `core/net/room_test.pmr`:
  `test_everybody_sees_an_own_kit_on_who_has_one_whoever_steers_them` compares every agent at the host, at a client that watched
  from the start, at one that joins at that moment and in a save read back, through falling, taking over, leaving, rejoining and
  the bearer's fall. The client's side of joining: `client/served_test.pmr`:
  `test_who_joins_gives_an_own_kit_to_its_fighter_in_every_part_they_may_play`, `client/main_test.pmr`:
  `test_who_joins_sees_the_own_kit_of_their_avatar`. Saves: `core/save/battle_test.pmr`:
  `test_a_save_of_a_lone_fighter_who_outpaces_their_troop_is_taken`, `core/save/host_test.pmr`:
  `test_a_fighters_own_sword_among_archers_strikes_on_under_edited_content`. When an edit gives a kit to the standard's bearer, or
  takes one away: `test_a_bearer_whom_an_edit_gives_a_kit_of_their_own_leaves_the_standard_to_a_comrade`,
  `test_nobody_is_healthier_than_whole_under_edited_content_and_a_snapshot_says_so`.
- **The fighter's whole health and pace in any troop, and never the standard.**
  `test_a_fighter_in_their_own_kit_starts_whole_and_keeps_it_whoever_steers_them`, in five troops, riders among them.
- **A battle without own kits runs as it did.** 95 digests before (58d1c461) and after (4dc2c865) are the same: every shipped
  scenario after 1, 600 and 2,400 ticks, the hosted co-op battle, and net-hash with 1 and 4 threads at ticks 900, 1,800 and 3,600.
- **Costs no more on deb38.lan.** origin/main (1f60b59d), the merge (e6abdd26) and main once more as the control: 16 runs of each in
  turns, under the lock, all ending in the same state. The middle, in ms a tick, of the runs beside which others used at most a
  quarter of a core (6 to 16 of the 16):

  | both built with | battle | main | merge | main again |
  |---|---|---|---|---|
  | the default flags | crush, 1 thread | 3.125 | 3.124 (-0.0 %) | 3.127 (+0.1 %) |
  | | crush, 4 threads | 1.277 | 1.284 (+0.5 %) | 1.277 (+0.0 %) |
  | | co-op, hosted | 1.795 | 1.808 (+0.7 %) | 1.789 (-0.3 %) |
  | functions aligned to 64 bytes | crush, 1 thread | 3.337 | 3.358 (+0.6 %) | 3.350 (+0.4 %) |
  | | crush, 4 threads | 1.322 | 1.333 (+0.8 %) | 1.327 (+0.4 %) |
  | | co-op, hosted | 1.848 | 1.869 (+1.1 %) | 1.855 (+0.4 %) |

  The p99 of crush with 4 threads is the same: 1.442, 1.474 and 1.454 with the default flags, 1.532, 1.511 and 1.487 aligned. With
  each tick taken as the middle of 11 to 15 quiet runs, which leaves the work alone, it is 1.400, 1.408 and 1.398, and 1.456, 1.474
  and 1.455: up to 0.02 ms more, spent in `steer`. An earlier reading of 1.584 against 1.914 came from what others ran there.

  Before the merge the default build of this branch was 7 % slower than its main in crush. That was the place of
  `sim.Push.from_overlaps`, not its code: where it starts on a 32-byte line, eight of its jumps end on such a line, the way back of
  its inner loop among them, which this Intel processor runs slowly; 16 bytes on there are four and none of those. The default
  builds of main and of the merge both have the quick place by chance, and `-falign-functions=64` always gives the slow one.
- **The check.** `mise run check` passed on ca72c95d, with origin/main (0c8b3327) merged in.
- **The review.** A Claude who had not worked on it read the branch with main merged in, 2026-12-31: a test that the merge had broken, mended in
  5dc04fa1, and nothing else at medium or above. Four of its five low findings are mended (10880ed3 to 7ec439e5); the fifth, that a
  campaign cannot ask yet all that a battle will refuse, is in step 4 of the plan of U-O6NZJNKZM5SGA3JB.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] (L-LY3C7TPTHFZR75XU) learning: the hot loop of `core/battle/sim.pmr#Push.from_overlaps` runs about 0.25 ms a tick faster or slower on deb38.lan by
  where the linker puts it (crush, 1 thread), so any change to the core can seem to cost 7 %. Jumps that end on a 32-byte line are
  what is slow. `-falign-functions=64` on both sides tells the change from the place, at the slow place (adds to L-LY3C7TPTHFZR75XU).
- [x] (L-LY3C7TPTHFZR75XU) learning: a p99 on deb38.lan says nothing while others work there: with 4 threads the slowest one is waited for, and the p99 went
  from 1.5 to 5 ms in both programs. Run one of the two programs twice as a control, and write down beside each run what others used.
- [x] (B-AOJRXZKHPYX5OO5V) backlog: build the battle with clang's `-mbranches-within-32B-boundaries`, which keeps the hot loops off the slow place wherever
  they lie: `Push.from_overlaps` keeps one such jump, none of them on a loop's way back, for 1.8 % more code. In 4 to 5 runs each on
  deb38.lan it was quicker than even the quick place: crush with 1 thread 3.03 ms a tick against 3.12, with 4 threads 1.19 against
  1.29, co-op 1.71 against 1.79. It is one flag in `default_cc` of `toolchain/env.sh`, for x86-64 only since clang refuses it
  elsewhere; every release build changes with it, so the client and another processor have to be measured first.
- [x] (L-VYBA22MMRDFZTBL6) learning: a save under edited content can hold what only the old content allowed, such as more health than the body has now or a
  standard with a fighter who may bear none. Fit it where it is read, or it panics far from there, in the first snapshot.
- [x] (L-VYBA22MMRDFZTBL6) learning: a save's bound on a formation's pace has to count every entry its fighters may have, or a sound save is refused as
  broken: a lone fighter in a kit of their own is faster than their troop (`core/save/battle.pmr#max_formation_speed`).
- [x] (dropped: the client's refusal says so itself) learning: a new scenario under `content/render/scenarios` needs its battle in `content/render/banners.json`, or the client refuses
  to start with it.
- [x] (D-JXCADRYNZO47MWHP) decision: the kit belongs to the body; the first set, or else captain, with the same items lends the body, whatever the grades
  (`core/battle/content.pmr#body_of`), until bodies are put together from parts.
- [x] (B-CUV67GVV2F7ALTK6) backlog: `bench/trials` refuses a scenario with own kits, since a fighter in one is of neither side of what is tried; lift
  that when a trial has to weigh a single fighter's gear.
