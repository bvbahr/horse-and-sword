---
phase: finalize
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - 'With contact_hits on, tests show each rule of D-ENMXGY6ZVKDLQPSP on a blow in sim::resolve: a shield at rest blocks; an idle, winding or striking weapon blocks; a comrade''s body, shield, weapon or horse stops the blow with no damage, no riposte, no reaction and no halted horse; a blow that starts inside anything is stopped with no damage; an open body is hit on the tick of the touch'
  - 'A blow lands at most once, whatever happens to it: a spent blow never lands by the lookup, and a live reload or a new weapon under a blow that has struck leaves it spent or calls it off, each with a test that fails on today''s code'
  - An unblocked head-on spear hit stops a horse and a blocked one does not; a blow at an avatar whose host judges it goes to at_avatars once, with the strike tick of its touch; foresee_stops tells of the stop that contact will bring, or says plainly why it cannot
  - With contact_hits on, a crush of at least 600 ticks is bit-identical on 1 and 4 threads, and a battle saved and restored in the middle of a strike is bit-identical to the one never saved
  - With contact_hits off, net:hash and every battle digest are those of main
  - mise run check, pomar check for linux, macos and windows with --deny-warnings, pomar fmt --check, check-line-starts, reuse lint --lines and dp check pass
---

# task/sim-contact-resolution

## Purpose
With `contact_hits` on, decide an AI soldier's blow by the first thing the drawn weapon touches, on the tick it touches it, instead of by the lookup of target and guard.

## Scope
In: `core/battle/sim.pmr` (`resolve`, `foresee_stops`, and where `steer` picks the victim of a blow), what `core/battle/world.pmr` needs for it, `core/battle/sim_test.pmr`, and the tests of saves and threads that prove it.
Out: a player's own blows, the rewind and what the host judges at an avatar (Task 5, `core/net`); how clients draw a stop (Task 6); turning `contact_hits` on, its balance and its cost gate (Task 7).

## Context & constraints
- The design is the shelf's `m2-drive-handoff/s-contact-hits-plan-REPORT.md`: §1.2 (the four rules and the table of what a first touch does), §2.3 (the spear and the horse), §3.1 (the order of a tick) and Task 4 in §4.2 and §4.4. It speaks of Save v30; the state is in v31, and `core/battle/strikes.pmr` already finds the first touch into `w.touch`.
- `D-ENMXGY6ZVKDLQPSP` sets the rules, `D-2YLXXFG42LOA5CWF` the horse, `D-LNJPTNUS33QTGKEP` what a spent blow owes an edit.
- `steer` still sets `w.blow` by the lookup at the end of the wind-up without asking `spent`; with contact on nothing may land by it, or a spent blow lands twice.
- `world::retune` and `world::arm` clear `spent` while a blow still winds up, and a test in `core/battle/world_test.pmr` expects it of `retune`: the same second strike that the save no longer allows.
- Three owner calls take the design's default and go on the sheet of Task 7: only an active guard earns a riposte, a comrade who stops a blow does not flinch, and any unblocked hit of the spear on horse or rider can stop the horse.
- The mounted sword (`U-FBXKSOR4MSQDLKQC`) also changes `core/battle`; whichever lands second merges.

## Next
Built on `sim-contact-resolution` (`4b12095e`), all gates passed there; one independent review is running. Then merge main in, gates, land. It lands with the flag off whatever the owner answers on `drive-calls/2026-12-30-contact-in-a-crush/`, which is about a rule and goes into a task of its own.

## Evidence
- Landed as `59ba55fa` (tested as `93189209`); every gate passes there: check, pomar for the three systems, fmt, line starts, reuse, dp, net:hash (1 and 4 threads agree).
- Rules, criteria 1 to 3: `core/battle/contact_blows_test.pmr` (12 tests), `world_test.pmr`, `core/net/{room,session}_test.pmr` and the save's tests. The coder's 34 breakages are caught, and 21 of the reviewer's 28; of the rest three change nothing, two are the untested slot, one waits for Task 5 and one is older than this.
- The independent review approved. Its audit followed about 104,000 blows in 11 battles, six of them disturbed by take-overs, swaps, reloads and resumes: none landed twice or got lost, and health matched the touches to the bit.
- 1 and 4 threads and battles resumed every 40 ticks agree at every tick in four scenarios; with the flag off 67 checkpoints of digest, arrays and save bytes are those of `4d04ca27`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: nothing foresees the stop of a soldier's blow by contact; a cocked blow let go is never shorter than its strike; every touch of one tick lands
- [x] learning: in a dense press what a blow starts inside decides nearly all of them, so count what blows meet before judging balance
- [x] decision: point the ref of D-LNJPTNUS33QTGKEP at core/battle/world.pmr#refit_spent_blow
- [x] backlog: a reload that changes the strike under a blow that has not struck yet can start its sweep late, so a start inside counts as a hit
