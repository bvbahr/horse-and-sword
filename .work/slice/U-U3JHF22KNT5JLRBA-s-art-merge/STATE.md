---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - gritty_lowfi is the default look and the ground is flat (relief_scale 0) while the sim is flat; the sim's positions sit on the drawn ground
  - The avatar mark, the telegraph, the fight marks, march flags and plates, the controls card and the crosshair are drawn and readable in gritty_lowfi, shown in shots of a coop battle
  - The render gate holds on gpc21 with the merged renderer (frame p50 within 16.7 ms, p99 within 33.3 ms, D-BL4EQ7G7ZG3F3M3I)
  - The art branch's uplink ack overflow (B-JUUCNX2F22CDBP53, harvested on the branch but not on main) is checked against main's client/served.pmr and fixed if it applies
  - check, smoke, net:hash and save:resume pass
---

# slice/s-art-merge

## Purpose
The game is drawn in the gritty_lowfi art (D-ZH3RZGOSY5JDPI3L), which the owner merged in PR #2, with every play signal M1 and free look added still readable in it

## Scope
In: checking main after PR #2 (99fd0e2) against the criteria; fixing what the merge left unreadable or broken; the ack overflow if it applies
Out: banners per formation and avatar looks (s-banners-avatars); new art; hills in the sim

## Context & constraints
The owner merged face-variety (over art-style-sketches) into main as 99fd0e2; check, smoke, net:hash and save:resume pass on it with gritty_lowfi the default style and relief_scale 0. The art direction is D-ZH3RZGOSY5JDPI3L; the gates are D-BL4EQ7G7ZG3F3M3I. B-N5THL6FE6AJ4QXBA's notes list what the branch lacked.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Review: the owner's look at the shots (the taste calls in Harvest), then finalize.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Flat ground: client/main.pmr defaults `--style` to gritty_lowfi; content/render/render.json has terrain.relief_scale 0.0, so terrain::height_at is 0 and the renderer lays a one-cell ground. Shots on gpc21 (RTX 3080 Ti, offscreen) show feet and shadows meeting the ground and the fallen lying on it (render_gate_spectate at 14 s, coop_players at 20 s).
- Signals: headless shots of coop_players (with `--card`), render_gate_melee, render_gate_look, render_gate_command, render_gate_take_over and render_gate_spectate, each set against a pre-merge build (e75ec06). The merged renderer draws markers unlit, with no fog or shadow, but the post grade (exposure, ACES, saturation 0.78, contrast 1.12) still ran on them: the guard's blue (0.3, 0.6, 1.0) came out (117, 166, 193), luma about 157, against the overcast sky's (145, 150, 155), luma about 149; the blocked white came out (195, 198, 202) on that sky; the plates came out pale khaki and the blow ochre. Markers now write a coverage of 1 in the scene colour's alpha and every other surface 0; the MSAA resolve averages it, and POST_FRAG mixes graded and content colour by it, so a marker's edge ramps from the graded ground to its content colour. A first fix (4148785) tested the gbuffer's part id for 255 instead: the resolve averages that too, so every edge pixel failed the test and was graded, a light grey ring around each marker (row 318 of the melee shot at 8 s: (114, 159, 185) and (92, 121, 124) between grass (73, 88, 49) and the guard's (77, 153, 255); now (80, 137, 195), (82, 124, 152), (78, 107, 112) by coverage). In the look shot at 8 s, rows 440 to 500 (the far plates) hold 32,972 khaki pixels graded, 3,236 under the id test and 975 by coverage, the rest the full yellow (255, 219, 64); a far march pole three pixels wide in coop_players at 60 s shows (202, 183, 69) (255, 219, 64) (255, 219, 64). The guard, the blow, the plates, the march flag and the avatar mark show in their content colours; ink outlines on markers are graded as all ink is. The crosshair and the card are drawn after the grade and were readable before the fix and after it.
- Render gate on gpc21 at 4148785, `mise run bench:gate -- render` (records in bench/results/gate.jsonl), release client, 1920x1080, five repeats each: render-gate-crush, the gate of record (D-4RELTDOUQEOXWSWY), is within: frame p50 1.43 ms, p99 2.87 ms. render-gate-full is within: p50 2.34 ms, p99 3.81 ms. render-gate-follow is within: p50 1.84 ms, p99 4.24 ms. render-tiered (p50 0.64 ms, p99 1.60 ms) and render-gate (p50 1.25 ms, p99 5.14 ms) were voided as noisy: another user's six busy loops ran during them and load1 rose to 20.5. Load1 was 1.55 at the start and 1.17 at the end. nvidia-smi: RTX 3080 Ti, 219 MiB and 0 % before, 209 MiB and 94 % after. gpc21's CPU is shared, so these numbers are provisional.
- B-JUUCNX2F22CDBP53 does not apply to main: commit 4a0dbca bounds acks before the art branch's case can arise. snapshot::Client.owe (core/net/snapshot.pmr:473) owes one ack per run of contiguous blocks, up to 255, so the per-ack block count fits its byte. take_acks (core/net/snapshot.pmr:576) gives at most uplink::ACKS_MOST = 64 a packet, newest first. The rest stay owed for later packets until each has been sent the configured `repeats` times, so none is dropped. The only acks let go are those for ticks the history has already passed, which the host can no longer use. client/served.pmr:375 sends only what take_acks gives, and uplink::encode asserts the count is within ACKS_MOST (core/net/uplink.pmr:89) before it writes it as a byte (core/net/uplink.pmr:107). test_owed_confirmations_fit_one_command (core/net/snapshot_test.pmr) owes 300 acks and confirms each block `input_redundancy` times across takes that are each within the cap. The other counts written as a byte: steers are at most avatar.repeats (3, predict::recent). Orders are the unacknowledged ones, bounded only by what a player gives before the host confirms (see Harvest).
- `mise run check` passes (also run by the pre-commit hook). `mise run smoke` passes (render_gate_spectate included, under xvfb), as do `mise run net:hash` (1 thread and 4 agree, hash 0x7c60637af4c8a0b1), `mise run save:resume` (300 of 300 ticks match after resume at tick 2415) and `dp check` (ok).
- Merged as 6652e92 after an Opus review (one medium: under 4x MSAA every marker kept a graded 1-px ring), one fix round (b354381, coverage in the scene colour's alpha) and a verification with only lows left (a faint residual edge tint, at most a(1-a) graded). check, smoke, net:hash (1 and 4 threads agree) and save:resume (300 of 300) pass on the merged main. Marker looks are the owner's: drive-calls/2026-12-20m-art-markers.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: correctness, our design: a post-process grade applies to every pixel the G-buffer holds, so UI drawn in the world (markers) needs its own tag for the grade to skip; drawing it unlit and unfogged is not enough on its own. Under MSAA the tag must be a coverage that resolves linearly, not an id tested for equality: a float id averages at every edge (OpenGL's resolve, as specified)
- [x] backlog: owner's look — unlit flat markers have no facet shading, so plates side by side and telegraph bars of one colour merge into one patch close up (before the merge, the lit markers showed their edges)
- [x] backlog: owner's look — the merge's spears reach the height of the plates (2.4 m) and the telegraphs (2.3–3.2 m), so their shafts cut through them
- [x] backlog: after a take-over the avatar mark floats where the fallen avatar was, with no body under it (render_gate_take_over at 36 s; the same before the merge)
- [x] backlog: at join, the controls card covers the avatar mark, and in the close melee camera the mark is large and cut off at the top of the frame (both the same before the merge)
- [x] backlog: the command's order count goes out as a byte with no cap (core/net/uplink.pmr:99; client/command.pmr keeps every unacknowledged order). Over a long stall a player could give more than 255 orders and panic encode. Out of reach at human speed within net.json's 5 s silence, but nothing in the code bounds it
- [x] backlog: render_gate_spectate in `--shots` mode (offscreen, a shot every 2 s) ends with SoldierNotReleased(agent = 26), while its `--bench` run in smoke passes. The scripted give-up's check appears to depend on frame pace

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 shots of a coop battle, the melee, the look and the command runs: the merge's post grade washed the markers out (the guard's blue near the overcast sky's grey); markers now keep their content colour through it
- 2026-12-20 B-JUUCNX2F22CDBP53 checked against main: already bounded by 4a0dbca. The render gate on gpc21 holds (crush p50 1.43 ms, p99 2.87 ms). smoke, net:hash, save:resume and dp check pass
- 2026-12-20 review of 4148785: the part-id test missed every marker edge after the MSAA resolve; markers now carry a coverage the post pass mixes by. Smoke passes
- 2026-12-20 phase execute → finalize
