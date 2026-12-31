# Plan

Stage P2 of U-KP5QYBLBPWI2HXXB is on `campaign-spike` (cd22d692) and merged in here. No step waits for the owner's answer to
`familiarity`: the design is written for "later", and "now" would come as a step of its own that adds a weapon rank to people,
the pack, the save, the row and `BattleSpec`. What the answers do decide is in step 5 (`first-skill`) and step 7 (`start`,
`pace`); an answer other than "foes" to `practice` changes what step 4 counts.

Agreed with the lead of U-KP5QYBLBPWI2HXXB: step 2 goes in now, steps 5 and 6 need that lead's yes to the order first. The
files that are shared: `core/campaign_net/{rows,view}.pmr` in step 2, the Sight tab in `campaign_client/panels.pmr` in step 5
if it is Scouting, and step 6.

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
- [ ] 4. Out of the battle: the tally in `core/net/fight.pmr`, `BattleResult`, credit in `apply_combat_outcome`. The work of
      one battle never goes over `GROWTH_WORK_MOST`, however many foes were met.
- [ ] 5. The campaign skill the owner picks: its moment of work, its credit, its effect past 100 and for a second player.
- [ ] 6. What the player sees: the aftermath lines, the skills page, Help.
- [ ] 7. Starting values and pace from the owner's answers, in both packs; the table of scores after so many fights.
- [ ] 8. Budgets on deb38.lan; merge `campaign-spike` in, tests, its lead's yes, merge; the owner's playtest sheet.

## Children
Each step from 1 to 6 becomes a task under this slice when it starts, with a coder and a reviewer who is not that coder.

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
- Step 4: `room_test.pmr` for one who fought, one who stood by, one who fell and fought on as a soldier, a blow judged after
  the soldier was let go, a crash and rejoin, and a player who leaves with the guard up; `serve_test.pmr` for the result, and
  tests on `apply_combat_outcome` for the credit.
- Packs: steps 1 to 5 also on `vale_alt`, which has one player, so what needs two is tested on `vale`.
- Budgets: `stress-big 1000 5000 10` and `bench-net --verify` on deb38.lan, after steps 2 and 5 and at the end. The
  logs of the runs go to the shelf, under `campaign-spike/evidence/`, before a worker tidies up; those of step 2 were lost. The slowest
  day is judged by the middle of about twenty runs of each build in turns, as `deb38-day.sh` in the campaign-perf folder of
  deb38.lan does it, not by how many go over 100 ms: that host gives 3 or 4 of 20 with no change at all.
- Files left alone: `git diff --name-only` of the branch's own commits.
