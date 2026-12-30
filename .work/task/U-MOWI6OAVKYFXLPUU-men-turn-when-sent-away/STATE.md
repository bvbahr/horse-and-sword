---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - In a company that is ordered to a place and must wheel first, a man whose place goes back farther than a value in the content turns about by the rules and walks forwards; nobody there walks backwards farther than that
  - 'He turns once and turns to the front once, for the last part of the way: nobody turns about and round again within a second more often than on main'
  - A company that wheels to face a foe, one that stands and one that fights keep their front as on main, and a man with a foe in reach faces that foe
  - The owner has seen the wheel before and after, and is content with it
---

# task/men-turn-when-sent-away

## Purpose
A company that is sent to a place far behind it wheels round first, and the men on the side that swings back walk backwards for up to 39 m and 33 s. The owner wants them to turn about, by the rules as well as in the picture (2026-12-31, `turn-by-the-rules` on drive-calls/2026-12-30-company-wheels).

## Scope
In: the turn in `core/battle/{drill,world,sim}.pmr` beside what `formation.shifting` does, one value for the distance in `content/battle/drills.json`, tests, a clip for the owner.
Out: companies that wheel to face a foe; making men look round for a near foe while they march; how the walk looks (B-3O7JT6FMEA5XVGV7); the commander's to and fro (U-SY7MA7DRQS3ACERA).

## Context & constraints
- The rules turn men the way they go in one case already: `formation.shifting`, a company sent a short way back or sideways (`core/battle/sim.pmr`, after a raised guard and a wrap have had their say; D-R2I3PI5SLS7CJUJK).
- A company under an order to march knows the angle it has left to turn (`core/battle/drill.pmr#step`), so a man's way is that angle times his distance from the middle. Take the way his place moves, not his own speed, or he flickers.
- The owner was told the price: a man who has turned his back sees no blow coming and wards none while his company marches away, as in any that marches away today.
- What would make it large: a memory for each man (a field in the save), men who look round for a near foe, and the push between men, which depends on their face (`sim.pmr`, the spacing), so measure how far men lag behind their places. The reviewer's list is in `review.md` beside the sheet.
- The two tests of the dropped branch `steps-back-again` only ever looked at the first company: look at a man of the second, with the first doing the opposite.
- Other branches change `sim.pmr` now (`mounted-bearer-sword`, `player-rewind-contact`).


## Next
Waits for a free worker (three run). Then a coder, a review, the gates, and the clip for the owner before it lands.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
