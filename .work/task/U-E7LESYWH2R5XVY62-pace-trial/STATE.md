---
phase: finalize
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
Done; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, a9a93f2: mise run bench:trials pace-four-tiers and pace-coop, four seeds each. coop: the end 129 s after the first fallen (127..131), 1084 fallen at 60 s, 12.8 % of blows stopped. four_tiers: 74 s (73..75), 566 fallen at 60 s, 15.1 % stopped. A battle nobody decides (spar) is named so and gives no length.
- The four older trials print what they printed before; net:hash gives its three hashes, save:resume, smoke and check pass; nothing under core/ changed. The count: a dictated fight must give 5 landed and 3 stopped, and a broken counter gives 18 of 30; on a four_tiers battle the landed blows and the fallen equal those of the thrown-away tool.
- Reviewed by the lead, 2026-12-24: nothing above low. A soldier's wind-up ends in one place (sim.pmr#steer_agent), so no blow is missed or counted twice.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
