---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - each point above is built, decided or dropped in s-melee-in-client
  - 'Directional melee runs in the shared tick on both the single-threaded and threaded paths: every blow has a wind-up and a direction, each agent holds a guard, avatars and agents are resolved one way (D-FS6BUG4M7H6CJYBH), the state is in the save and the snapshot codec, and the 1- and 4-thread hashes agree'
  - Under M0's link on loopback (100 ms round trip, 20 ms jitter, 1 % loss) the client shows its own swing in the frame its input is read, a blow's result within 2 frames of the blade landing on its screen at p99, and the defender's own block at once (D-FGZVB444O5T66XOK)
  - Wind-ups, their direction and guards read on screen at the play camera's distance, shown in screenshots
  - The sim stays within 8 ms at p99 on deb19 at 1 thread on crush, and the snapshot size and the host's snapshot time with melee state are measured
  - 'The owner''s feel sheet is on the shelf with the measured numbers: input mapping, number of directions, telegraph legibility, wind-up length, the agents'' read chance and direction weights, the kill pace against today''s, and the crowd correction'
---

# slice/s-melee-in-client

## Purpose
Directional melee is part of the real battle: on the shared tick for avatars and agents, played and shown by the client, so the owner can judge how it feels

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-AQ3XVUOPHLPWYN7A Carry the melee probe's findings into s-melee-in-client

### Why
TODO: the need or problem, and who has it.

### Done-when
- each point above is built, decided or dropped in s-melee-in-client

### Notes
For M1 slice 4 (s-melee-in-client), from s-melee-probe (U-WDUVTI55U5M7NN5V) and the owner's answers on drive-calls/2026-12-20e (D-FGZVB444O5T66XOK):
- A held guard per agent: each agent holds a guard in the world, set by input for avatars and by draws for agents, and `resolve` judges everyone by `w.guard[victim]`; today `agent_guard` is a per-blow oracle that ignores the avatar's direction, and avatars take a separate branch. A decision to make in the slice.
- A person cannot read one of four directions and block within a 200 ms wind-up (the window seen is 100-134 ms at the low end; choosing takes about 300 ms); the probe's 0 late blocks come from a bot answering in the first frame. The wind-up length goes on the owner's feel sheet, and the landing-based budget lets it grow.
- The host judges with the attacker where it stands at the judging tick, a few ticks behind the player's screen, so about 6 % of own blows that looked like misses are judged hits; the blow should carry where the attacker stood on their screen, trusted within a bound (co-op only, D-56PH74KVVMEHJP6V). rewind.pmr also needs a bounded guard history, and facing and guard state.
- Wind-up, direction and guard are not in the snapshot codec (the probe sends them beside it), so snapshot size and the host's snapshot time under melee are unmeasured.
- An avatar has no wind and swing state of its own in the sim.
- A telegraph can show a different target than the one hit after a retarget (`sim.pmr` `seek` fixes the target at the wind-up's start, `target_of` can change it before the landing).
- D-D4FZG3W2Q7WUFBOS's exceptions cover tests of the draws' determinism and the v3 save round trip of wind and swing.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Built: the held guard and one way of resolving blows on the shared tick. Saves are v4, with the guards; snapshots carry each agent's wind-up, direction and guard. Next: the host's judge in core/net, the client.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shared tick, 1 and 4 threads (gpc21, release, crush 600 ticks; hashes only): main `0x92deac97855cdd2b` at both, 3079 alive; this branch `0xec6f6a2f22e7343a` at both, 3534 alive. `core/battle/runner_test.pmr` runs crush_1k with an avatar for 240 ticks on one thread and on four and compares every tick's digest.
- Save: v4 adds each agent's guard; `core/save/battle_test.pmr` saves crush_1k after 90 ticks with blows winding up and guards held, restores it, compares the melee state and the digest, and plays both 90 ticks on to the same digest. A v3 save is refused by its version, as before.
- Snapshot with melee (gpc21, load ~26, `bench:net --model snapshot`, 8 players, 40 s; main 3d400da vs this branch): upload per player mean 0.979 → 1.043 Mbit/s (+6.5 %), worst second 1.545 → 1.661 against 3.0; host's snapshot cost per tick p50 1.46 → 1.59 ms, p99 1.76 → 1.96 ms; 0 agents decoded differently. The branch's battle also fights differently (the held guard), so the delta is not the codec's alone. A wind-up that runs its course is predicted on both ends and costs nothing; melee changes ride behind one more bit of a changed agent.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: every fighter holds a guard (`world.guard`, -1 for none) until it turns it. An agent turns it by a read drawn when a blow lands on it (`melee::defend`, at the landing tick, for an agent's blow in `resolve` and for an avatar's in the host's judge), to the guard that answers that blow, and keeps it after; an avatar's is its player's. A blow is judged against the guard its victim holds, read or not, so the read chance is no longer the block chance: an agent that misses the read still stops a blow its held guard answers. Why: one way for avatar and agent blows, a guard the client can show, and a block that does not depend on who struck. On crush, 600 ticks: 3534 of 5000 alive against main's 3079.
- [ ] decision: a blow in its wind-up stays aimed at the target it began on, and falls on no one if that target has fallen or left reach (`sim::seek`), so a telegraph never shows one target and hits another.
- [ ] backlog: B-YCYS5JH3ODFVWBE2 is done here: `resolve` lands blows at avatars against their guard unless `world.host_judges`, so the threaded runner and `session::step` run one tick; `session::hurt_avatars` is gone.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 the held guard per agent, a wind-up's committed target, and one tick for both runners
- 2026-12-20 saves v4 keep the guards
- 2026-12-20 snapshots carry the melee state
