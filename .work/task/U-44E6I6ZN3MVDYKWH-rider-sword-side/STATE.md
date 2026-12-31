---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR
  - agent2's lead
created: 2026-12-31
success_criteria:
  - A sword rider who rides straight at a man has him on the sword's side; lancers, and a rider with the man already to one side, ride as before, each held by a test
  - A battle saved at any tick, a rider in the middle of his charge among them, comes back with the same digest and plays on the same, held by a test that fails when the chosen side is left out
  - Against a foe who rides, lancer or sword rider, he strikes no less in a bout of 60 s than on main; where he does, the cause is known and written down for the owner
  - Tests notice a wrong sign of the lead across either axis, a side not chosen anew when the foe changes, and a lead that takes no account of a foe who rides to meet him
  - A man on foot who walks toward the sword hand is reached at least as often as on main at 1.2, 1.6 and 2.0 m/s
  - mise run check, net:hash, save:resume, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass; the sim gate stays within its limits
---

# task/rider-sword-side

## Purpose
A bearer who rides at a man with his sword passes with the man on the side the sword is on. The owner asked for it on drive-calls' mounted-bearer-again ('Yes, and mend the fault right after', 2026-12-30). Split from U-3YBTGW5EPMWV2GNU, whose review found the drawn guards sound and this half not: the side he chose is missing from a save, and the place he aims for is wrong when the foe rides too.

## Scope
In: the side a sword rider takes in his charge and beside his foe (`glancing_pass_face`, `takes_on_right` and `ride_beside` in `core/battle/sim.pmr`), the place he aims for, the field `World.charge_right` and its place in the save, and their tests.
Out: how he is drawn (`U-3YBTGW5EPMWV2GNU`); how lancers ride; his blows through the horse (B-6YYQYAJUYNFN4I66).

## Context & constraints
- Branch `rider-sword-side` in `gpc21:/scratch/agent2/horse-and-sword/rider-sword-side`: the three riding commits of `mounted-guard-clear` (`21cf7a31`, `855f9bb5`, `74db5082`) on main. Together with `mounted-guards` it is the reviewed tree to the bit.
- The review (2026-12-31, scripts, logs and `var_lead.patch` in `gpc21:/scratch/agent2/horse-and-sword/U-3YBTGW5EPMWV2GNU-review1/`):
  - `charge_right` steers the charge and is in the digest, but not in the save: `test_save_v20_mid_charge_resume_parity` fails; of 107 saves of a battle, 11 to 53 came back unlike, and 4 to 20 of those played on otherwise within 90 ticks. `save:resume` does not see it, since no such rider is in the middle of a charge at its ticks.
  - The lead is the way to the foe over the rider's own top speed, as if the foe stood or walked. Head-on against a rider he swings 50 degrees aside and passes 1.2 m off. In 288 staged bouts of 60 s, blows home on a lancer: main 3.55, now 2.21, with the closing speed 3.66; on another sword rider: main 8.30, now 6.79, with the closing speed 6.93, cause not known. In 20 whole battles it does not show (on riders: main 100, now 152; on men on foot: 556 and 542).
  - No test notices a wrong sign of the lead's x part, or a side not chosen anew when the foe changes.
- What holds and must stay: a man who walks toward the sword hand is reached in 100, 88 and 71 % at 1.2, 1.6 and 2.0 m/s (main 67, 54, 42), and over a bout of 60 s he strikes him as often as on main or more.


## Next
Built and under review by someone fresh, with every gate running on `ee186e54` (main merged in). Then it lands.

## Evidence
By the coder, on `92c43d53` (scripts and outputs in `gpc21:/scratch/agent2/horse-and-sword/U-44E6I6ZN3MVDYKWH-coder1/`):
- Sword's side, others as before: tests; with lances only, two battles of 5,400 ticks and one of 1,800 have main's digests.
- Saves: the side is read from the line he charges along, which was saved already, so there is no field for it. A test saves on every tick of a charge, 67 and 43 saves, and plays each on for up to 60 ticks; in `coop`, `tactical_flank` and `army_asymmetric` 540 saves, 151 with a sword rider in mid-charge, none unlike.
- Blows home per bout of 60 s, main and now: lancer 3.48 and 3.49; sword rider 8.38 and 7.22 (864 bouts each, standard error 0.05 to 0.08); on foot straight on at 1.2 / 1.6 / 2.0 m/s 11.32 / 10.63 / 8.49 and 11.23 / 10.90 / 8.83; on foot toward the sword hand 10.14 / 5.80 / 0.31 and 12.03 / 10.48 / 6.30.
- Why fewer on sword riders: on main half of the pairs aim for the same side of the field, ride into one another and both hit. Now they pass at about 1 m; where a blow goes is fixed as the swing starts, so the foe is 65 to 73 degrees aside as it falls, and its arc reaches 60.
- A man on foot toward the sword hand is reached in 100 / 90 / 73 % of rides (main 70 / 50 / 43).
- 16 breakages, each caught by a test; the crush and `tactical_flank` take as long as on main (deb38, clang).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the side of a charge is read from the line he charges along, on every tick; nothing is kept or saved for it
- [ ] learning: a program built by hand outside the `mise` tasks is built with gcc, since `CC` is empty there, and showed a branch 5 % slower that clang shows as fast as main
- [ ] backlog: aim the blow of a charge at where the foe will be as it falls. In 288 bouts it gave 8.79 blows home on sword riders and 5.79 on lancers (main 8.38 and 3.48), so it makes him much stronger against lancers; untested on men on foot and by eye. Needs the owner (balance)
