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
A coder builds it on branch `campaign-skills-scouting`; then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
