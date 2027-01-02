---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - In most battles of that scenario the horsemen who are sent round a flank strike it, or are not sent
  - Rides in the other scenarios strike as often as before
  - check, check:traps, net:hash, save:resume and smoke pass
---

# task/cavalry-of-a-held-back-flank-strikes

## Purpose
Whoever fights a side that holds one flank back meets its horsemen on the other flank, instead of seeing them ride about for the whole battle.

## Scope
In: what ends a ride round a flank when the plan changes, and when such a ride is ordered (`core/battle/ai.pmr`, `core/battle/ai_plan.pmr`).
Out: the way the riders take (U-A2ZA4Q63V2MYT6BS); which plan a side picks; who wins and how long battles last.

## Context & constraints
- "That scenario" is `army_refused_flank`, 45 battles of the list on the shelf.
- It changes the same file as the echelon (U-3GA2RN6YYZXIKPLZ) and the cavalry's ride (U-A2ZA4Q63V2MYT6BS) and lands after both.
- Only what is saved may decide, the same on one thread and on four and after a load.

### Origin
Promoted from backlog: B-KTKGS3CMKXVXKQ6D Cavalry of a side that holds a flank back never strikes

### Why
In the scenario where one side holds a flank back (`army_refused_flank`), its horsemen are sent round the other side's flank twice in a battle and never get there. Counted over 45 battles and 90 rides on main as of `7c6cc9ee` with the echelon's branch merged in: the first ride is ended by the plan's own change after about 30 s in every battle, and the second comes so late that the battle ends first. Whoever plays against that plan sees the horsemen ride about and do nothing.

### Done-when
- In most battles of that scenario the horsemen who are sent round a flank strike it, or are not sent
- Rides in the other scenarios strike as often as before

### Notes
- The counts and the tool are on the shelf: companies-keep-their-foe/cavalry/ (`design.md`, `counts/rides-leaves.txt`, `tool/rides.pmr`).
- It belongs to what the plans do when they change, not to the way the riders take.
- After U-A2ZA4Q63V2MYT6BS has landed: it changes the same file.


## Next
A designer finds what ends the rides and tries the mend; a coder builds it after that.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
