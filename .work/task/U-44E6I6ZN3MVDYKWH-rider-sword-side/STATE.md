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
With its coder: the save, the lead by the closing speed, why two sword riders miss each other more than on main, and the tests. Then a review by someone fresh, the gates and landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
