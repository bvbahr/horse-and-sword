---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A play run's report says when its longest frame fell, counted from the first frame, and what part of the frame it was spent in
  - The cause is shown by a cold and a warm shader cache on Mesa, or named otherwise from measurements
  - The work that caused it is done before the client joins the host, so that a cold start's first frames in battle are not stalls
awaiting: owner
awaiting_since: 2026-12-21
---

# task/t-first-frame-freeze

## Purpose
The owner's client on turd1 (Mesa, Iris Xe) froze for one 4.4 s frame before the clash, long enough for the host to hand the avatar to the AI. A cold shader cache after new shaders is the suspect. The client should do such work before it joins.

## Scope
In: the play run's longest-frame line; one unshown warm-up frame before a play client joins or hosts.
Out: Bench and Shots modes, the --ui-fixture overlay, and what a cold start shows while it waits.

## Context & constraints
The freeze was on turd1 (Mesa 25.0.7, Iris Xe), which only the owner can run. Its report placed it before the clash and no closer.


## Next
Hold: the owner's run on turd1 with main on both machines: join, play past the clash, close the window, send both reports (the warm-up and longest frame lines settle this unit; the snapshot wait and starvation lines show what packing did)

Hold: one cold start on turd1, host up on deb19: env MESA_SHADER_CACHE_DISABLE=true mise run run:join -- --join 10.11.1.19:7777, walk for ten seconds, close the window, send the client's report. Settled when the warm-up line takes seconds and the longest frame does not.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Cause: shader compilation, shown on Mesa's llvmpipe and on NVIDIA; not measured on Iris Xe. Feed, pose,
upload, overlays, swap and window events stayed small in every stalled frame.

- llvmpipe links the programs in part (0.1-0.9 s cold) and compiles the rest at the first draw: a first frame
  of 2.8-5.7 s cold, nearly all of it in the draw calls, the block pass most (2.0-2.6 s cold in one probed
  run). Its cache pays in full only from the second cached start (first: 2-4 s still, second: 0.3 s); why is
  not known.
- NVIDIA compiles at link: a cold start takes 4.1-8.3 s before the join, and no frame stalls.
- One cold run of the report-only build reproduced the owner's symptom: a 5677 ms frame 0, the host's "seat 0
  silent for 3s", and the client then ending with HostSilent.

Criterion 1: b615427. The report ends with "client longest frame: X ms, frame N, T s after the first frame"
and that frame's feed, pose, upload, draw, overlays, swap, paced wait and events; client/felt_test.pmr keeps
the record.

Criteria 2 and 3: before is b615427 (05f6e06 and the report alone), after is 089c440. Release builds, two
rounds, coop_players joined to a coop server at 1920x1080, each cold directory fresh and then reused; ms,
round 1 / round 2, from client start. The host was loaded throughout (load average 7-22).

| driver, cache | build | joins | first snapshot | warm-up | longest frame |
|---|---|---|---|---|---|
| llvmpipe cold | before | 2469 / 2344 | 2674 / 2549 | - | 4385 / 5677, frame 0 |
| llvmpipe cold | after | 6528 / 6979 | 6733 / 7184 | 4355 / 4816 | 291 (6.2 s) / 361 (9.9 s) |
| llvmpipe 2nd | before | 739 / 808 | 944 / 1018 | - | 3014 / 4048, frame 0 |
| llvmpipe 2nd | after | 4066 / 4244 | 4271 / 4448 | 3364 / 3493 | 373 (1.4 s) / 294 (5.5 s) |
| llvmpipe 3rd | before | 638 / 788 | 841 / 993 | - | 322 / 373, frame 0 |
| llvmpipe 3rd | after | 773 / 846 | 980 / 1052 | 139 / 149 | 644 (11.0 s) / 284 (8.3 s) |
| NVIDIA cold | before | 4079 / 5394 | 4284 / 5599 | - | 20 / 16, frame 0 |
| NVIDIA cold | after | 8315 / 5961 | 8519 / 6165 | 18 / 16 | 17 / 15, frame 0 |
| NVIDIA warm | before | 148 / 126 | 353 / 330 | - | 23 / 23, frame 0 |
| NVIDIA warm | after | 145 / 148 | 352 / 353 | 15 / 10 | 10 / 10 |

Every longest frame above is in the draw part but NVIDIA's (all parts single-digit or teens). After the fix,
llvmpipe's longest is an ordinary loaded frame, not a first one (p50 in these runs 212-286 ms, both builds).

Unchanged picture: --shots of render_bench and terrain_showcase are pixel-identical between the builds, and
with a build made to warm up before --shots. render_gate_melee --card differs from run to run of the same
build; before-to-after and before-to-warmed differ by no more than that, and its force bar strip is identical
at 0 s. `mise run check` and `mise run smoke` pass.

render:gate figures were not taken: the host never read quiet (load 7.6-14 against the gate's 2.0). Bench mode
does not run the warm-up.

Not shown: criterion 3 on turd1, where nothing yet places the 4.4 s frame at the first draw. A cold start there, read
by its "drew a warm-up frame" and "longest frame" lines, settles it.

Opus review: no high or medium finding, six low; four taken (a stall the window is closed on is kept, content errors
come before the warm-up, two comments), the --ui-fixture overlay left cold. By its count of Mesa's cache entries, a
played run on llvmpipe builds nothing after the warm-up, by day or at midnight with the standard HUD.
- turd1, 2026-12-21, main at ab36b21 or later: warm-up 12 ms, first snapshot 629 ms after the client started, longest frame 53.5 ms (73.9 s in, 42.3 of it in the swap). No freeze, but the shader cache was warm, so criterion 3 is still unshown there. The run that froze had its first snapshot 5712 ms after the client started, which fits a cold cache.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: Shader compile cost lands at link on NVIDIA and largely at the first draw on llvmpipe, so a
  renderer draws one frame through the real path before anything waits on it; llvmpipe's cache pays in full only
  from the second cached start.
- [ ] learning: Under a mise task Mesa's shader cache is $HAS_OUT/cache, so it is per checkout path and cold in
  a new checkout or after a clean.
- [ ] backlog: A client whose own frame stalls for silence_ms (5 s) ends with HostSilent, blaming the host.
- [ ] backlog: A cold start leaves the window blank and its events unread for seconds (link and warm-up); what
  to show is the owner's look call.
