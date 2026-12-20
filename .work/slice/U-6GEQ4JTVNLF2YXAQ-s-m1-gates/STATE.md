---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - sim within 8 ms at p99 on deb19 at 1 thread on the co-op scenario, with the per-agent melee state's cost stated (memory and time against main before melee)
  - render on gpc21 with its own host within 16.7 ms at p50 and 33.3 ms at p99 on the co-op scenario (D-BL4EQ7G7ZG3F3M3I)
  - serve in real time on deb19 with 8 seated bot clients on another host counts 0 late_ticks over the gate's window
  - the gate's committed sim bench covers the co-op scenario, so later merges trend it (the render gate's record stays crush-only, per the owner's audit answer of 2026-12-20)
---

# slice/s-m1-gates

## Purpose
M0's gates hold on M1's scenario with avatars, the AI and directional melee in the tick

## Scope
In: the gate's sim bench on the co-op scenario, and the measurements of the sim, render and serve gates on it.
Out: tuning the game to pass a gate; a committed co-op render gate (the render record stays crush-only).

## Context & constraints
Bench hosts per D-KPT4F4OSPTZG3BFM; the render camera path per D-4RELTDOUQEOXWSWY; the bars per D-BL4EQ7G7ZG3F3M3I. The co-op scenario is content/battle/scenarios/coop.json: 5,040 agents, 8 seats, the AI commanding both sides and every empty seat.


## Next
Criteria 1, 2 and 4 hold back-to-back (sim p99 1.8 ms on deb19; render provisional on gpc21); criterion 3 holds with 0 late ticks and 8 served players. How the sim gate is defined on a host that clocks down in a real-time tick awaits the owner.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Sim, deb19 (i5-7500), 1 thread, coop with 8 seats taken, the avatars steered and striking by a script and the judge ruling (`--hosting coop`: the bench times admit of each seat's command, advance and each seat's fight encode, where the server's `sim_ns` times advance only), the 1,800-tick clash after 1,800 untimed ticks of the march, ticks back to back like the crush's and M0's: the gate runner's record (5 repeats, commit 41ec7d0, load1 0.09 before, 0.40 after): p50 1.359 ms, p99 1.797 ms (worst repeat 1.804, bar 8 ms), worst 1.924 ms, variation 0.4 %, status within.
- Real-time cost, deb19 (`--paced`, which is not in the gate): ticks paced to 1/30 s run at p50 5.834 / p99 8.325 ms (worst repeat 8.339, load 0.18 before, 0.27 after, commit db5014e), over the 8 ms bar; the server serves them at p99 8.487. The verifier's clock experiment: paced, CPU 1 sampled p50 at 800 MHz under the powersave governor; back-to-back, a mean of 3.69 GHz and p99 1.80 ms; paced with a spinner holding the package clock up, p99 1.85 ms. Cold caches cost at most 3 %. So the idle gap lets the clock fall, and the tick costs about 4.5x.
- Melee state, memory: wind, swing and guard are `Array[int]` in the World, 8 B each, 24 B an agent, and `at_avatars` is a 32 B blow slot an agent: 56 B an agent, 282 KB for 5,040 agents (`core/battle/world.pmr`). The host's rewind history is 16 B (x, y f32 and the guard int) an agent-tick over 29 ticks (15 rewind, 6 wind-up, 6 hold, 2): 2.34 MB (`core/net/rewind.pmr`); the snapshot history's wind, swing and guard are 3 B an agent-tick over its depth: about 968 KB (`core/net/snapshot.pmr`).
- Melee state, time (deb19, 1 thread, 3 interleaved runs each, load 0.08 before, 0.78 after), pre-melee `b01e8d4^1` against `ea46992^1` (wind and swing in the tick, via 727c8bd) against now: crush 600 ticks p50 2.33-2.36 / 3.19-3.22 / 3.27-3.30 ms, p99 4.04-4.12 / 4.56-4.68 / 4.53-4.56; bench 3600 ticks p50 0.99 / 1.13-1.15 / 1.23-1.24, p99 1.38-1.42 / 1.52 / 1.49. The melee state costs about 39-42 % at p50 on the crush and 24 % on the bench, 13 % at p99 on the crush. The coop scenario does not exist before melee; `ea46992^1` against now: p50 1.31 / 1.28, p99 1.75-1.78 / 1.76.
- Render, gpc21 (RTX 3080 Ti, release client, offscreen SDL, 1920x1080, 4x MSAA, tiered, its own host thread), `client --bench --scenario ai_battle`, the 200 s co-op battle, 3 runs, ~196,000 frames each: frame p50 0.86 / 0.84 / 0.84 ms, p99 1.22 / 1.10 / 1.27 ms (bars 16.7 and 33.3); gpu p50 0.32 ms. The host thread's sim p99 1.09-1.52 ms, 0 late ticks. Load1 1.3-3.0 (16 cores, shared), GPU 0-39 % and 209-219 MiB: provisional. Not a committed render gate (owner's answer of 2026-12-20).
- Serve, deb19 real time (server release at da8e89f, `--hosting coop`, 10.11.1.19:17777, load 0.22 before, 0.33 mid-run) with 8 clients on gpc21 over the LAN (load 2.0 before, 4.7 mid, 43.9 at the end), each playing `coop_players` (a content scenario: the forward steer, select, march, hold, and a strike with its guard every 1.2 s), 215 s: all 8 seats taken from 10.11.1.21 (server log: seats 0-7 taken, all left only after the clients' 200 s scripts), each client's first snapshot 198-209 ms after its join, its orders acknowledged (2 of 2 or 3 of 3, none refused), 83-159 blows struck by each and 56-177 blows at its avatar told. The server: 6,366 ticks, 0 late_ticks, 1,027,098 datagrams, 73,527,798 bytes: 0.35 Mbit/s a player counting the host's byte count, about 0.62 with the 44 B headers (the net bench: 0.71); host sim tick p50 2.761 / p99 8.487 ms, encode per snapshot p50 1.802 / p99 4.260 ms over 32,032. The battle was decided at tick 3173 and the clients played on. The p99 of the tick is over the sim bar; late_ticks stays 0 as the tick still fits the 33 ms.
- The first serve run was void: clients joined, then got no whole first snapshot (`HostSilent`), so the seats freed and the AI played alone. The cause was `Host.sent`, which paced the far blocks for the whole host, so with two or more players each saw the same few far blocks; the count is now per player (da8e89f).
- Regression test: `test_each_player_is_sent_every_far_block_in_time` (core/net/snapshot_test.pmr) gives 2, 4 and 8 players every block within `far_every` snapshots and fails with the host-wide count restored. `bench:net` gained the scenario `five` (4 remote players, whose count divides the far pace) and a check that every block reaches each client within 3x the pace: with the host-wide count restored it reports 372 blocks OVER on `five`, and 0 on `eight`, whose 7 remote players do not divide it.
- Trend: `battle-coop-1t` in content/bench/benches.json (`--hosting coop --skip 1800 --ticks 1800`, p99 at most 8 ms), recorded in bench/results/gate.jsonl.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [x] decision (to the owner, backlog "Decide how the sim gate treats a host that clocks down"): how the sim gate is defined on a host that clocks down in a real-time tick: back-to-back 1.8 ms against 8.3 ms paced on deb19 (powersave); gate the paced tick, set the governor, or keep the back-to-back bar
- [x] learning: performance (our host): deb19's powersave governor runs a 30 Hz tick at 800 MHz, so a paced tick costs about 4.5x the back-to-back one (p99 8.3 against 1.8 ms); with the clock held up the paced p99 is 1.85 ms and cold caches cost at most 3 %
- [x] learning: performance (our design): the melee state costs the sim 24 % at p50 on the bench and 39-42 % on the crush against main before melee, with 56 B an agent in the World, 2.34 MB in the host's rewind history and about 968 KB in the snapshot history
- [x] learning: correctness (our design): the far blocks were paced by one host-wide snapshot count, so a player whose share of the count was a multiple of `far_every` never got some blocks and a client never held a whole first snapshot; `bench:net` missed it because its 7 remote players do not divide the pace and it checked only that what arrived decoded; a test and a block-arrival check now guard it

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 measured the four gates on the co-op scenario; added battle-coop-1t
- 2026-12-20 review fixes: players who play in the serve run, a per-player far-block count, melee baseline before wind and swing, the sim bench with seats and judge, paced
- 2026-12-20 merged main; far-block regression test and bench check; the gate bench back to back, paced as a flag
- 2026-12-20 phase execute → finalize
