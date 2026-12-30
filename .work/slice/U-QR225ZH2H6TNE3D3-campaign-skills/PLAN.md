# Plan

Stage P2 of U-KP5QYBLBPWI2HXXB is on `campaign-spike` (cd22d692) and merged in here. Step 1 is the same whatever the owner
answers to `familiarity`; step 2 waits for that answer. Agreed with the lead of that unit: steps 1 and 2 go in now. Steps 5
and 6 need that lead's yes to the order first. The files that are shared: step 1 (the
skills table of Help in `campaign_client/panels.pmr` reads the cap, and `campaign_client/picture_test.pmr` sets a factor),
step 2 (`core/campaign_net/{rows,view}.pmr`), step 5 if it is Scouting (the Sight tab in `panels.pmr`) and step 6.

## Steps
One after another, one coder at a time: they meet in `encounter.pmr`, the save, the digest and `BattleResult`. Step 3 needs
only step 1, so it goes before step 2 for as long as `familiarity` has no answer; "now" would add a rank to what it carries.
- [x] 0. Design and plan reviewed by an independent Claude; the owner's sheet out and watched.
- [x] 1. One list: `battle_skill` on a pack's skill, the battle's skill rules read with the pack and in the content digest, no
      cap, no factors; the highest Scouting kept; both packs, both help pages, the bench's made land, `world_create`, the save.
      Outcomes change only where a cap or a factor did something.
- [ ] 2. The function that raises a score, its cause, what it renews, the state digest, the save, and the row that tells a
      company's seats. Nothing in play calls it yet; the tests do. When a score rises the highest Scouting is raised with a
      `max`, never by a scan. A save refuses a score above 1,000, so a test shows that 10,000 battles at the fastest rate a
      pack may set stay below that.
- [ ] 3. Tidying from the review of step 1, then into the battle: the connected players' people from `core/campaign_net/host.pmr` into `BattleSpec` and over its wire,
      fixture and assignments in `BuiltBattle.build`.
- [ ] 4. Out of the battle: the tally in `core/net/fight.pmr`, `BattleResult`, credit in `apply_combat_outcome`.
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
- Budgets: `stress-big 1000 5000 10` and `bench-net --verify` on deb38.lan, after steps 2 and 5 and at the end.
- Files left alone: `git diff --name-only` of the branch's own commits.
