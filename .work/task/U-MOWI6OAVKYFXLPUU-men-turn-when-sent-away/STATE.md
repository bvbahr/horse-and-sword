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
awaiting: owner
awaiting_since: 2026-12-31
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
Hold: The owner's answer on drive-calls/2026-12-31-men-turn (turn-when-sent-away)

Awaits the owner's answer on the shelf's `drive-calls/2026-12-31-men-turn/men-turn.ask.json` (`turn-when-sent-away`; reviewed, `review.md` beside it). On a yes `7ee12119` lands (branch `men-turn-when-sent-away`; merge main and check again first).

## Evidence
By the coder on `5039f6bc` (probes, logs and films in `gpc21:/scratch/agent2/horse-and-sword/U-MOWI6OAVKYFXLPUU-coder1/`):
- Longest walk straight back on a march with no foe near, main and now; every company arrives when it does on main: 40 m to the rear 30.17 and 0.48 m; the same, then the old front 33.73 and 0.51; 30 m to the side 11.41 and 2.08; 60 degrees aslant 5.02 and 1.98; an order replaced half way 18.86 and 2.07; `army_refused_flank` 30.10 and 2.14.
- 294 marches a company (0.5 to 45 m, 7 bearings, 6 facings), turns of more than 90 degrees and back within a second, main and now: 75 men 25 wide 202 and 93, 75 men 10 wide 184 and 140, 240 men 817 and 398; no single march has more than on main. Longest walk back 62.58 and 2.56 m, 22.63 and under 2.2, 62.59 and 3.63.
- What stays over the 2 m of the content and a tenth: on short marches to the rear men whose place moves slower than 0.35 m/s keep their front, as on main, and at most 14 walk 2.3 to 3.6 m back; with about half a turn left at the goal 9 or 10 of 240 walk about 2.25 m.
- The front to a foe near by: with a foe's company within 26 m nobody turns about in the wheel at the goal, and the dead of 14 seeds are main's to the man in five staged cases (4 m march and foe at 10 m: 212 and 215, left and right). The price of being sent away with a foe close by is below.
- Ten shipped battles end in main's exact state; one thread and four agree; a step costs 3.136 ms in the crush (main 3.117), 0.640 in the battle (0.632), 0.665 during the wheel (0.655), on deb38.
- Verified by the reviewer on `251c9ef4` (`gpc21:/scratch/agent2/horse-and-sword/U-MOWI6OAVKYFXLPUU-review1/`): turns and back within a second over 294 marches of their own are none for all three companies, as on main (307, 222 and 969 before the mends); 36 staged fights of 10 seeds with a foe near are main's exactly; 7 shipped battles of 3 seeds have main's digests; 3,120 ticks after 153 saves in the middle of a wheel differ nowhere, one thread against four; where every company is sent off every 5 s a tick takes 1.591 ms with 5,040 men (main 1.509).
- Longest walks back left, by the reviewer: 4 of 1,200 random marches go over 2.2 m. They are short ones to the rear, 9.8 m at 174 degrees off the front (22 men of 240, up to 3.26 m) and 14.2 m at 162 (16 men, up to 4.29 m), not sideways ones as was written here first; each is main's own on the same march. A company of 240 told on its way to change its shape, or that loses half its men there, goes over it in 25 of 27 marches, at worst 14 men up to 5.17 m; on main in all 27, up to 118 men and 33.6 m. Over all three companies it is 50 of 81, on main all 81.
- By the coder on `7ee12119`, after the last mend (a foe about 26 m off turned men to and fro in the wheel at the goal): quick turns with a foe near, 180 staged cases each, main, before and now: he stands 0, 284 and 0; he comes on 132, 334 and 132; he moves 1.5 m to and fro 0, 437 and 0. Over two more bearings and two more foes, 2,160 cases where he does not come on, 99 on main and 141 now: 38 of the 42 more are in 8 cases aslant, where the foe goes back out over the line within half a second. Of 300 short marches with no foe, 4 have 1 to 13 more than main; the 294 marches together have fewer in every company. So the second criterion is not met to the letter; the sheet says so.
- The price of being sent away with a foe 5 or 10 m off, eight cases of 75 men, 40 seeds each: 158.8 of 600 dead at 20 s, on main 146.6 (+12.2 ± 0.8). The foe loses nobody, on main or now.
- 21 shipped battles (7 scenarios, 3 seeds) end as on main, and the film's battle is the same.
- Gates on `251c9ef4` (`gpc21:/scratch/agent2/horse-and-sword/U-MOWI6OAVKYFXLPUU-lead/gates-251c9ef4/`): all 13 passed. On `7ee12119` check, net:hash, save:resume, pomar for the three systems, fmt, line starts, reuse and dp check pass; the smoke waits its turn on deb19.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: how far back a man's place will go is foretold by playing the company's march ahead by the rule it marches by, once a company, with nothing kept for each man
- [ ] learning: two worlds made from one `Content` share its drills, so a test that changes a drill for one changes both
- [ ] backlog: on a few short marches to the rear, and when the shape of a company changes on its way, up to 23 men walk 2 to 5 m back; about 1 m of march with half a turn left can turn a dozen men to and fro; a second foe nearer than the one faced may go unnoticed by up to 6 m; a small spread in when the men of a company turn; men in a wheel who face a foe that walks far back
