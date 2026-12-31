# Plan

The owner's answers of 2026-12-31 are in STATE.md and worked into DESIGN.md. Steps 0 to 3 are done and hold as they are.

Agreed with the lead of U-KP5QYBLBPWI2HXXB: steps 6 and 7 need that lead's yes to the order first, and so does the merge
back. The files that are shared: `core/campaign_net/{rows,view}.pmr` in steps 4 and 5, `campaign_client/panels.pmr` in steps 6
and 7.

## Steps
One after another, one coder at a time: they meet in `encounter.pmr`, the save, the digest and `BattleResult`. Step 3 was
done before step 2, since both need only step 1.
- [x] 0. Design and plan reviewed by an independent Claude; the owner's sheet out and watched.
- [x] 1. One list: `battle_skill` on a pack's skill, the battle's skill rules read with the pack and in the content digest, no
      cap, no factors; the highest Scouting kept; both packs, both help pages, the bench's made land, `world_create`, the save.
      Outcomes change only where a cap or a factor did something.
- [x] 2. The function that raises a score, its cause, what it renews, the state digest, the save, and the row that tells a
      company's seats. Nothing in play calls it yet; the tests do. When a score rises the highest Scouting is raised with a
      `max`, never by a scan. A save refuses a score above `SCORE_MOST`, so a test shows that 10,000 battles of the most
      work that one may count, at the fastest pace a pack may set, stay below that.
- [x] 3. Tidying from the review of step 1, then into the battle: the connected players' people from `core/campaign_net/host.pmr` into `BattleSpec` and over its wire,
      fixture and assignments in `BuiltBattle.build`.
- [x] 4. Out of the battle: the tally by person and weapon in `core/net/fight.pmr` and its save, `BattleResult`, `foe_work` and
      `stopped_part` in both packs, credit in `apply_combat_outcome`. The cause of a battle says blows landed, blows stopped
      and foes felled, in place of foes met, with bounds of their own. What was learnt is kept with the aftermath, in its
      digest, save and row, so that step 7 only has to draw it.
- [x] 5. Familiarity: practice for each kind of weapon on a person, the bars in both packs, the rank, the digest, the save, the
      row to the company's seats, what was practised in the aftermath, the ranks in `BattleSpec` and over its wire. `familiar_rank`
      goes, and D-O6FWF2GJDJIBYTJA takes the place of the decision before it.
- [x] 6. Scouting: its moment of work, once a day for each party met, its credit, its cause in the save, the digest and the row,
      and the company sees with the best eyes in it.
- [ ] 7. What the player sees: the aftermath lines, the skills page with scores and ranks, Help. The picture test covers a
      missing last cause from here on. Built on the pages that stage P4 of U-KP5QYBLBPWI2HXXB brings to `panels.pmr`, which goes
      first (agreed with its lead, 2026-12-31); in `build_ledger_body`, `build_aftermath_modal` and `build_help_body`.
      Ranks and kinds of weapon have ids and no names to show yet, in `content/battle/skills.json` and in the packs. The next
      rank is the first entry of `weapon_ranks` above the practice. Help says nothing of ranks yet.
- [ ] 8. Starting values of 10 to 15 in both packs, and the pace: measure how much of the foes' health one seat takes in a
      campaign battle, with the seat played by the net bench's bot, which strikes whenever it can and guards against what it sees
      (`bench/net/melee_run.pmr`), beside what an ordinary soldier in the same place takes, set `foe_work` by it, and keep the table of scores and ranks after so many battles. Show that a company
      which starts so can get through its first days.
- [ ] 9. Budgets on deb38.lan; merge `campaign-spike` in, tests, its lead's yes, merge; the owner's playtest sheet, which asks
      among other things whether the factor should slide between ranks and whether guarding should teach. It also tells the owner
      that a band from which the company withdrew can be met again after four hours, with its standing men whole, and teaches
      anew: Scouting has a limit of once a day for the same reason, blows have none.
      `campaign-spike` was merged in once already with step 5: blows by contact are tallied too, and a room's saves are of
      version 34. Should main take that number, the merged form takes the next one free.

## Children
Each step from 1 to 8 becomes a task under this slice when it starts, with a coder and a reviewer who is not that coder.

## Verification
- Step 1: a pack whose skills name a battle skill twice, never, or wrongly is refused; a witness with Scouting above 100 is
  found at the distance they see.
- Step 2: a property test that every step is above nought and smaller than the one before, up to 300; two worlds with the same
  growth, one of them saved and loaded in between, have the same digest after several days; the picture test with growth in
  its random play; the view test that no seat outside the company gets the row, with one player's character taken out of the
  company first, since every player starts in it.
- Step 3: a spec is sent through its wire form and built on both sides, and the world's time between blows is compared with
  what the client's resolver says (as `client/served_test.pmr` does); with only seat 1 connected, seat 1's person is the one
  in the battle; a taken-over soldier is neutral.
- Step 4: `room_test.pmr` for one who fought, one who stood by, one who fell and fought on as a soldier, a blow at
  one who had already fallen, a crash and rejoin, a player who leaves in mid-swing, and a room saved and resumed; a foe felled
  alone sums to 1 with a quick weapon and with a slow one; a hundred blows at one raised guard sum to 1 and no more;
  `serve_test.pmr` for the result, also after a withdrawal; tests on `apply_combat_outcome` for the credit and its cap, for a
  battle without work, which changes nothing and does not stop the game, and for a second battle in which somebody learnt
  nothing: the aftermath does not show them the gain of the first. The most blows there can be go through save and row, also as the sum of two weapons
  of one skill. With seat 0 empty and seat 1 filled, seat 1's person gets the credit: a person's number is not their seat's.
- Step 5: a person who only ever used the spear is untried with the sword; the world's time between blows for a seat follows
  its rank, on the host and in the client's resolver; a pack whose bars name no rank, fall, come out of order or pass `PRACTICE_MOST` is refused; practice stops there, and
  the save and the row take it;
  the row reaches no seat outside the company.
- Step 6: a meeting seen first teaches more than one seen second, a character who is not with the company learns nothing (the
  test takes them out by hand, since nobody can leave in play), the same party met twice in a day teaches once and again on the
  next, and
  a second player with the better score widens what the company sees, also after a save and a resume.
- Packs: steps 1 to 6 also on `vale_alt`, which has one player, so what needs two is tested on `vale`.
- Budgets: `stress-big 1000 5000 10` and `bench-net --verify` on deb38.lan, after step 6 and at the end. The
  logs of the runs go to the shelf, under `campaign-spike/evidence/`, before a worker tidies up; those of step 2 were lost. The slowest
  day is judged by the middle of about twenty runs of each build in turns, as `deb38-day.sh` in the campaign-perf folder of
  deb38.lan does it, not by how many go over 100 ms: that host gives 3 or 4 of 20 with no change at all.
- Files left alone: `git diff --name-only` of the branch's own commits.
