---
phase: finalize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 5,000 agents render at 1920x1080 on gpc21 under the quiet-host runner at 60 fps with p99 at least 30 fps, along a fixed scripted camera path that puts the whole army in view at its worst
  - Placeholder block sizes come from content, and the report says that posing CPU counts toward the frame budget
  - The report names the LOD tiers used and their cost
  - OpenGL is the graphics API (D-QW32LQPJMJ5U6ITM)
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-battle-render

## Purpose
Measure whether 5,000 blocky rigid-part agents can be drawn, against a stub server so it need not wait for the sim. LOD tiers are added only as far as the budget needs.

## Scope
In: A renderer of 5,000 rigid-part agents driven by a stub server, with LOD as needed.
Out: Final art, the real sim and the host-server load, which s-render-gate adds.

## Context & constraints
The art is rigid blocks (D-2LJ2I6WHLDORPTKO), so instancing is the starting point. On mork's reference machine posing 300 humanoids cost 2.4 ms of CPU and drawing them 5.6 ms of GPU, so thousands need LOD.

## Next
Finalize: promote or drop the Harvest items, then close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- `mise run bench:render` on gpc21 (RTX 3080 Ti, driver 550.163.01, offscreen EGL, no display), 2026-12-19 17:21 UTC at 3846b1d, with the six-block person (D-2LJ2I6WHLDORPTKO), provisional until the quiet-host runner: 5,000 agents (4,000 on foot, 1,000 riders on horses) at 1920x1080 with 4x MSAA along the 64 s path of `content/render/scenarios/render_bench.json`, 3,780 fixed 1/60 s steps measured after 60 warm-up frames. The run started when the 1-minute load fell under 2.0 on a host shared with other users: load 1.90 / 15.09 / 18.43 (1 / 5 / 15 min) before, 1.91 after tiered, 1.92 after full; GPU 219 MiB of 12 GiB used, 0 % busy and no compute apps before (41 % before the full run is the tiered run's tail). In brackets, the five-block run of the same path (load 1.47).
  - tiered: frame p50 0.56 ms / p99 0.95 ms (1,773 / 1,056 fps) [0.56 / 0.97]; the 2,279 frames with all 5,000 agents in view 0.55 / 0.63 ms (1,832 / 1,578 fps) [0.54 / 0.60]
  - frame parts, p50 / p99 ms: CPU feed (stub) 0.13 / 0.15 [0.13 / 0.16], CPU pose 0.38 / 0.70 [0.38 / 0.66], upload 0.02 / 0.06 [same], submit 0.03 / 0.04 [0.03 / 0.05], GPU 0.25 / 0.37 [0.25 / 0.36]
  - The frame time is the CPU's span from one frame's start to the next, so posing counts toward the frame budget; with an offscreen surface it holds no present or compositor cost, which a window adds
  - Nothing is culled, so every frame poses and draws all 5,000 agents. Tiered, the heaviest frame (14,964 blocks [14,080] at 51.13 s) is a close view with 1,218 agents in view, not a whole-army frame; the full-detail run below is the true upper bound of any frame
- LOD tiers, from `content/render/render.json` and `content/render/bodies.json`: full under 60 m (person 6 blocks [5], horse 8 plus a seated rider 6 [5]), mid under 160 m (person 2, horse 3 plus rider 2), far beyond (1 each); the sixth block is drawn only in the full tier. Per frame, mean / most agents: full 197 / 966, mid 824 / 3,655, far 3,977 / 5,000; full-tier blocks 1,347 / 6,500
- Their cost, from the same run with `--detail full` (every agent at full, 38,000 blocks [33,000], +15 %): frame 1.95 / 2.19 ms (513 / 457 fps) [1.73 / 1.99], all in view 1.95 / 2.19 ms [1.73 / 2.03]; pose 1.66 / 1.72 ms [1.46 / 1.53], upload 0.13 / 0.20 ms [0.11 / 0.19], GPU 0.71 / 1.22 ms [0.63 / 1.13]. Pose and GPU grow with the blocks (+14 % and +13 % at p50). The tiers cut pose by 4.4x and GPU by 2.8x, but 5,000 agents need no LOD for 60 fps on this host; the criteria (60 fps, p99 at least 30 fps at 1920x1080) hold with a wide margin at either detail
- A run taken at load 17.7 (a waitfor predicate that read /proc/loadavg through mawk never failed) gave the same tiered figures (0.56 / 0.99 ms) and was discarded
- Every block size, pivot, swing and colour comes from `content/render/bodies.json` and the army's colours; a bad document stops the client naming the key (tried an unknown key, and a stride of -1.5)
- OpenGL 4.6 core through vendor/gl: one instanced draw of a unit cube for every block, per-instance 3x4 matrix and colour, refilled each frame
- A GL error after the renderer opens or in the first frame stops the client naming the step; the multisampled frame resolves into a target of its own format, so the copy to the window works whatever format the window has
- Shots every 4 s of the path: /scratch/agent2/horse-and-sword/U-KZ2BU6NYPVNDI2LD/shots/
- Close-up shots of the six-block person, every 0.5 s of a close-up scenario (a scratch copy of the content with 15 walkers, 6 riders and 80 far-side men, `--scenario closeups --shots`): /scratch/agent2/horse-and-sword/U-KZ2BU6NYPVNDI2LD/six-blocks/. A walker side on (shot-5.0s) and three quarters from the front (shot-10.0s): the legs stride in opposite phase, each against its own side's arm, and do not cross the torso or each other. A rider side on (shot-15.0s) and from the front (shot-19.0s): the legs hang either side of the horse, feet slightly forward and about 0.2 m below the belly line as a rider's legs hang (hip at 1.45 m, a 0.82 m leg tilted 12° puts the foot at about 0.65 m against the belly at 0.85 m), the arms forward to the reins; the legs only touch the flank and nothing clips through the horse. Mid distance (shot-23.0s at about 35 m, shot-27.0s across the 60 m switch): strides still read at 35 m
- Owner's `placeholder-look` answer (choice `good-for-m0`, drive-calls sheet 2026-12-19): the look stays as it is until after the M0 exit call
- `mise run check` and `mise run smoke` (llvmpipe under xvfb) pass
- Quiet-host render gate: bench render-tiered through the runner on gpc21, with the five-block person, recorded in bench/results/gate.jsonl at commit 0c54d3c, status within, 5 repeats, no retries. Load1 0.43 before (limit 2.0), GPU 0 % busy, 219 MiB VRAM, no compute apps. Frame p50 0.56 ms (repeats 0.56-0.57) and p99 0.94 ms (worst repeat 1.00) against p50 <= 16.67 and p99 <= 33.3 ms. Criterion 1 holds on the quiet-host runner.
- Quiet-host render gate at 08b6f02 (six-block person) not taken: waiting from 17:24 to 18:24 UTC for the 1, 5 and 15 minute loads all under 2.0 (a numeric test) timed out after 60 min, at load 19.58 / 16.34 / 17.01 with the GPU idle (209 MiB, 0 %); gpc21's CPU was shared with other users throughout, so the gate run through `mise run bench:gate` is still owed at this head. The gate.jsonl record above is the five-block person's
- Render gate with six blocks, at 7f11fe4 on gpc21 (record in bench/results/gate.jsonl): within, frame p50 0.57 ms and p99 0.98 ms over 5 repeats (variation 1.3 % and 1.7 %), against 16.7 ms for 60 fps. The owner asked to run it under some load rather than wait for a quiet host: the runner's 1-minute probe read 2.00 (limit 2.0) and 1.84 after, while the 5- and 15-minute loads were 11.8 and 10.8, and the GPU was idle before (0 %, 209 MiB). The figures match the coder's quiet-host six-block numbers (0.56 / 0.95 ms), so the load cost little; the frame budget has a 17x margin either way.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: toolchain, library (SDL3): `SDL_VIDEO_DRIVER=offscreen` gives a GL 4.6 context on the NVIDIA GPU through EGL with no display or X access, so render benches run on a headless host
- [x] learning: correctness, our design: GL may hold submitted commands until something flushes them, and an offscreen surface's swap need not; without our `glFlush` after each frame its TIME_ELAPSED query also spanned the CPU's next frame (1.26 ms reported against 0.18 ms of GPU work)
- [x] learning: toolchain, language: `pomar check .` from the repo root resolves a project's bare imports (`import "look"`) against the root rather than the main file's folder, so the client's modules import `./look`; `pomar check client` takes either
- [x] learning: friction, language: `pomar build -o dir/file` does not make `dir`, and tinygen fails with "cannot open … for writing"
- [x] learning: performance, language: posing in a `--release` build, which keeps overflow checks, costs about 44 ns a block on one core (38,000 blocks in 1.66 ms, and 33,000 in 1.46 ms before the sixth block), so 5,000 agents need no LOD on the CPU
- [x] learning: performance, our design: refilling the instance buffer by orphaning it each frame costs 0.13 ms for 38,000 blocks of 52 bytes, so persistent mapping is not needed at this scale
- [x] learning: correctness, our design: a Catmull-Rom camera path overshoots between unevenly spaced keys; a first path went under the ground, found by sampling it offline
- [x] decision: the person's five blocks (D-OAAYNJPTJ2CBZS4Z says head, torso, arms, legs) are head, torso, two arms and one legs block, so a walk shows in the arms only; two legs and one arms block is the other reading. The owner's call on the look; it is content, so either is a data change → resolved by D-2LJ2I6WHLDORPTKO (the owner chose six blocks; supersedes D-OAAYNJPTJ2CBZS4Z)
- [x] process: this slice and s-battle-sim each wrote a content reader while they ran in parallel, and the rebase folded this one's additions (`Reader.load`, `flag`, `vec3`, `vec2`) into `core/content/reader`; a core piece two parallel slices both need could be named when the wave is planned
- [x] backlog: the content layout the spikes share (a folder per system, each scenario one file under its `scenarios/`) is a placeholder until mod packs are designed
- [x] backlog: nothing is culled: every agent is posed and drawn each frame; revisit in s-render-gate with the sim's load on the same host
- [x] backlog: the seated rider is a body of its own in content/render/bodies.json that repeats the person's head, torso and arm values and states a gait and swings it never uses, so a change to the person is made twice; a body variant that states only what differs (a seated pose of the person) could come with the mod-pack design

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 core/content/reader gains the reads the render needs
- 2026-12-19 client renders the stub's 5,000 agents along the bench path; `mise run bench:render` measures it
- 2026-12-19 GL errors fail the client; the resolve goes through a target of its own format
- 2026-12-19 the bench report says nothing is culled and full detail bounds every frame; bench rerun after the rebase
- 2026-12-19 the person is six blocks (D-2LJ2I6WHLDORPTKO): walking legs stride against the arms, and riders are a seated body with legs astride
- 2026-12-19 bench rerun with six-block people, tiered and full; close-up shots of walkers, riders and a mid-distance view checked
- 2026-12-19 phase execute → finalize
