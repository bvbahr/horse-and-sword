---
phase: finalize
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 5,000 agents render at 1920x1080 on gpc21 under the quiet-host runner at 60 fps with p99 at least 30 fps, host server and client together, along the crush's own camera path (crush_close; the owner moved it from s-battle-render's path on 2026-12-19)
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
Finalize: harvested; close.

## Evidence
- **Gate met, criterion 1.** Bench render-gate at 547a0d2 was `within` in bench/results/gate.jsonl, with 5 repeats under the runner's own quiet probe.
  - The runner waited 7m32s to get quiet. Before the run load1 was 1.83 and the GPU was at 0 %. After it, the loads were 1.19 / 6.05 / 11.03 (1, 5 and 15 minutes). The 5- and 15-minute loads show other people's work running during the run of about 6 minutes: the probe checks only its start and end.
  - Frame times: p50 0.57 ms and p99 1.31 ms (about 1750 / 760 fps), against 16.67 / 33.3 ms.
  - The frame includes taking in and interpolating the snapshots.
  - Reproduce with `mise run bench:gate -- --bench render-gate render`.
- **Full detail, as an upper bound.** Bench render-gate-full (every agent in the nearest tier) was `within`: p50 1.48 ms, p99 1.99 ms.
  - Before the run load1 was 1.10. After it, the loads were 1.42 / 2.88 / 8.11. The 5- and 15-minute loads still carry others' earlier work, which the probe cannot see during the run.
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
  - One process runs the shape a single-player install will: the host's sockets, encoding and decoding are paid in full, and there is no second process to start, find or orphan.
  - It is not yet the whole of single player, though:
    - the host steps the sim on one thread;
    - the avatar sends no input and the client predicts nothing;
    - the client takes the roster from the content, not from the host.
- **Crush on the battle tour.** The crush fits a 200 x 160 m field, so along s-battle-render's path it is small in the wide views. The close keys at 44–58 s look at empty ground.
  - The tiered figure is therefore lighter than render-tiered's close views. The full-detail run is the bound that holds whatever the camera sees.
  - Dead agents stay drawn as fallen bodies, so all 5,000 are posed every frame. Only about 300 are alive at the end.
- **Shots.** Three moments of the path are in `/scratch/agent2/horse-and-sword/U-TDKFPLVQOBGNZ6VX/shots/`:
  - shot-0.0s.png: the four formations from above, before contact;
  - shot-24.0s.png: the line at ground level;
  - shot-40.0s.png: the crush as a distant strip; the melee itself is close only on the crush path (shots-crush/).
  - Reproduce with `client --scenario render_gate --shots <dir> --shot-every 8` and `SDL_VIDEO_DRIVER=offscreen`.
- **Crush path, for the owner's choice.** Bench render-gate-crush runs the same hosted crush along crush_close, which flies down into the melee and along both fronts. It was `within` at b7f3c63: frame p50 0.92 ms and p99 1.48 ms. Host encode was p50 0.21 / p99 0.53 ms and client decode p99 0.28 ms.
  - The runner waited 15m4s for quiet. Loads were 39.12 / 20.59 / 11.60 when the wait began and 1.73 (load1) before the run.
  - After the run they were 1.26 / 5.77 / 10.47. The 5- and 15-minute loads still carry the busy host before the run.
  - Reproduce with `mise run bench:gate -- --bench render-gate-crush render`.
  - Shots are in `/scratch/agent2/horse-and-sword/U-TDKFPLVQOBGNZ6VX/shots-crush/`:
    - shot-8.0s.png: the whole crush from low and wide;
    - shot-24.0s.png: down at the front, with the fallen in the gap;
    - shot-32.0s.png: in the melee.
  - The gate on the criterion's path (render-gate, at 547a0d2) stands as recorded. The owner decides which path the gate stands on.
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
- Windows: workflow run 50540042361 on the branch (ea6aada) passed, including the client's single-player run of render_gate (host thread, Winsock, the Windows pacer, the stop): https://github.com/bvbahr/horse-and-sword/actions/runs/50540042361. The independent review's fix round was verified: every fix holds.
- A 1,000-agent crush (content/battle/scenarios/crush_1k.json, render scenario crush_1k on the crush_close path) for the owner's turd1 check. On gpc21 it drew at frame 0.21 / 0.39 ms, then the client panicked at client/bench.pmr:103 (allocation failed: setup is full): the bench keeps every frame's sample, and fast frames over the real-time path made 253,222 of them.
- **Bench memory bounded; the crush_1k panic fixed.** A bench no longer keeps a sample per frame. Each frame is counted into fixed-size histograms (core/stats/histogram.pmr) when it is final, and the stage holds only the GPU_LAG + 1 frames whose times are still arriving. Memory is the same for 200 frames or 250,000.
  - Why a histogram: real-time frames come as fast as the machine draws, so no frame count can be fixed beforehand, and a refusal beyond a stated rate would stop a run the owner means to leave going. The count and the worst are exact. Buckets are exact below 256 ns and 256 to each power of two above, so a bucket is 16 µs wide from 4.2 to 8.4 ms, 33 µs to 16.8 ms and 65 µs to 33.6 ms. A percentile is read as the top of its bucket, never above the worst: it is never under the true value and over it by less than a bucket (at most 0.4 %), so a pass against a limit is a real pass. The report format and benches.json are unchanged. core/stats/histogram_test.pmr guards it: bucket bounds and round trips at 0, 255, 256, 511, 512, 33.4 ms and the largest u64, percentiles against the sorted nearest rank on 1, 2, 100 and 7 spread values, and an off histogram recording nothing.
  - Play mode records nothing for a report: the host's job says `measure`, and the host's, the client's decode and the view clock's histograms are empty then. Only bench mode fills them. The decode time of a dropped datagram now counts toward the snapshot being taken in.
  - Check on gpc21 (release, offscreen, `client-fix`):
    - `--scenario crush_1k --bench` ran to the end: 254,491 frames, p50 0.21 / p99 0.36 ms, in 64 s; peak RSS 119 MB. Load1 was 0.70 before and 1.05 after.
    - After the top-of-bucket fix (figures now read up, not down): crush_1k 251,739 frames, p50 0.21 / p99 0.34 ms, loads 1.10 / 1.97 / 5.91 before and 1.30 / 1.85 / 5.60 after. render_gate_crush ran twice, 0.93 / 1.68 ms (load1 1.3 before, 1.97 after) and 0.95 / 1.52 ms (load1 1.97 before, 2.27 after), the host a little busier than at the 0.92 / 1.48 record.
    - `--scenario render_bench --bench`: p50 0.57 / p99 0.96 ms against 0.57 / 0.94 ms for the build before the fix, with the same tier lines, frame counts and most-blocks line. Load1 0.57.
    - `--scenario render_gate_crush --bench`, three runs alternated with the pre-fix build at load1 1.3–1.5 (5- and 15-minute loads still 9–13 from others' earlier work): fixed 0.92 / 1.48 and 0.92 / 1.49 ms, pre-fix 0.92 / 1.48 ms. That matches the recorded 0.92 / 1.48. A first run at load1 5 to 20 gave 1.15–1.46 / 1.84–4.06 ms for both builds alike, so the host's load moved it, not the change.
    - Play mode `--scenario crush_1k --frames N`, peak RSS by `/usr/bin/time -v`: 117,120 kB at 2,000 frames and 117,216 kB at 20,000. It does not grow with frames.
  - `mise run check` and `mise run smoke` pass.
- Owner's turd1 hand check (sheet drive-calls/2026-12-19d, answered 2026-12-19): Debian 13, Mesa Intel Iris Xe (TGL GT2), release build, crush_1k --bench, 1,000 agents single player with host and client in one process: frame p50 1.09 / p99 1.58 ms (914 / 632 fps) over 54,402 frames; whole army in view 0.98 / 1.38 ms; host sim tick p99 0.61 ms, encode p99 0.25 ms, 484 bytes per snapshot; view clock held back 0 times. Within 60 fps and p99 above 30 by about 10x. The window fit the laptop's screen, so it drew at 1916x1041 rather than 1920x1080 (6 % fewer pixels), which does not change the reading at this margin. The owner chose crush_close as the gate's camera path, so the gate of record is render-gate-crush: 0.92 / 1.48 ms.

## Harvest
- [x] learning (language, friction): a thread pomar spawns runs a plain `*fn`, and that function cannot be `#alloc`. So the host thread can neither make arenas nor spawn the sim's Runner workers.
  - The host therefore steps the sim on one thread. That is 2.7 ms p99 for the crush, well within the 33 ms tick.
  - A multi-threaded host has to be given its workers and arenas by main.
- [x] learning (our design, performance): the 20 Hz snapshot encoder is cheap at 5,000 agents over loopback, at 0.54 ms p99 per snapshot. Single player can afford the full network path.
- [x] learning (language, correctness): a `#block` parameter's `return` leaves the function the block is written in. A frame loop can therefore take its feed as a block and still fail its caller. The caller has to hold no `own` value across that block, which is why the hosted run is split into show_battle, watch and follow.
- [x] backlog: the server binary runs core/net/serve headless, so a dedicated host is the same code as the single-player one.
- [x] backlog: the host sends the roster (side and unit of each agent) at join. Today the client spawns the battle from the content both ends hold, to learn it.
- [x] backlog: one core/net function for the host's tick and its command handling. serve.pmr's copies (150-159 and 116-128) repeat bench/net/snapshot_run.pmr's (107-120 and 83-98).
- [x] backlog: seat reading is written twice, in client/scenario.pmr Battle.read and in core/net/content.pmr (241-247).
- [x] backlog: the host counts the shared capture cost once per player (serve.pmr:200). That is right for one player and overstated for several.
- [x] backlog: snapshot Client.receive (core/net/snapshot.pmr:430-436) writes into history before it checks reader.failed, so a malformed datagram corrupts an older tick.
- [x] backlog (nits):
  - HOST_SILENT_S belongs in net.json.
  - [x] Bench-only arrays (samples, decode times, clock corrections) grow for ever in play.
  - [x] stage.pmr sizes the samples for fixed steps.
  - [x] The decode time of dropped datagrams is not counted.
- [x] backlog: core/net/probe.pmr `Series` grows by one value per frame through core/net/pilot, unbounded once the client uses pilot; and the per-tier mean in client/bench.pmr (127) divides by a time histogram's count rather than a kept count of its own.
- [x] backlog (owner's call): a fallen horseman is drawn as a lone lying person (content/render/units.json:6), and the horse vanishes.
- [x] decision (owner): which camera path the gate stands on. battle_tour is the criterion's path; crush_close is made for the crush.
- [x] decision: render scenarios name their feed ("army" or "battle"), and sides, camera paths and unit dress are render content of their own.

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
- 2026-12-19 render-gate-crush taken on gpc21: within; Evidence corrected on the shape and the loads; the review's findings harvested
- 2026-12-19 fix round: bench figures are counted into histograms, so a long or fast run keeps no per-frame memory
- 2026-12-19 fix round: histogram percentiles read as the top of their bucket, never under the true value; one constructor; a test
- 2026-12-19 Bounded frame-time histograms merged after one fix round and its verification; sheet 2026-12-19d out to the owner
- 2026-12-19 Owner answered sheet 2026-12-19d: turd1 holds at 1.09 / 1.58 ms; the gate stands on crush_close. Criterion 1 reworded to that path.
- 2026-12-19 phase execute → finalize
