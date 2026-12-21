---
phase: finalize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - agent (lead has-lead-2)
created: 2026-12-21
success_criteria:
  - The host re-clamps a mounted striker's believed facing to its horse's heading within the torso turn; a test shows a rider's blow behind it misses
  - Client and host take a rider's heading the same way (the host's rule, body_turns_mps), so an honest rider is never refused
  - Tests cover the host's stance pace cap and the mounted clamp
  - 'The smoke strike step is deterministic: its avatar cannot be reached during the script, and it asserts the host''s verdicts came back (hit + stopped + missed >= 1)'
  - t-strafe-stance's Evidence carries only current numbers
---

# task/strafe-rider-judge

## Purpose
Close what the strafe stance's review left open: a rider's blow bounded by its torso turn on the host, and a smoke strike check that cannot flake

## Scope
In: the judge's torso bound on a rider's believed facing; the client taking a rider's heading as the host does; tests of the host's stance pace cap and mounted clamp; a deterministic smoke strike step; the stance task's Evidence.
Out: the arc at release and soldiers' turn rate (settled by the owner on the strafe sheet); kill pace.

## Context & constraints
The host already caps a stance's pace and clamps a mounted avatar's face to the horse's heading (`sim::steer_agent`); the judge bounds a blow's face to the history's within `trust_deg`, which after the torso clamp left a rider's believed facing at heading plus or minus twice the torso turn. The heading is the horse's velocity heading above `body_turns_mps` (battle content). Smoke runs on a virtual display and must not flake under load; net:hash and save:resume stay bit exact.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Judge: `core/net/fight.pmr judge_blows` re-applies `melee::face_within(face, heading, torso_steps)` to a mounted striker's believed facing. Test `room_test test_a_riders_blow_misses_what_is_behind_it` (fails with the clamp removed: the blow says 84 steps, the horse goes east, the enemy stands at 120 steps).
- Client: `avatar::Avatar.horse` takes the horse's heading each predicted tick from its velocity above the battle content's `body_turns_mps`, as the host does; the stance reads it (no longer the drawn heading with render's `turn_above_mps`).
- Tests: `test_a_footman_in_its_stance_goes_no_faster_than_the_stance_allows` (cocked and guarding, 40 ticks flat out) and `test_a_riders_face_stays_within_the_torso_turn_of_its_horse` (heading follows the horse north; a camera looking behind turns the face no farther than the torso); both fail with the cap and the clamp removed. pomar test core 48 passed.
- Smoke: the strike step has its own server (`--hosting strike_apart`, battle `strike_apart`: two armies of 75 stand 200 m apart, both on the `stand` doctrine), so nothing reaches the avatar; the step passes only if hit + stopped + missed >= 1 verdicts came back. Five smoke runs alongside `mise run check`: all five exit 0, each strike client 5 blows struck, 5 missed, 0 at the avatar; the check passed too.
- net:hash tick 1200 0x9cb2276918320d0c, 1 and 4 threads agree (unchanged); save:resume 300 of 300 ticks, save 2410012 bytes at tick 2715.
- t-strafe-stance's Evidence now carries only current numbers (save 2410020, net:hash alive note, smoke line).
- Merged to main as 633d676 (2026-12-21) after an Opus review, one fix round, a verification and the split-out t-strafe-rider-judge's review ('ready to merge'). On merged main: mise run check (core 48, client 44 passed), smoke rc 0 (the strike step: 5 blows struck, 5 ruled), net:hash tick 1200 0x9cb2276918320d0c alive 5024 with 1 and 4 threads agreeing, save:resume 300/300 at 1 and 4 threads, saves at tick 2715 of 2410012 bytes. Log: gpc21:/scratch/agent2/horse-and-sword/U-GGWU2ML3XZ2VJDAA/merge-main.log.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-21 built: judge torso bound, client horse heading, stance tests, strike_apart smoke step
- 2026-12-21 initialized
- 2026-12-21 phase initialize → execute
- 2026-12-21 phase execute → finalize
