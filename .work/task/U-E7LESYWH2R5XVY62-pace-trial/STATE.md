---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - mise run bench:trials has a kind of trial that fights a scenario as it stands and prints, over its seeds, the seconds from the first fallen to the end, the fallen after 20 s and 60 s, and the share of blows that were stopped
  - each figure comes with its range over the seeds, and a battle nobody decided is named as such
  - the trials there are print what they printed before, and the battle's hash is unchanged
---

# task/pace-trial

## Purpose
How long a battle lasts and how many blows are stopped is asked at every change of the melee, and each time it was measured with a tool that was thrown away. The next to need it are s-m2-gates and the playtest, which judges whether a big battle's length is right.

## Scope
In: a third kind of trial in bench/trials and content/bench/trials.json, and the trials of the battles whose length we judge.
Out: the sim's rules, numbers of balance, any gate on the figures: they inform, the owner judges. The rest of B-GU2OQK5L3A2AXWPY.

## Context & constraints
- Support work: it unblocks s-m2-gates and s-playtest-2.
- bench/trials already fights battles side by side without players and times those of worth from the first fallen to the end (bench/trials/fight.pmr).
- L-JIX3YLWBRYY44YFF: net:hash's battle barely fights. L-BVZMMVXKEBYLNDCQ: a battle is judged by the game's own end, with several seeds.
- PR 11 changes much of core/battle; what this task needs there stays as small as can be.


## Next
A coder builds it on the branch pace-trial; then an independent review, then merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
