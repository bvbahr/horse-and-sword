---
phase: finalize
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
Built: the held guard and one way of resolving blows on the shared tick; saves v4 with the guards; snapshots with each agent's wind-up, direction and guard; the host's judge and the client's fighter in core/net; the client's melee keys and telegraph. In the review's fix round: the code findings are fixed, the telegraph lifted above the heads, the client measured under M0's link, the snapshot cost rerun on deb19, the kill pace measured per content change, and the feel sheet rewritten twice after its reviews. Merged with s-ai-side (VERSION 4). Measured on the merged tree (bench:melee, net:hash, coop on deb19). Next: integration, then the owner's answers.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shared tick, 1 and 4 threads (deb19, release, crush 600 ticks, after merging main 2f29ca9): main `0x92deac97855cdd2b` at both, 3079 alive; this branch `0xec6f6a2f22e7343a` at both, 3534 alive.
- Sim budget (deb19, load 0.2-0.3, crush 5000 agents, 600 ticks, two runs each): 1 thread main p50 3.25/3.17, p99 4.60/4.60 ms; this branch p50 3.11/3.11, p99 4.28/4.32 ms, against 8 ms. 4 threads: main p99 1.61, branch 1.25 ms. Fewer fall, so steering has fewer to step around.
- Under M0's link (`bench:melee`, 8 players, 100 ms round trip, 20 ms jitter, 1 % loss, 5 seeds, the instrumented bot client over core's room, judge and fighter): 950 own blows; the swing starts in the frame the input is read; blade landing to verdict in hand p50 -79.5, p99 -30.5, worst +1.8 ms (below 0 it comes before the landing and shows at it), so at p99 the result shows in the landing's frame; input to verdict shown p50 135, p99 179 ms. Defence: window seen least 133, p50 200 ms of 200; wind-up shown to the answering guard taken by the host p50 57, p99 83 ms; the defender's guard shows in the frame it is turned; landing to the result of a blow at the avatar shown p50 134, p99 167, worst 200 ms (the host waits for the defender's word from the landing on, up to `hold_ms`). Host tick p50 1.8, p99 2.9 ms. `core/battle/runner_test.pmr` runs crush_1k with an avatar for 240 ticks on one thread and on four and compares every tick's digest.
- Save: v4 adds each agent's guard; `core/save/battle_test.pmr` saves crush_1k after 90 ticks with blows winding up and guards held, restores it, compares the melee state and the digest, and plays both 90 ticks on to the same digest. A v3 save is refused by its version, as before.
- After merging s-ai-side (0ffc87c, gpc21, `bench:melee`, the same 5 seeds): own blows 950; landing to verdict p50 -78.6, p99 -30.4, worst +1.7 ms; input to verdict shown p50 135, p99 179 ms; defence window least 133 ms; guard taken p50 57, p99 83 ms; landing to the result of a blow at the avatar p50 134, p99 167, worst 200 ms. Nothing moved. `mise run net:hash` (AI commanding the enemy and four empty seats, take-overs at tick 300): 1 and 4 threads agree, `0x708fb386dd1c4e29` at tick 1200.
- Co-op with the AI (deb19, `bench-battle --threads 1 --scenario coop --ticks 3600`, release, two runs each, load 0.03-0.37): main 24e5739 tick p50 1.31/1.32, p99 1.77/1.76 ms, 1784 of 5040 alive; merged 0ffc87c p50 1.23/1.23, p99 1.69/1.68 ms, 2068 alive, against 8 ms. Melee and the AI in one tick cost nothing measurable; fewer fall, as on crush.
- Snapshot with melee (deb19, load 0.06-0.43, `bench:net --model snapshot`, 8 players, 40 s, each run twice with the same figures; merge base 2f29ca9 against this branch at f872af3): upload per player mean 0.864 → 0.938 Mbit/s (+8.6 %), worst second 1.351 → 1.505 against 3.0; host's snapshot cost per tick p50 2.55/2.54 → 2.76/2.75 ms, p99 3.19/3.22 → 3.69/3.68 ms; 0 agents decoded differently. The two battles differ (the held guard keeps more agents alive and moving), so the delta is not the codec's alone; the same battle with melee off cannot be run, since the codec has no switch for its melee part and content cannot turn it off. Orders in the same run: p99 234 ms (main 241), but 1 of 108 came at 260 ms against the bench's 250 ms (main 0 late): a lost datagram on a different loss pattern, as the bound says one adds a snapshot wait.
- Client under the test link (gpc21, llvmpipe, load ~40; the release server hosting crush_1k with the player at formation 0 member 12, and the release client joining it through a UDP relay that applies net.json's link each way (a scratch script, not committed): half of 100 ms ± 20 ms, 1 % loss; the client scripted to change guard every 3 s and strike every 1 s for 118 s, with spearmen's health raised to 1500 in the run's content copy so the avatar lives through it; frames p50 13.9, p99 24.0 ms): 118 blows struck, 63 hit, 55 stopped, 0 missed; all 118 verdicts arrived before the blade landed on the player's screen, so each showed in the landing's frame (landing to verdict p50 0, p99 0, worst 0 ms), within the 2-frame budget. The swing starts in the frame the click is read and the guard shows in the frame its key is read (both drawn from `Served.melee`'s state, called before the frame's marks). The 2-frame budget is for the player's own blows: of the 253 blows at the avatar (56 stopped), the host's word came p50 131, p99 157, worst 183 ms after the landing on the player's screen, as D-FGZVB444O5T66XOK has hits on you wait for the host (at most `hold_ms`, 200 ms); a stopped blow shows at once from the guard held. Loopback with no link, earlier: 7 blows, verdicts all before landing, the word at the avatar p50 48, p99 62 ms.
- Smoke: `mise run smoke` runs render_gate_melee for 120 frames beside the other runs; it passes after merging s-ai-side (main 24e5739), with the handshake at version 4.
- Screenshots: on the feel sheet's shelf folder (drive-calls/2026-12-20-melee-feel: a labelled front-line frame, a hit, a diagram of the two naming schemes, and five frames under shots/), from `--shots` every 0.1 s of crush_1k with the player at formation 0 member 50, guarding left and striking left every 0.8 s, at a mid zoom of the follow camera, under the built rules and look and under the mirrored ones (a scratch copy of the content). The marks now stand on a sign above the heads: at the follow camera's height the front rank hid anything at body height. In the mirrored look the own blow and the own guard share a side and one hides the other; the sheet says so.

- Kill pace (a scratch tool, not committed: crush 5000, 600 ticks, one thread, the branch's sim, one content change each; dead of 5000, the share of landed blows stopped, the share of wind-ups that fell on no one): as built (wind-up 200 ms, read 0.35, 4 directions 3/2/2/1) 1466 dead, 50.7 % stopped, 38.7 % fell on no one; main 1921 dead. Wind-up 300: 1381, 50.3 %, 44.5 %; 400: 1305, 50.9 %, 47.2 %; 500: 1265, 50.7 %, 47.7 %. 3 directions at 400 ms: 1203, 54.1 %; 2 at 300 ms: 919, 63.5 %. Read 0.2: 1810, 37.4 %; read 0.5: 1117, 61.4 %. Cooldowns ×0.8: 1759; ×0.7: 1944, 50.2 %. Even weights: 1502, 48.3 %. At 500 ms, 4 directions: cooldowns ×0.7 1594, 50.6 %; read 0.2 1538, 37.2 %; read 0.5 882, 61.9 %. The held guard and the committed target are not measured apart.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: every fighter holds a guard (`world.guard`, -1 for none) until it turns it. An agent turns it by a read drawn when a blow lands on it (`melee::defend`, at the landing tick, for an agent's blow in `resolve` and for an avatar's in the host's judge), to the guard that answers that blow, and keeps it after; an avatar's is its player's. A blow is judged against the guard its victim holds, read or not, so the read chance is no longer the block chance: an agent that misses the read still stops a blow its held guard answers. Why: one way for avatar and agent blows, a guard the client can show, and a block that does not depend on who struck. On crush, 600 ticks: 3534 of 5000 alive against main's 3079.
- [x] decision: a blow in its wind-up stays aimed at the target it began on, and falls on no one if that target has fallen or left reach (`sim::seek`), so a telegraph never shows one target and hits another.
- [x] backlog: B-YCYS5JH3ODFVWBE2 is done here: `resolve` lands blows at avatars against their guard unless `world.host_judges`, so the threaded runner and `session::step` run one tick; `session::hurt_avatars` is gone.
- [x] decision: the host judges every blow a player strikes, and every blow at an avatar, in `core/net/fight` (D-FGZVB444O5T66XOK as amended): a player's blow carries the screen tick it started at and where the avatar stood on that screen, trusted within `melee.trust_m` of where the host had it then and no older than `melee.rewind_ms`; it is judged against the target's guard at the landing as the target's player had it, or as the host had an agent's. A blow at an avatar is judged against the guard its player held at the landing, at the first word from its screen from the landing on, or `hold_ms` after the landing at the latest. Verdicts and what the blows at an avatar did go out on the next tick as their own datagram kind (`fight`, 6), repeated until acknowledged; `handshake::VERSION` is 4 after s-ai-side's leave (7) and outcome (8), the command carrying the fight.
- [x] decision: the melee keys (content/render/controls.json): a guard key per direction (the arrow keys) raises that guard while held; the left mouse button strikes toward the guard held, or toward the last guarded with none held. The right button still turns the camera; nothing takes W/S/A/D, Shift, Q/E, F, H or 1-8.
- [x] decision: a melee direction names the side a blow comes at its target from: a blow toward the target's left is drawn on the attacker's right, which faces it, and the guard that stops it on the target's left (client/telegraph.pmr), so a defender guards the side of the screen the bar shows on. The attacker sees their own left blow on their right; the feel sheet asks.
- [x] learning: `fit`'s check that the wind-up outlasts the melee budget is gone, and the budget is `budgets.melee_landing_ms` (33 ms, 2 frames): with the result due at the landing rather than within a budget of the input, a short wind-up only shortens the defender's window, which the feel sheet weighs. A blow at an avatar is held to `melee.hold_ms` instead, as it waits for the host.
- [x] decision: the host trusts where a player's screen had their avatar within `melee.trust_m` 1.0 m (net.json), and rewinds at most 500 ms. Why: co-op only, so trusting the player hurts no human opponent; 1 m is about one reach, so a blow cannot land on someone the player could not have reached. Not measured after the build: how many blows that looked like misses the trust turns into hits, nor how far screens and host differ; the feel sheet leaves it out as ours.
- [x] backlog: a committed bench of the kill pace (dead, share stopped, wind-ups that fall on no one) beside bench:battle, for the balance calls; the slice measured with a scratch tool.
- [x] decision: a seat whose player falls silent keeps its fight (`room::free_seat`): the avatar's guard stays up, as a soldier's does, the event numbering stays, so the same client strikes on when back, and the blows struck and at the avatar are judged when due. Only a new client (`restart_seat`) begins it anew. Why: the judge waits for no word past `hold_ms`, so nothing is held up by the silence, and dropping the guard would punish a player for a stalled link. `room_test` checks both.
- [x] backlog: with three guard keys held, releasing the newest falls back to the first held in key order (`controls::guarded`), not to the one pressed before it.
- [x] backlog: the server's tick spends `tell_fights` between `sim_ns` and `capturing`, so its time is in neither; time it on its own.
- [x] backlog: the client-under-link run went through a scratch UDP relay applying net.json's link; commit it as a tool beside bench:net so the run can be repeated.
- [x] backlog: bench:melee sends the wind-ups the bots see as a bench-only datagram on the snapshot cadence (`bench/net/melee_wire`), not inside the snapshots, so its block numbers do not include the codec; a bench over the real snapshot client would.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 the held guard per agent, a wind-up's committed target, and one tick for both runners
- 2026-12-20 saves v4 keep the guards
- 2026-12-20 snapshots carry the melee state
- 2026-12-20 the host judges players' blows and the blows at them
- 2026-12-20 merged main (s-own-troops)
- 2026-12-20 the client strikes, guards and draws the telegraph
- 2026-12-20 the telegraph stands above the heads; the feel sheet rewritten after its review
- 2026-12-20 review fixes: a block's worst agent sized from the codec, the take-over's cooldown and wind-up, the last pressed guard key, event numbers past 65,536, a seat's restart, the count after judged blows, the landing budget
- 2026-12-20 the feel sheet's second review: the kill pace measured at 500 ms
- 2026-12-20 merged main (s-ai-side): the handshake at version 4, a silent seat keeps its fight
- 2026-12-20 phase execute → finalize
