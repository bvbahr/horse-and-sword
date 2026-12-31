---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude (agent2)
created: 2026-12-30
success_criteria:
  - In a live campaign battle each player's avatar strikes at the pace their own skill and their familiarity with the weapon in their hands give, the same on the host and on every client, and a soldier that player takes over does not get it
  - After a live battle the skill of a player whose blows met foes has risen, by more the better the blows were, that of one who met none has not, blows struck from a taken-over soldier's body are credited to nobody's character, and a campaign saved and resumed grows exactly as one that was never interrupted
  - Scouting grows from meetings with raiders and wardens, those included in which the others saw the company first, and its growth lets each player see farther on the map
  - Skills go past 100 with ever smaller steps and are clamped nowhere, and Salt Reach (vale_alt) grows its own differently named skills with no code edit
  - The player sees after a battle and on a skills page what grew, by how much and from what, and sees no figures of people outside their company that the campaign does not already show
  - stress-big 1000 5000 10 and bench-net --verify stay within the budgets of U-KP5QYBLBPWI2HXXB on deb38.lan, and no file in content/battle or core/battle/{contact,melee,sim,ai}.pmr changes on this branch
  - An independent Claude review of the plan and of each stage leaves nothing at medium or above, with mise run check and the campaign_client tests passed on the merged code
  - The owner has played it and says whether getting better is felt, and at the right pace
awaiting: owner
awaiting_since: 2026-12-31
---

# slice/campaign-skills

## Purpose
A player's character brings their own skills into a campaign battle, and gets better at what they do, in battle and on the road.

## Scope
In: one skill list for the campaign and its battles; the character's skill in a live campaign battle, with weapon familiarity; practice from battle and Scouting; every player's character starting new to everything; what grew and why, shown after a battle and on a skills page; both packs.
Out: soldiers with names and practice of their own (the next slice: parts of the branch `soldier-record`), what residents want and what favour buys (the one after), teaching and self-study, a new effect of skill in battle beside the pace of attack, `content/battle` values (B-QEGKELOFXAKGIQC2, on main), choosing one's own gear (a slice of its own, from B-SEXVNBOZKB3L3MEG).

## Context & constraints
- The owner asked for it on 2026-12-30 and chose `stage7-balance-and-rpg` on the Stage 6 sheet the same day. It is the first of three steps: skills that follow the character and grow, soldiers known by name, residents with something at stake.
- Work is on the branch `campaign-skills`, cut from `campaign-spike`, and goes back into `campaign-spike`, never to `main` (U-GROKONLCXAIQMLC6). It stands beside that slice and not under it, because a slice cannot hold a slice.
- Agreed with the lead of U-KP5QYBLBPWI2HXXB: no code here before stage P2 is on `campaign-spike`; ask before editing `campaign_client/panels.pmr` or `core/campaign_net/{rows,view}.pmr`; ask before merging back. That lead's yes of 2026-12-30: steps 1 and 2 go in as soon as P2 is on `campaign-spike`, before P4 changes `panels.pmr`; the steps for Scouting and for what the player sees (6 and 7) ask again. The new row is told only when a skill changes, and the comment that says skills never change is corrected with it.
- Claude subagents only, three at most (the owner, 2026-12-30).
- The owner's answers of 2026-12-31 (gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-30-campaign-skills/campaign-skills.answers.jsonl), with their words where they wrote any:
  - familiarity: now. "we should add inventory and gear so that the player may change and choose for themselves which gear they have equipped"
  - start: new to everything. "from rags to riches - let the player experience the full progression"
  - first campaign skill: Scouting
  - practice: every blow that meets a foe or a guard. "the quality of a strike makes for more/less experience points being awarded"
  - pace: middle
  - veteran: strong (slow_at_zero 2.2, min_multiplier 0.25, half_gain_above_neutral 20), on main
- Decisions it stands on: D-NI7THLLXTDZ7TRCR, D-UDVIVHE7ZSLQRODQ, D-7L52R77YM5E56AE5, D-4PMENRWYLJW5WRWO, D-KFSHJL3IKMMU7E5P, and the cornerstone D-JE37QJWEUEGQUURT, which is on `main` and reaches this branch with the next merge.


## Next
Hold: The owner holds the drive (2026-12-31: "hold drive after inflight work is done"). Start nothing until the owner lifts it.

Steps 0 to 7 of PLAN.md are done and merged here. Left: step 8 (starting values and pace) and step 9 (budgets on deb38, merge into campaign-spike after asking its lead, the owner's playtest sheet). campaign-spike has only records that are not merged here yet. The pictures of the new screens wait for the playtest sheet: campaign-spike/evidence/2026-12-31-skills-screens on the shelf.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-30, main at 9a2a67ab, run:observe with 20 bouts each, veteran (90, sword master) against novice (15, untried), wins 1v1 and 1v2: today's pace 19 and 0, wide 20 and 0, slow_at_zero 2.2 / min 0.25 / half 20: 20 and 10, 2.8 / 0.2 / 12: 20 and 19. Logs in bouts/unfamiliar/ beside the sheet. The same with familiarity left out (15/master for the novice), main at 33481439: 19 and 0, 20 and 0, 20 and 2, 20 and 19; logs in bouts/score-alone/.
- 2026-12-30, main at 33481439, the same tool, everybody a swordsman, against ordinary soldiers (neutral, 50), 20 fights at each of the four settings (today, wide, strong, stronger): 90 against one won all, with 25, 36, 46 and 60 of 120 health left; 90 and 120 against two won none; 15 against one won none; 25 won 4, 0, 0, 0; 35 won 7, 2, 2, 0; 45 won 7, 6, 7, 4; 70 won 19, 18, 20, 20. Logs in bouts/against-soldiers/.
- Plan review, 2026-12-30: an independent Claude reviewer, two rounds, 20 findings. 18 closed on verification; the one left open (a second player's Scouting) and three gaps (`panels.pmr` in step 1, Salt Reach in steps 3 and 4, the view test) are taken into design and plan after it and checked by the reviewers of those steps. Report in reviews/ beside the sheet.
- Review of the plan as reworked for the owner's answers, 2026-12-31: another independent Claude, four findings at medium (no limit for stopped blows, nothing that keeps what a battle taught, no bounds for counts and practice, Scouting paid again after four hours), eight below, all worked into design and plan. The same reviewer verified the fixes: all closed, five new low ones, worked in too. Report in reviews/ beside the sheet.
- 2026-12-31, campaign-spike merged in (53548766): core 725 passed, campaign client 63 passed, run by hand; the whole check follows with step 4.
- 2026-12-31, step 5 with campaign-spike at dbb4807f merged in: `mise run check` passed on 51f5bc18 and the campaign smoke on 41348ebf, which differs from it by tests alone; two independent reviews with nothing at medium or above. dp dig U-7GAW5ALDSWJXF5VK has the rest.
- 2026-12-31, steps 6 (Scouting, U-DSTGMPVJUCFZCNBT) and 7 (the screens, U-W2ZITUQZTTTQVUO2) merged in: `mise run check` and the campaign smoke passed on 452e128c, whose code is that of this branch; the independent reviews of both ended with nothing at medium or above. `dp dig` has the rest.

## Harvest
- [x] backlog: Master with a weapon asks for a deed that is truly difficult besides practice (D-4PMENRWYLJW5WRWO); say what counts as one, then give both packs a bar for it (B-AXG5GSTEM4Y3IPCO)
- [x] decision: practice belongs to the person whose body struck the blow, not to the player's seat, and a foe can teach only so much (D-64BPC5EP6OYG72SU)
- [x] decision: the battle's skill rules are read with the campaign pack and are part of its content digest (D-2TXK4K2EY54BKE2O)
- [x] learning: what is kept from a skill must be renewed by the function that raises it, since loading a save renews it anyway and hides the difference (L-O4NIMUVQSWNII557)
- [x] learning: a value that starts to change in play needs its row to the client in the same step (L-XQ2XDE6N5A66XB37)
- [x] backlog: a player chooses their own weapon (the owner wants gear of the player's own choice: B-SEXVNBOZKB3L3MEG, a slice of its own)
- [x] backlog: a parley always succeeds from 45 Persuasion up (`core/campaign_world/encounter.pmr`), so the skill stops mattering there (B-YDR73MSJPUO26LXE)
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
