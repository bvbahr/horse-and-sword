---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-23
success_criteria:
  - One mise task runs battles without players on the shipped content and says how many of one troop equal a hundred of another, and how one side fares with a change of content the other lacks
  - 'It gives the figures of the scripts it replaces: 100 retainers worth about 179 levies at 2.9 of armour, and a side without shields losing about a tenth more, within the spread of the seeds'
  - It finishes in about a minute on 16 cores, prints the spread beside each figure, and check passes
---

# task/battle-trials

## Purpose
The tiers and every later change of combat are tuned by battles the machine fights alone; the scripts that run them lie in scratch, where they were written twice in a day.

## Scope
In: a program in bench/trials in pomar, a mise task that builds and runs it, the trials as content under content/bench; the two kinds of trial below.
Out: a limit that passes or fails, running it in check or before a merge, players in the battle, a new battle to fight in.

## Context & constraints
- A trial of worth: foot of troop A against foot of troop B on the co-op field, A at several shares of B's number, each side in turn and several seeds; 100 of A equal the number of B at which the mean margin (share of A left less share of B left) crosses nothing. The rabble and the guards need 150 to 200 a step (U-UM3NY6QCEVFUO56I).
- A trial of lack: one side goes without a named item, each side in turn and several seeds; its fallen against the other's 20 s and 60 s after the first fallen, and both sides alike as the control.
- Which troops, shares, seeds and items is content, how a trial is fought and reckoned is code. Another content folder can be named, so a value is tried by a changed copy.
- A figure holds for the combat it was run in (L-5CV3Z6RFD5GP4DI7), so it is printed with its spread and the seeds, and never kept as a limit.
- The scripts it replaces: gpc21:/scratch/agent2/horse-and-sword/U-MIH6FXRB2M275AK6/trials (worth, table.txt holds the figures) and gpc21:/scratch/agent2/horse-and-sword/U-UM3NY6QCEVFUO56I/trials-no-shield (lack). They go when this closes.
- Support work: it unblocks the trials of U-UM3NY6QCEVFUO56I, which waits for the owner's choice of looks.


## Next
Merge, harvest, close; then the old scripts, the worktree and the branch go.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on the branch battle-trials (368010d, 7ebbcac; 2026-12-23): mise run bench:trials runs both shipped trials in 53 s at a load of 40, at most 8 battles at once. 100 retainers equal 179 levies (177 to 180), all 32 battles as in the old script's rows. A side without shields loses 1.11 times as many after 20 s (1.03 to 1.17) and 1.08 after 60 s (1.04 to 1.11); on 81c7bdb it gives all 18 rows of the old script (1.09 and 1.09), and mail's step from 2.5 to 2.9 is the whole difference. mise run check passes.
- Independent review of 7ebbcac (Opus, 2026-12-23): the battles are right (32 and 18 rows equal to the scripts', a troop against itself gives 100, two runs at once agree). Three mediums in what is printed or refused: a figure for an item nobody on the field holds, a range that leaves out the error of wide steps between shares (177 with close shares, 179 shipped, 143 at 20 and 100), and an output that does not say what it ran on. One fix round, then a look at the fixes alone.
- Fix round (b93914c, 830dcc5; 2026-12-23): all findings done; the shipped trials give the same 32 and 18 rows, 41 s with the build at a load of 27. An item nobody on the field holds is refused, also one only a captain holds, since a trial has no players. The output names the content with its digest, the scenario, the seeds and the shares the figure lies between. mise run check passes.
- The fixes looked at alone by the same reviewer (2026-12-23): merge, all eight findings settled, two nits left (a refusal can name an entry of the copy; a margin that only crosses downward reads as no crossing). Seven trials gave equal rows on 7ebbcac and 830dcc5, and the count of holders was worked out again from the draw's formula for five items.
- On main (285cdc8, 2026-12-23): mise run bench:trials gives the same rows in 52 s, 54 s with the build, at a load of 29 to 44.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning (L-BVZMMVXKEBYLNDCQ): a trial of worth is read off a straight line between two shares, so shares far apart move the figure while the range over seeds stays tight (177 with shares 54/56/58, 179 at 50/60, 171 at 40/70, 143 at 20/100)
- [x] learning (L-5CV3Z6RFD5GP4DI7): the cost of no shield moved from 1.09 and 1.09 to 1.11 and 1.08 with the mail's 2.5 to 2.9 alone
- [x] backlog: dropped; the two nits of the last look cost nothing with today's content
