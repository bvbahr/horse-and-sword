---
phase: execute
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 5,000 agents render at 1920x1080 on gpc21 under the quiet-host runner at 60 fps with p99 at least 30 fps, host server and client together, along the scripted camera path of s-battle-render
  - The loopback encode cost is reported separately
  - The owner checks turd1 by hand with 1,000 agents at 1920x1080, single player (host and client on turd1), aiming at 60 fps with p99 above 30, with no gate, and the result is recorded in Evidence (D-SI2UIL3H3IARI4KM)
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-render-gate

## Purpose
Run the render gate with the host server and the client on one machine, as a single-player host runs them.

## Scope
In: The gate run, with the real sim from s-battle-sim.
Out: Tuning beyond what the gate needs, and any gate on turd1.

## Context & constraints
Single player runs the same host server on loopback, so the gate measures server and client together (D-BL4EQ7G7ZG3F3M3I). gpc21's GPU is free (the owner freed it), but the host is shared, so a gate run waits for a quiet load.

## Next
The owner checks turd1 by hand (criterion 3), then finalize.

## Evidence
- **Gate met, criterion 1.** Bench render-gate at 547a0d2 was `within` in bench/results/gate.jsonl, with 5 repeats under the runner's own quiet probe.
  - The runner waited 7m32s to get quiet. Before the run load1 was 1.83 and the GPU was at 0 %. After it, the loads were 1.19 / 6.05 / 11.03 (1, 5 and 15 minutes).
  - Frame times: p50 0.57 ms and p99 1.31 ms (about 1750 / 760 fps), against 16.67 / 33.3 ms.
  - The frame includes taking in and interpolating the snapshots.
  - Reproduce with `mise run bench:gate -- --bench render-gate render`.
- **Full detail, as an upper bound.** Bench render-gate-full (every agent in the nearest tier) was `within`: p50 1.48 ms, p99 1.99 ms.
  - Before the run load1 was 1.10. After it, the loads were 1.42 / 2.88 / 8.11.
  - Reproduce with `mise run bench:gate -- --bench render-gate-full render`.
- **Loopback encode cost, criterion 2.** This is the host's cost per snapshot sent, with the medians of 5 repeats:
  - encode p50 0.21 ms, p99 0.54 ms. It counts the captures of the ticks since the last snapshot plus building its datagrams.
  - handing the datagrams to the socket is printed apart, as "host transmit per snapshot". A single local run gave p50 0.11 ms and p99 0.20 ms.
  - the client's decode is p99 0.28 ms per snapshot.
  - the host's sim tick is p99 2.70 ms, on one thread.
  - About 2.6 KB goes out per snapshot.
- **Shape.** One process, with real UDP on 127.0.0.1.
  - The client spawns core/net/serve on a thread. The host keeps the battle, and the client knows only what reaches its socket. It draws 66 ms behind the newest snapshot (D-HIF5COZLUTITDA4D).
  - Single player is "the same host on loopback" (D-Y2CTB5SOQUWWXMAL). The server binary is still the empty stub.
  - The runner stages one program per bench, and GL must stay on the main thread.
  - One process therefore measures exactly what a single-player install runs, with no second process to start, find or orphan. The cost of the sockets is still paid.
- **Crush on the battle tour.** The crush fits a 200 x 160 m field, so along s-battle-render's path it is small in the wide views. The close keys at 44–58 s look at empty ground.
  - The tiered figure is therefore lighter than render-tiered's close views. The full-detail run is the bound that holds whatever the camera sees.
  - Dead agents stay drawn as fallen bodies, so all 5,000 are posed every frame. Only about 300 are alive at the end.
- **Shots.** Three moments of the path are in `/scratch/agent2/horse-and-sword/U-TDKFPLVQOBGNZ6VX/shots/`:
  - shot-0.0s.png: the four formations from above, before contact;
  - shot-24.0s.png: the line at ground level;
  - shot-40.0s.png: the melee, with the fallen lying down.
  - Reproduce with `client --scenario render_gate --shots <dir> --shot-every 8` and `SDL_VIDEO_DRIVER=offscreen`.
- **View clock.** The client no longer re-anchors to each snapshot's arrival. client/view_clock.pmr smooths the arrivals' estimates of the host's clock and slews toward them at most 5 % of real time. The tuning is net.json's clock_smoothing, clock_slew and clock_snap_ms.
  - The shown time is held, never moved back. Under slewing it cannot go back at all, since each frame advances it by at least 95 % of the frame.
  - Check: `client --bench --scenario render_gate --least-frame-ms 16.7 --frames 900` holds frames to a 60 Hz display's pace (p50 16.1 / p99 16.7 ms).
    - It reported "client view clock: 1009 frames, 0 held where the view would have gone back".
    - The correction per frame was p50 0.00, p99 0.90 and worst 0.92 ms of host time, about 5 mm of a running agent. The old anchoring stepped by up to half a 33 ms tick 20 times a second.
- **Host pacing on Windows.** The host now waits through core/net/pace.
  - On Windows that is a high-resolution waitable timer per thread (c/pace_windows.c). Where the system has none, it raises the timer period to 1 ms once and uses a plain waitable timer.
  - On unix it is os::sleep as before.
  - `pomar build client --target windows-x64` compiled c/pace_windows.c under zig. It stopped only at linking SDL3, which this host lacks.
  - It has not run on Windows here.
- **Hosted path under check.** `mise run smoke` and the Windows workflow's client step now also run `client --scenario render_gate --frames 60`.
  - Under llvmpipe here that takes about 2 s, and it passed in smoke.
  - windows.yml cannot run from this host. The lead dispatches it.
- **turd1, criterion 3.** Open. The owner checks it by hand.

## Harvest
- [ ] learning (language, friction): a thread pomar spawns runs a plain `*fn`, and that function cannot be `#alloc`. So the host thread can neither make arenas nor spawn the sim's Runner workers.
  - The host therefore steps the sim on one thread. That is 2.7 ms p99 for the crush, well within the 33 ms tick.
  - A multi-threaded host has to be given its workers and arenas by main.
- [ ] learning (our design, performance): the 20 Hz snapshot encoder is cheap at 5,000 agents over loopback, at 0.54 ms p99 per snapshot. Single player can afford the full network path.
- [ ] learning (language, correctness): a `#block` parameter's `return` leaves the function the block is written in. A frame loop can therefore take its feed as a block and still fail its caller. The caller has to hold no `own` value across that block, which is why the hosted run is split into show_battle, watch and follow.
- [ ] backlog: the server binary runs core/net/serve headless, so a dedicated host is the same code as the single-player one.
- [ ] backlog: the host sends the roster (side and unit of each agent) at join. Today the client spawns the battle from the content both ends hold, to learn it.
- [ ] backlog: a camera path made for the crush, whose close keys fall on the melee. The gate stayed on s-battle-render's path, as the slice asked.
- [ ] decision: render scenarios name their feed ("army" or "battle"), and sides, camera paths and unit dress are render content of their own.

## Log
- 2026-12-19 initialized
- 2026-12-19 owner: netcode-model answered snapshots-66ms; the loopback encode measured is the 20 Hz snapshot encoder
- 2026-12-19 phase initialize → execute
- 2026-12-19 the client draws a battle its own host thread runs and sends over the loopback (render_gate scenario, benches render-gate and render-gate-full)
- 2026-12-19 gate taken on gpc21: render-gate and render-gate-full within
- 2026-12-19 fix round: the view clock slews toward the host clock instead of jumping with each snapshot
- 2026-12-19 fix round: the host waits on a fine timer on Windows
- 2026-12-19 fix round: smoke and the Windows workflow run the hosted battle for 60 frames
- 2026-12-19 fix round: a camera path made for the crush (crush_close) and its bench render-gate-crush
