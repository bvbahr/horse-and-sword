---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - Under M0's link (8 players, 100 ms round trip, 20 ms jitter, 1 % loss) the net bench reports, on deb19, own blow input to its result shown at p50/p99 and enemy blow shown to block accepted at p50/p99, against the melee budget of D-FGZVB444O5T66XOK
  - The melee rules (directions, four by default; which block stops which blow; wind-up; agents' direction weights and read chance) are content, rejected at load if bad
  - 'Every draw is a pure function of battle seed, tick and agent id: the state hash is the same at 1 and 4 threads'
  - It runs as a mise task; the numbers and the command are in Evidence
---

# slice/s-melee-probe

## Purpose
Measure directional melee under option a (own swing predicted, hits and blocks rewound to the player's view tick) inside the net bench, before anything builds on it; slice 4 ports it (D-FS6BUG4M7H6CJYBH, D-FGZVB444O5T66XOK)

## Scope
In: the melee rules as content (content/battle/melee.json) and as one way of resolving a blow in core/battle (melee.pmr, `sim::land`) that agents use in the sim today and avatars' blows reach through `w.at_avatars`; the net bench's `melee` model (bench/net/melee_run.pmr) with its mise task `bench:melee`; the host's rewind history (core/net/rewind.pmr).
Out: the client (slice 4), damage to avatars and their death, a human's reaction time, putting the wind-up into the real snapshot codec, the avatars' own wind-up state in the sim (an avatar's blow lives in the bench host), balance.

## Context & constraints
The bench's clients and host are a bot per remote avatar and a host that plays the battle in a crush (content/net/scenarios/melee.json, battle `crush`: 5000 agents, front-rank avatars, so every avatar is under blows from the first seconds). Option a only (D-FGZVB444O5T66XOK). Wind-ups and verdicts ride the 20 Hz snapshot cadence in datagrams of their own over the same link.
Judged against the 200 ms budget: the verdict's way back to the client (input to verdict shown), and for a defender the wind-up shown to the guard accepted and the blade's landing to the result shown. "Result shown" as the later of the blade and the verdict is the wind-up by construction and is not quoted.

## Next
Finalize: the owner answered drive-calls/2026-12-20e (budget from the landing, block shown at once); harvest and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
`mise run check` passes. Measured with `mise run bench:melee` (= `bench-net --model melee --scenario melee --seeds 5`, release build) on deb19 (i5-7500, 4 cpus, quiet: load average 0.23 0.12 0.10 before, 0.52 0.19 0.13 after; binary and content under /home/agent1/scratch/horse-and-sword/U-WDUVTI55U5M7NN5V/, run as `./bench-net-branch --model melee --scenario melee --seeds 5 --content content-branch/net --battle content-branch/battle`). M0's link: 8 players (7 remote avatars, who walk as the scenario's bots do, so the host rewinds over a moving battle), 100 ms round trip, 20 ms jitter, 1 % loss; 4 directions, 200 ms wind-up, 30 Hz ticks, 20 Hz snapshots, clients draw at 60 Hz and show the battle 116 ms behind (50 up + 66 interpolation). The host is `core/net/room.pmr`'s Room, as in `bench:net`. 5 seeds pooled. The link and the bots are on the virtual clock and repeat exactly; the host's wall time and so what it adds to each verdict does not.

How a number is made. Own blow: the input is given at a random moment of the frame before the one that reads it (up to 17 ms, whole ms); the host takes it, judges it at the view tick and sends the verdict in the next snapshot-cadence datagram; the client shows it in the first frame after the datagram arrives; to that the host's measured wall time of the tick that sent the datagram (take, tick, capture, judging, send) is added. Defender: from the blade landing on the defender's screen (the tick it lands at, plus the 116 ms view lag) to the host's result reaching them, shown in the frame after arrival, plus the host's wall time of the sending tick; the host judges `hold_ms` (200) after the landing, so that wait is in the number.

- own blow, 950 blows (349 hit, 197 stopped, 395 missed; avatars walking, so many find no one): input to the host taking it p50 73, p99 106 ms; to the host's verdict (link alone) p50 78, p99 106; host's wall time on a tick p50 2.4, p99 4.1, worst 10.8 ms (4495 ticks, 5000 agents, one thread); **input to the verdict shown at the client p50 150.1, p99 209.0, worst 230.7 ms: 26 of 941 over 200 ms. p99 is over the budget by 9 ms** (the fallback is the owner's call). Verdict latency is roughly the wind-up minus the interpolation plus the snapshot cadence plus jitter (the judging waits for the view tick: 200 - 66 = 134 ms after the input, the datagram waits up to one tick (33 ms; snapshots go out on 2 of every 3 ticks) for the cadence, 50 ms down, +-20 jitter, up to 17 ms of frame).
- what the blow looked like against what the host judged: where the player's avatar stood on their screen when the blade landed (the host's avatar at the tick the input will have reached it by) and the enemies as shown then, against the host's verdict: 876 agree, 6 looked like a hit and the host found none (0.6 %), 57 looked like a miss and the host found a target (6.1 %). The host judges with the attacker where it stands at the judging tick, about 5 ticks before the player's own avatar will stand there; that is the 6 %.
- defence, 13352 wind-ups shown at avatars: **reaction window as seen p50 200, p1 134, least 100 ms** of the 200 ms wind-up; **wind-up shown to the guard accepted by the host p50 84, p99 84, worst 118 ms** (6201 guards); **blade landing on the defender's screen to the result shown there p50 156.7, p99 200.1, worst 258.7 ms: 103 of 9601 over 200 ms**, because the host waits 200 ms after the landing for a guard that is in time on the player's screen and the datagram comes after that. A bot answers in the first frame it sees a wind-up; a person does not (see Harvest).
- blows at avatars, judged 200 ms after they land: 9628, 2900 stopped, 6728 hit; no hit that a guard in time by the view tick would have stopped (60 Hz frames repeat a lost guard in 17 ms); guards in time on the defender's screen 2900, accepted in time by the host 2900.
- rewind is exercised: 944 blows were judged against positions up to 5 ticks old, of enemies that move; 0.6 % and 6.1 % above are the difference it makes.
- the melee rules are rejected at load: wind_up_ms 120 (below `budgets.melee_ms`, refused when the net content loads), a unit cooldown shorter than the wind-up, a `seed` key left in melee.json (it is the battle scenario's now), read_chance 1.5, a guard that names no direction, all weights 0, a direction with no guard, a repeated id and an unknown key each refuse with the key named (tried by editing copies of content).
- sim cost and kill pace, `bench-battle` of main (0166f62) against this branch, back to back on deb19, two rounds of crush then march-and-clash, load 0.10 before and 0.35 after: crush 600 ticks, steer p50 main 2.27 ms and branch 2.76 ms at 1 thread, 0.65 and 0.77 ms at 4 threads (the wind-up state and the draw cost about a fifth more); gate p99 main 4.09-4.17 ms and branch 4.10-4.13 ms at 1 thread, main 1.18-1.36 ms and branch 1.21 ms at 4 threads (both within 8 ms; identical to noise); resolve p50 0.017 against 0.019 ms. March-and-clash 3600 ticks, gate p99 1.38 against 1.43 ms (1 thread), 0.63 against 0.62 ms (4 threads). Kill pace at the end of the crush gate: 3079 of 5000 alive on the branch against 1786 on main, since a blow now winds up and a blow in its wind-up is not struck again, and a blow can be read and stopped (35 %): the fight is slower by roughly 40 % in dead, and balance is the owner's. March-and-clash ends 2995 alive against 3409.
- hash at 1 and 4 threads, same runs: crush digest 0x92deac97855cdd2b and march-and-clash 0x43bc936c2855f64 on the branch (main 0xbc172a22a9f0be45 and 0xe257a656a7e0fec6), each equal at 1 and 4 threads. Draws are `melee::pick` and `melee::agent_guard`, functions of the scenario's seed, tick, agent and for a guard the attacker too.
- touched in shared code (all additive but the signatures noted): core/battle/content.pmr (Content.melee loaded, Scenario.seed, a unit's cooldown against the wind-up), melee.pmr (new), world.pmr (melee, wind, swing, `at_avatars`: the blows struck at avatars in the latest tick; digest), sim.pmr (seek winds a blow up; `target_of` split out; `land`; resolve lands blows at agents and hands blows at avatars to `w.at_avatars`), core/net/session.pmr (`run`, `hurt_avatars`: `step` is both, so a lockstep replica or the host still hurts avatars at once and with no guard), room.pmr (`judging`: a host that judges the blows itself leaves them), rewind.pmr (new), core/save/battle.pmr (version 3 carries wind and swing), core/content/reader.pmr (`has`, for a section a document may leave out), core/net/content.pmr (Melee, Fighters, budgets.melee_ms, a wind-up against the budget in `fit`). `snapshot::is_due_at` is gone again.
- Owner, drive-calls/2026-12-20e: the budget is the result within 2 frames (33 ms) of the blade landing on the player's own screen at p99 (landing-plus-early-send), and the defender's own block shows at once (show-block-early-judge). Against it: the own blade lands on the player's screen at the end of the 200 ms wind-up from the input, so input to verdict at p99 209.0 ms puts the result at most about 9 ms after the landing (worked from the measurement, not measured on its own), inside 33 ms. The defender's 200.1 ms at p99 is the old wait-for-host figure; slice 4 builds the block shown at once and early judging.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the host judges a blow at an avatar `hold_ms` (200) after it lands, so a guard raised in the last moment of the player's view counts; the cost is that the defender learns the result about 200 ms after the blade lands on their screen (p99 200.1 ms, 103 of 9601 over the budget) and damage to an avatar lands that late. A shorter hold means more blocks arrive too late, a longer one delays the hit. The owner's feel call, with the wind-up length.
- [x] decision: for slice 4, a held guard per agent. Each agent holds a guard in the world, set by input for avatars and by draws for agents, and `resolve` uses `w.guard[victim]` for everyone: then an avatar's guard direction matters against agents (today `agent_guard` is a per-blow oracle that ignores it) and the avatar branch in `resolve` goes away.
- [x] decision: risk for the owner's slice 4 sheet: a person cannot read one of four directions and block within a 200 ms wind-up (the window as seen is 100-134 ms at the low end; choosing takes about 300 ms or more), and the 0 blocks too late come from a bot that answers in the first frame. A longer wind-up raises input-to-verdict one for one (about 258 ms at 250 ms), so it meets the 200 ms budget only if the budget is measured from the blade landing on the player's screen to the verdict: the owner's call on drive-calls/2026-12-20e.
- [x] backlog: the wind-up, direction and guard are not in the snapshot codec; the probe sends them beside it, so the snapshot size and the host's snapshot time under melee (M1's second risk) are for slice 4 or 9 to measure.
- [x] backlog: a bounded guard history, and facing and guard state, in `rewind.pmr` for slice 4: the host judges with the attacker where it stands at the judging tick, which is not where the player's screen had it (6 % of blows differ in whether they hit). The fix: the blow carries where the player's avatar stood when its blade landed on their screen, and the host trusts it within a plausibility bound; co-op only (D-56PH74KVVMEHJP6V) makes that cheap, and it is what would make predicting the verdict on the client acceptable.
- [x] backlog: avatars take no damage in the probe (the host there leaves the blows at avatars to the probe), and an avatar's own wind-up is not in the sim; slice 4 gives the avatar the same wind and swing state agents have.
- [x] backlog: tests for rule loading are content validation, not tests, but D-D4FZG3W2Q7WUFBOS's exceptions do cover two things here: the draws' determinism (a fixed seed, tick and agent give fixed numbers) and the v3 save round trip (wind and swing survive save and restore). Add those two in slice 4 or the next save change.
- [x] backlog: the threaded runner (`core/battle/runner.pmr` `resolve`) does not call `session::hurt_avatars`, so a threaded host (slice 9) would leave avatars unkillable again; nothing seats avatars on it today.
- [x] low: a telegraph can show a different target than the one hit after a retarget (`sim.pmr` `seek`: the target is fixed at the wind-up's start, and `target_of` can change it before the blow lands, so the defender sees a wind-up the blow does not follow).
- [x] learning: performance, our design: a verdict's latency is about the wind-up minus the interpolation plus the snapshot cadence plus the jitter; "result shown" is the later of the blade and the verdict and so is the wind-up by construction, which is why it is not quoted. At a 200 ms wind-up it is 9 ms over the budget at p99, and sending verdicts in the next datagram out, not the next snapshot, saves up to one tick (33 ms), about 11 ms on average.
- [x] learning: correctness, our design: judging at the view tick over a rewound enemy but the attacker's current position disagrees with the player's screen for 6 % of blows once avatars walk; a stand-still bench hid it.
- [x] learning: friction, language: pomar has no `|=` (`set a[i] |= x` is refused with "expected = after set target" and a second, unrelated message about lambdas); write `set a[i] = a[i] | x`. `own` is a keyword and so a refused name for a field or a local, with a message about a field name.
- [x] learning: friction, library: the reader has no optional key; a section a document may leave out needs `has` first (added to core/content/reader.pmr).

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 melee rules are content (content/battle/melee.json) and every blow, agents' included, goes through core/battle/melee.pmr and sim::land; the hash matches at 1 and 4 threads
- 2026-12-20 the net bench's `melee` model (mise run bench:melee) plays the probe over the simulated link
- 2026-12-20 review round: the probe drives Room and drains `w.at_avatars`; measured honestly (host cost, frames, defender's result); avatars walk and rewind is counted; bots' behaviour and the seed moved to scenario content
- 2026-12-20 owner answered drive-calls/2026-12-20e; D-FGZVB444O5T66XOK and M1's criterion 3 amended to the landing-based budget
- 2026-12-20 phase execute → finalize
