---
phase: execute
parent: U-QR225ZH2H6TNE3D3
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - When the company meets raiders or wardens, every player's character who travels with it learns Scouting, connected or not, by more when the company saw the others first than when it was seen first; a character who is not with the company learns nothing; how much each is worth is the pack's
  - The same party teaches once in 24 hours, however often it is met in between, and again after that, also when the campaign was saved and resumed in between
  - 'The company sees as far as the best scout among the leader and the players'' characters who travel with it: the map''s sight, the tracks and the Sight tab ask one function, on the host and in every client''s picture, also after a save and resume; other parties go by their leader as before'
  - What raised Scouting last is kept as a cause of its own beside the battle's, in the digest, the save and the row to the company's seats, and one that cannot be is refused by save and row
  - Both packs teach it by values of their own under their own name for the skill, with no pack's name in the code, and a pack whose values are missing or out of bounds is refused by name
  - mise run check and run:campaign-smoke passed on the merged code, and an independent review with nothing at medium or above
---

# task/company-scouting

## Purpose
Whoever travels with the company learns to scout from the raiders and wardens it meets, and the company sees with the best eyes in it.

## Scope
In: step 6 of the slice's `PLAN.md`, as "Scouting" in its `DESIGN.md` describes it: the work of a meeting and the pack's values for it, the limit of once a day for each party, a cause of its own, the best scout of a company in one function, digest, save and the skills row.
Out: drawing any of it beside the Sight tab's figure (step 7), starting values and pace (step 8), what Scouting is worth in an evasion or for a witness, which go by one person's own score as today, and any other campaign skill.

## Context & constraints
- The meeting is made in `core/campaign_world/encounter.pmr#check_encounters`, which finds raiders and wardens only; `player_detected_first` there says who saw whom first. The opening and the ranges are worked out before anybody learns from the meeting.
- `growth.pmr#raise_skill` is the only function that raises a score. It renews the caches of the person's party and `most_scouting`, takes at most `GROWTH_WORK_MOST` of work, and keeps the cause.
- `GrowthCause` is taken apart in `growth.pmr`, `campaign_save.pmr` (write and read), `core/campaign_net/rows.pmr` (write and read) and `digest.pmr`. `aftermath.learned` and its row are about battles and keep their form.
- `world.encounters` keeps every meeting with its minute and is saved, so the newest ones, back to a day ago, say whether a party was met. Nothing new has to be kept for the limit.
- Today only the leader's score counts, in `encounter.pmr#refresh_party_caches`, `tracks.pmr#track_eye` and the Sight tab in `campaign_client/panels.pmr`.
- The caches are made anew when a save is loaded, so whatever they go by has to renew them in play too (L-O4NIMUVQSWNII557).
- NET_VERSION 6 and SAVE_VERSION 6 of the campaign belong to this line, so a changed form needs no new number.
- `vale_alt` has one player, so what needs two is tested on `vale`. Its skill for scouting is called `watch`: the code asks `content.scouting_skill`.
- No change in `core/battle`, `content/battle`, `map_view`, `campaign_client/main.pmr`, or the files that draw the world.
- Decisions: D-UDVIVHE7ZSLQRODQ, D-7L52R77YM5E56AE5, D-276EKLXEQU6ORKZO, D-KFSHJL3IKMMU7E5P.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Built, merged with `campaign-spike`, checked and timed. Next: the verification of the mends, then into `campaign-skills`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Commits 8b61d17e (the pack's values), d9f94f38 (the cause), 612e2a12 (the best eyes), c0acbf4e (the lessons), 525b49c4 and
6240db03 (tests). Each new test was seen to fail with the code it is about broken by hand, and runs on both packs unless it needs
two players.

1. Who learns, and how much: `test_to_see_others_first_teaches_more_than_to_be_seen_first` with raiders and with wardens,
   `test_only_players_characters_with_the_company_learn_from_a_meeting`, and `test_a_character_learns_while_their_player_is_away`,
   which steps a host with one of its two players there.
2. Once a day: `test_a_party_teaches_again_after_a_day` at 4 h, 1,439 and 1,440 minutes, with another band met in between,
   `test_a_party_met_again_and_again_teaches_once`, and `test_a_band_teaches_once_a_day_through_a_save`, which runs two worlds,
   one of them saved and loaded before each meeting, to one digest.
3. The best eyes: `test_the_company_sees_with_the_best_eyes_among_its_players` for the map and the tracks,
   `test_the_best_eyes_come_back_from_a_save`, `test_a_mirror_sees_with_the_best_eyes_of_the_company` for both seats,
   `test_the_bar_tells_the_best_scouting_of_the_company` for the Sight tab of the host and of both clients, and the picture
   tests, whose players are the best scout by turns.
4. The cause: `test_another_growth_is_another_digest`, `test_what_people_learned_comes_back_from_a_save`,
   `test_a_save_with_a_meeting_that_cannot_be_is_refused`, `test_a_mirror_takes_no_meeting_that_cannot_be`, and the view tests,
   whose players learn from meetings too.
5. The packs: `test_the_loader_wants_a_meeting_to_be_worth_more_to_whoever_saw_first` on both packs, with values missing, out of
   bounds and out of order. The code asks for `content.scouting_skill`.
6. `mise run check` passed on 5a9e4ad8, which holds `campaign-spike` 99e5efcb and all mends (853 tests of core, 428 of the
   client, 105 of the campaign's client), and `mise run run:campaign-smoke` at the first try there.
   A first independent review of 41348ebf..5646243c found nothing at medium or above and three low findings, all of tests. They
   are mended in 9600fd55 and 5060c461; the row that says the wrong thing of who saw whom first now fails
   `test_view_tells_skills_to_the_company_alone`.
   The picture tests passed under seven paces of learning, and over 30 seeds each with no difference between host and client.
   Those seeds had shown one that is older than this task: a band that creeps on by a millimetre a minute marched for one and
   stood for the other. d631ec53 mends it (`is_march`), with
   `test_only_who_goes_at_the_pace_of_a_march_is_shown_to_march`.

Time, on deb38 in 40 runs by turns of 41348ebf and a4ec5e9e: the slowest day's median 89.25 ms before and 89.04 after, the mean
83.48 and 83.30. `bench-net --verify` passed before and after. Logs on the shelf, `campaign-spike/evidence/2026-12-31-scouting-*`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a test that waits for news of a world in a loop hangs once that world stands at an encounter or its aftermath,
      where nothing moves until a player orders something. `test_transport_goes_on_after_the_road_was_cut` was free of it only as
      long as its random course happened not to end there, and any change to what the world does moves that course.
- [x] learning: a test that puts a party somewhere by hand has to call `rebuild_derived_caches` before it saves, or the reloaded
      world, whose caches are made anew, goes on differently, a day later and far from the cause.
- [x] backlog: a player whose character is not with the company is told no skills of those who are, so their Sight tab reckons with
      the pack's scores and may show another Scouting than the range beside it goes by, which the host tells.
- [x] learning: a random course moves with whatever the world does, so such a test is tried over many seeds. Recorded as
      L-GO3UXRSTZW5XNQAK, the two above as L-ZDITKLGKJ6GBKWC4 and L-3CDQL4MYHLIATCGG, the backlog item as B-L7F6VEV3W2DQJ4VJ.
