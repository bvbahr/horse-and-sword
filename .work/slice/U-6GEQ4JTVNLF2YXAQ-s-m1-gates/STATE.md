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
All four criteria measured and met; the unit awaits review and the owner's call on the provisional render numbers.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Sim, deb19 (i5-7500, load 0.15 before, 0.49 after), 1 thread, coop, 3600 ticks, release: p50 1.23 ms, p99 1.69 ms (bar 8 ms), worst 1.8 to 5.2 ms. The gate runner's own record (5 repeats, load 0.29 before, 0.60 after): p50 1.228, p99 1.692 (worst repeat 1.713), variation 0.5 %, status within, commit 263ad12. The steer phase is 1.07 of the 1.23 ms p50, the grid 0.15 ms, the resolve 0.01 ms. The run covers the march and the clash (2,068 of 5,040 alive at tick 3600).
- Melee state's cost: the one per-agent field melee added to the World is `guard` (an `int`, 8 B). A World costs about 158 B an agent (11 f32, 2 u8, 10 int and a 32 B blow slot), 150 B before: 790 KB for 5,000 agents against 750 KB, so the guard is 40 KB (5 %). Tick time against `ea46992^1` (main before s-melee-in-client), same box, 3 interleaved runs each, coop, 1 thread: before p50 1.31 / p99 1.75-1.79 ms, now p50 1.23 / p99 1.68-1.69 ms. The tick is not slower with melee; it is about 6 % faster, because an agent in its wind-up no longer looks for a target again.
- Render, gpc21 (RTX 3080 Ti, release client, offscreen SDL, 1920x1080, 4x MSAA, tiered, its own host thread), `client --bench --scenario ai_battle`, the 200 s co-op battle, 3 runs, ~196,000 frames each: frame p50 0.86 / 0.84 / 0.84 ms, p99 1.22 / 1.10 / 1.27 ms (bars 16.7 and 33.3); gpu p50 0.32 ms. The host thread's sim p99 1.09-1.52 ms, 0 late ticks. Load1 1.3-3.0 (16 cores, shared), GPU 0-39 % and 209-219 MiB before and after the runs: provisional. Not a committed render gate (owner's answer of 2026-12-20).
- Serve, deb19 real time (server release, `--hosting coop`, 10.11.1.19:17777) with 8 real clients on gpc21 over the LAN (`client --bench --scenario ai_battle --join`, 320x180, one key file each, so seats 0-7 were taken): 6,965 ticks over 232 s, 0 late_ticks, 24,146 datagrams, 874,870 bytes; the battle was decided at tick 3718. deb19 load 0.11 before, 0.18 mid-run; gpc21 load 5.0 during (the clients). The clients stand still (the scenario's script gives no steer or blow), so this serves the snapshots of 8 seats and the AI's fight, not 8 players' orders and blows.
- Trend: `battle-coop-1t` in content/bench/benches.json (coop, 1 thread, 3600 ticks, p99 at most 8 ms, same format as the crush's), first record in bench/results/gate.jsonl.


## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: a bot client that joins a real host over UDP and plays the net bench's bots (steers, blows, guards) in place of the render client's idle script, so the serve gate loads the host with 8 players' orders
- [ ] learning: performance (our design): the co-op battle's tick is 1.2 ms at p50 and 1.7 ms at p99 on deb19 at 1 thread with the AI, avatars and melee, a fifth of the 8 ms bar

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 measured the four gates on the co-op scenario; added battle-coop-1t
