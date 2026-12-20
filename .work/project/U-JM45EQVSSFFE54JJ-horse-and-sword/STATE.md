---
phase: execute
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - A co-op campaign with battles is playable by 2-8 players over a network on the reference machine within its performance budget
  - The base game ships as mod packs, and a third-party mod can change it without engine edits
  - A single-player session runs the same host-authoritative server over loopback, with save and resume
---

# project/horse-and-sword

## Purpose
A co-op campaign-map and real-time-battle game in our own world, whose depth comes from content and mods, with battles of thousands of soldiers.

## Scope
In: a co-op campaign with real-time battles, the base game as mod packs, and the technology to carry them.
Out: competitive or community-scale multiplayer.
Plan: milestone M0 (tech spikes) comes first; the bench hosts are settled (D-KPT4F4OSPTZG3BFM).

## Context & constraints
The owner's kickoff answers are recorded as decisions (`dp find`). The code and content licences are settled, as is the art direction. UI scripting comes after M0. The language is provisional, so the first milestone is a time-boxed set of spikes to find the biggest risks before design builds on them.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-19 initialized
- 2026-12-19 phase initialize → execute
- 2026-12-19 Recorded the owner's kickoff answers as decisions.
- 2026-12-19 drive: started M0 (milestone and s-toolchain to execute)
- 2026-12-19 drive: delivered s-toolchain (both CI platforms green); core-spikes next
- 2026-12-19 drive: started wave/core-spikes with s-battle-sim, s-battle-render, s-campaign-tick (parallel 3)
- 2026-12-19 drive: delivered s-battle-sim (crush p99 3.8 ms at 1 thread, 1.5 ms at 4, on deb19)
- 2026-12-19 drive: merged s-campaign-tick (closed) and s-battle-render (held on the owner's body-plan and look calls); started wave/integration with s-net and s-loop
- 2026-12-19 drive: s-windows merged, harvested and closed (15 same-commit digests match on Windows at 1/3/4 threads); s-net reported, rebasing onto the new workflow
- 2026-12-19 drive: owner chose snapshots at 20 Hz / 66 ms and passed the Windows client; s-net finalize started, s-render-gate released to start after the six-block gate run
- 2026-12-19 drive: s-net closed with D-HIF5COZLUTITDA4D (snapshots 20 Hz / 66 ms) and ten learnings; s-evaluation waits for the two render slices
- 2026-12-19 drive: six-block render gate within (p99 0.98 ms); s-battle-render and wave/core-spikes closed; s-render-gate started (Opus coder), the last gate before s-evaluation
- 2026-12-19 drive: s-render-gate merged (gate within on both camera paths, Windows green after the review's fix round); a 1,000-agent crush for the owner's laptop check found unbounded bench samples, fix in progress before the owner's sheet
- 2026-12-19 drive: bounded frame-time histograms merged into s-render-gate; owner sheet out for the turd1 hand check and the gate's camera path
- 2026-12-19 drive: s-render-gate and wave/integration closed on the owner's answers (laptop holds at 1.09 / 1.58 ms; gate on the crush path); s-evaluation started, the last step before the M0 exit call
- 2026-12-20 task/art-style-sketches (U-XQVNQ6E2ZMCRBYGI) delivered and closed on branch art-style-sketches: locked gritty_lowfi art direction (D-ZH3RZGOSY5JDPI3L) and weather-gated fog/puddles (D-V7NZ7OSX5GAO4YUZ), harvested GPU budgets & GLSL learnings (L-2ZNWEEULIXXER4L7, L-65HNXYHG5XWE4SGE), and recorded future polish/integration backlog (B-Y5GV7JXAMGNA3L54).
- 2026-12-20 task/face-variety (U-HMSZFNMGHOPEZWRK) delivered and closed on branch face-variety: extended face atlas to 70/256 tiles (18 unchanged warriors + 52 female, gentle male/bard, youth, elder, noble, and clergy tiles) with face_groups, HairWrap (including tonsure and bald), Surface.Hair, SplitMix64 seed mixing (dropped B-26H5EQYEHPIMCVJP), 12 folk/headwear/elder/noble/clergy bodies, and mixed civilian pools; recorded structural decision D-IXFIP24SC26DOKP5 and deferred >256 atlas backlog B-WRUSU676HYHLY2ON.
