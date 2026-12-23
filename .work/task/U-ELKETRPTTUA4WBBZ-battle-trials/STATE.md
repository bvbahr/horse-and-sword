---
phase: execute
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
A coder builds it on the branch battle-trials; then an independent look, the figures beside the old scripts', and the merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
