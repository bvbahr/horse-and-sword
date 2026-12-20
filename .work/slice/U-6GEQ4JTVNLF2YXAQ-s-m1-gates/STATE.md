---
phase: execute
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
Three criteria are measured and one fails: on deb19 the co-op tick in real time reaches p99 8.3 ms (bench, ticks paced to 30 Hz) and 8.5 ms (served to 8 clients), over the 8 ms bar, while back-to-back ticks give 1.8 ms. The owner decides what to do about it (a profile of the idle-gap cost, the clock governor, or the bar); the render numbers are provisional.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Sim, deb19 (i5-7500, powersave, 3.2 GHz), 1 thread, coop with 8 seats taken, the avatars steered and striking by a script and the judge ruling, as a host serves a tick (`--hosting coop`, the bench's `seated.pmr`), the 1,800-tick clash after 1,800 untimed ticks of the march. Back-to-back ticks (commit 1bd2616, load 0.30 before, 0.54 after): p50 1.375 / p99 1.834 ms. Ticks paced to 1/30 s as a host runs them (`--paced`, `battle-coop-1t`, commit db5014e, load 0.18 before, 0.27 after, 5 repeats): p50 5.834 / p99 8.325 (worst repeat 8.339) / worst 9.660 ms, status over the 8 ms bar. The same tick work costs four times more after an idle gap, which the unpaced bench hid; the cause (clock speed or cold caches) is not profiled, perf being closed on these hosts.
- Melee state, memory: wind, swing and guard are `Array[int]` in the World, 8 B each, 24 B an agent: 121 KB for 5,040 agents (`core/battle/world.pmr`). The host's rewind history is 16 B (x, y f32 and the guard int) an agent-tick over 29 ticks (15 rewind, 6 wind-up, 6 hold, 2): 2.34 MB for 5,040 agents (`core/net/rewind.pmr`).
- Melee state, time (deb19, 1 thread, 3 interleaved runs each, load 0.08 before, 0.78 after), pre-melee `b01e8d4^1` against `ea46992^1` (wind and swing in the tick, via 727c8bd) against now: crush 600 ticks p50 2.33-2.36 / 3.19-3.22 / 3.27-3.30 ms, p99 4.04-4.12 / 4.56-4.68 / 4.53-4.56; bench 3600 ticks p50 0.99 / 1.13-1.15 / 1.23-1.24, p99 1.38-1.42 / 1.52 / 1.49. The melee state costs about 37-40 % at p50 on the crush and 24 % on the bench, 13 % at p99 on the crush. The coop scenario does not exist before melee; `ea46992^1` against now: p50 1.31 / 1.28, p99 1.75-1.78 / 1.76.
- Render, gpc21 (RTX 3080 Ti, release client, offscreen SDL, 1920x1080, 4x MSAA, tiered, its own host thread), `client --bench --scenario ai_battle`, the 200 s co-op battle, 3 runs, ~196,000 frames each: frame p50 0.86 / 0.84 / 0.84 ms, p99 1.22 / 1.10 / 1.27 ms (bars 16.7 and 33.3); gpu p50 0.32 ms. The host thread's sim p99 1.09-1.52 ms, 0 late ticks. Load1 1.3-3.0 (16 cores, shared), GPU 0-39 % and 209-219 MiB: provisional. Not a committed render gate (owner's answer of 2026-12-20).
- Serve, deb19 real time (server release at da8e89f, `--hosting coop`, 10.11.1.19:17777, load 0.22 before, 0.33 mid-run) with 8 clients on gpc21 over the LAN (load 2.0 before, 4.7 mid, 43.9 at the end), each playing `coop_players` (a content scenario: the forward steer, select, march, hold, and a strike with its guard every 1.2 s), 215 s: all 8 seats taken from 10.11.1.21 (server log: seats 0-7 taken, all left only after the clients' 200 s scripts), each client's first snapshot 198-209 ms after its join, its orders acknowledged (2 of 2 or 3 of 3, none refused), 83-159 blows struck by each and 56-177 blows at its avatar told. The server: 6,366 ticks, 0 late_ticks, 1,027,098 datagrams, 73,527,798 bytes: 0.35 Mbit/s a player counting the host's byte count, about 0.62 with the 44 B headers (the net bench: 0.71); host sim tick p50 2.761 / p99 8.487 ms, encode per snapshot p50 1.802 / p99 4.260 ms over 32,032. The battle was decided at tick 3173 and the clients played on. The p99 of the tick is over the sim bar; late_ticks stays 0 as the tick still fits the 33 ms.
- The first serve run was void: clients joined, then got no whole first snapshot (`HostSilent`), so the seats freed and the AI played alone. The cause was `Host.sent`, which paced the far blocks for the whole host, so with two or more players each saw the same few far blocks; the count is now per player (da8e89f).
- Trend: `battle-coop-1t` in content/bench/benches.json (coop with the room, the seats and the judge, 1,800 ticks after 1,800 skipped, paced, p99 at most 8 ms), recorded in bench/results/gate.jsonl; it records over the bar.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the co-op tick on deb19 misses 8 ms at p99 in real time (8.3 ms paced, 8.5 ms served) though back-to-back it is 1.8 ms: choose between profiling the idle-gap cost, the host's clock governor, and a bar measured in real time
- [ ] learning: performance (our design): a tick measured back-to-back understates the host's by about four times on deb19; gate the sim with the ticks paced as the host runs them
- [ ] learning: performance (our design): the melee state costs the sim 24-40 % at p50 on the crush and bench scenarios against main before melee, with 24 B an agent in the World and 2.34 MB in the host's rewind history
- [ ] backlog: the host should serve each player's far blocks by that player's own snapshot count (done in da8e89f); a net bench with 2+ clients through the real wire would have caught it before

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 measured the four gates on the co-op scenario; added battle-coop-1t
- 2026-12-20 review fixes: players who play in the serve run, a per-player far-block count, melee baseline before wind and swing, the sim bench with seats and judge, paced
