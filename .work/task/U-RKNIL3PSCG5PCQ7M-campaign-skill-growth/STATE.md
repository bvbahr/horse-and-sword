---
phase: finalize
parent: U-QR225ZH2H6TNE3D3
owner:
  - claude (agent2)
created: 2026-12-30
success_criteria:
  - One function raises a person's score, by work times the pack's rate times (half / (half + score)) squared, and nothing else in play changes a score; rate and half are values of both packs, bounded by the loader with clear messages; every step up to a score of 300 is above nought and smaller than the one before, nobody has a rate of their own and no random number is drawn
  - 'The function keeps, for that person and skill, the last cause (what was done, how much work, from which score to which) and renews what is kept from a skill: the caches of the party the person leads or rides with, and the highest Scouting with a max and never a scan'
  - 10,000 battles at the fastest rate and the most work that a pack may set leave a score below SCORE_MOST, so a game never writes a save it would refuse
  - 'Scores and last causes are in the save and in the state digest: two worlds with the same growth, one of them saved and loaded in between, have the same digest after several days, and a different growth gives a different digest; the save version goes up'
  - A row tells the scores and last causes of a company's own people to that company's connected seats and to nobody else, only when one of them changed, with every number bounded where it is read; a client's picture of the map with growth in the random play is the host's
  - What the client shows and reckons from the own company's skills uses the scores told, not the pack's; no comment or test still says that skills never change
  - 'The tidying from the review of the step before is done: one type and one sum for the men of a pack''s initial troops and of a bundle, used by the loader too, and a comment on resolve_avatar that says where the join itself is tested'
  - mise run check and mise run run:campaign-smoke pass on the committed code, each new test has been seen failing with the code it guards broken, and bench-net --verify and stress-big 1000 5000 10 on deb38.lan stay within budget (host telling p99 at most 1.0 ms, client laying p99 at most 0.5 ms for each seat at 5,000 parties)
---

# task/campaign-skill-growth

## Purpose
Give the campaign the one rule by which a character's skill rises, and let the game remember it, compare it and tell it to the player's client.

## Scope
In: step 2 of the slice's PLAN.md, as its DESIGN.md describes it ("One function raises a score", "The client hears of it in the same step", "Saves"), on both packs, and the tidying named in the criteria.
Out: anything in play that calls the function (steps 4 and 5), what the player is shown of it (step 6), new starting scores (step 7), weapon ranks for people.

## Context & constraints
- Parent: U-QR225ZH2H6TNE3D3, whose lead merges this. Decisions: D-NI7THLLXTDZ7TRCR, D-UDVIVHE7ZSLQRODQ, D-7L52R77YM5E56AE5, D-2TXK4K2EY54BKE2O.
- Rate 1.5 and half 40 stand in both packs until the owner has answered `pace`; they are the sheet's "middle", with a foe met as work 1.
- Agreed with the lead of U-KP5QYBLBPWI2HXXB: the comment that says skills never change is corrected, and the row is told only when something in it changes. That unit holds `load_initial_facts` in `core/campaign_world/load.pmr` and its test, `campaign_client/{land,squares,world_*}.pmr` and the `--bench` part of `campaign_client/main.pmr`.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Commits 8b771367, f14e153e, cbde9a14, b4e0bfca, 039a293b. Seen failing with the guarded code broken: every new test, among them the slowing removed, the least rate at 0.0001, a factor or a draw for each person, the refresh of the party and the highest Scouting skipped, every bound of the loader, the save and the row loosened one by one, score, cause and foes felled left out of the digest one by one, the row not listed, each of the two conditions on who is told dropped. The break of the refresh after a load passed at first, and the test was made to see it.
- deb38.lan, quiet, builds of 27c9d9a4 and 039a293b in turns. bench-net --verify, eight seats, 12x, 5,000 parties, passes in all four runs: telling a seat p99 at most 0.575 ms before and 0.502 after (budget 1.0), laying p99 at most 0.014 and 0.008 (0.5). stress-big 1000 5000 10, eight runs each: median day 83.2 and 83.4 ms; slowest day, median of the runs, 94.1 and 94.5; over the budget of 100 ms in one run (102.7) and in two (100.5, 114.1), the last while the nav grid, which the change does not touch, was a tenth slower too. No cost of the change is seen; the day had little room before it. The figures are the coder's report; the logs were removed with the scratch folders.
- Independent Claude review of f97fcd4e...70d8a2a6: fix first. One medium: the bound on a score held for 12 foes a battle and not for the most work the code allows. Low: a person who leads two parties, outdated text on company size, this section empty; and small ones. One fix round.
- Fix round 8793efba, 0a6564c2, 60039245, 126d12ee, 6cab374b, 6ab69ef8, read by the lead against each point: one battle counts for 60 at most and ten thousand of them end at about 4,404 of 5,000; the loader refuses a leader who is with another party; the tests hold at the slowest and the fastest pace. mise run check passed on 6ab69ef8 (core 725, client 360, campaign client 45, server 104 and the rest), which is the code of the merge 57603bf8, and run:campaign-smoke passed.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
