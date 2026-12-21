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
- 2026-12-19 drive: M0 evaluation merged after review, fix round and verification (keep pomar); validating every learning before the owner's exit sheet, at the owner's ask
- 2026-12-19 drive: learnings validated (32 hold, 23 corrected) and the evaluation aligned; next the owner's M0 exit sheet
- 2026-12-20 drive: owner kept pomar (D-IOSZ6IHYW35NDQXJ); s-evaluation closed; M0 held on the owner declaring it done and choosing M1's aim
- 2026-12-20 drive: M0 closed on the owner's call; M1 aim chosen (first playable co-op battle), scope being drafted for approval; pomar issue #5 filed by the owner
- 2026-12-20 M1 opened (U-KS2HU2KWGHG3G3DG): directional melee, predict-rewind-both within 200 ms at p99, fixed formations per seat, LAN-only playtest; owner's answers on sheet 2026-12-20c
- 2026-12-20 drive: M1 opened (U-KS2HU2KWGHG3G3DG); slices 1-3 started (group A)
- 2026-12-20 drive: M1 slice 2 (s-headless-host) merged and closed: one host tick in core/net/room.pmr, a headless server
- 2026-12-20 drive: M1 slice 0 (s-check-hygiene) started in slice 2's slot (support, cap 1)
- 2026-12-20 drive: merged the owner's net-session-backlog (session layer accepted, split over M1 slices 5, 7, 8) and udp-hardening (closed, 4 backlog items); s-check-hygiene merged and closed (M1 slice 0)
- 2026-12-20 drive: M1 slice 1 (melee probe) merged, held on the owner's budget sheet 2026-12-20e; slice 3 (avatar control) merged and closed; slice 6 (own troops) started beside slice 5
- 2026-12-20 drive: M1 slice 5 (s-join) merged and closed: join by address, lasting player keys, content digest; 6 backlog items for slices 7-10
- 2026-12-20 drive: owner answered the melee budget sheet (2026-12-20e); D-FGZVB444O5T66XOK and M1 criterion 3 amended; s-melee-probe and t-still-corpses closed; started M1 slice 4 (s-melee-in-client) and support task t-quick-fuzz (pre-commit flake)
- 2026-12-20 drive: t-quick-fuzz merged and closed (host fuzz 6.0 s to 0.13 s on a tiny battle); started t-audit-fixes from the owner's audit answers
- 2026-12-20 drive: t-audit-fixes merged and closed: ~20 decision records corrected, 3 cornerstones' text, crush render bench the only gate of the two paths, 3 backlog items
- 2026-12-20 drive: M1 slice 6 (s-own-troops) merged and closed after one fix round (client crash on off-field marches, order a frame late); started slice 7 (s-ai-side)
- 2026-12-20 drive: M1 slice 7 (s-ai-side) merged and closed after one fix round (a player back from silence could not order); slice 4 merges next at handshake VERSION 4
- 2026-12-20 drive: M1 slice 4 (s-melee-in-client) merged and closed after one fix round, handshake VERSION 4; the melee feel sheet goes to the owner; slice 8 (battle save) is next
- 2026-12-20 drive: M1 slices 8 (s-battle-save) and 9 (s-m1-gates) started; the melee feel sheet is with the owner
- 2026-12-20 drive: M1 slice 8 (s-battle-save) merged and closed after a fix round (save lost on a signal, absent seats frozen, resume untested) and a CI fix (smoke needed host-only waitfor); slice 9 is in its fix round
- 2026-12-20 drive: M1 slice 9 (s-m1-gates) merged and closed: gates hold back to back, 0 late ticks with 8 playing clients; found and fixed a far-block bug that starved multi-player clients; the gate's definition on a clocking-down host is with the owner (B-K3CCTGBU6B5WV3FL); slice 10 (the owner's LAN playtest) remains
- 2026-12-20 drive: M1 step 10 (s-playtest) started: a playtest kit (LAN host/join tasks, on-screen controls, a deb19+gpc21 rehearsal) so the owner's session goes to play; support slot: t-net-header-and-host-tick (one header size, one host tick for server and bench); gate-clock sheet handed to the owner
- 2026-12-20 drive: t-net-header-and-host-tick merged and closed (support for M1's playtest): one header owner with a layout test; server and bench share the host tick, fights sent before snapshots; deb19 host cost +2.5 % p50 from the bench now building fights
- 2026-12-20 drive: M1 step 10's kit merged (run:host/run:join, the host prints the join line, the controls card from the bindings; rehearsed deb19 host + gpc21 client to a result, 0 late ticks); s-playtest now awaits the owner's LAN session
- 2026-12-20 drive: the owner's LAN playtest (deb19 host, turd1 and gpc21) and both feel sheets applied; M1 step 10 advances through t-avatar-mark (look criterion); the rest is backlog for M2, on the after-M1 sheet being reviewed
- 2026-12-20 drive: s-free-look merged (M2 step 2); gated on the owner's feel call
- 2026-12-20 drive: s-spectate (M2 step 2b) merged with its give-back check; s-free-look and s-spectate gated on the owner's sheet drive-calls/2026-12-20k-spectate
- 2026-12-20 task/art-style-sketches (U-XQVNQ6E2ZMCRBYGI) delivered and closed on branch art-style-sketches: locked gritty_lowfi art direction (D-ZH3RZGOSY5JDPI3L) and weather-gated fog/puddles (D-V7NZ7OSX5GAO4YUZ), harvested GPU budgets & GLSL learnings (L-2ZNWEEULIXXER4L7, L-65HNXYHG5XWE4SGE), and recorded future polish/integration backlog (B-Y5GV7JXAMGNA3L54).
- 2026-12-20 task/face-variety (U-HMSZFNMGHOPEZWRK) delivered and closed on branch face-variety: extended face atlas to 70/256 tiles (18 unchanged warriors + 52 female, gentle male/bard, youth, elder, noble, and clergy tiles) with face_groups, HairWrap (including tonsure and bald), Surface.Hair, SplitMix64 seed mixing (dropped B-26H5EQYEHPIMCVJP), 12 folk/headwear/elder/noble/clergy bodies, and mixed civilian pools; recorded structural decision D-IXFIP24SC26DOKP5 and deferred >256 atlas backlog B-WRUSU676HYHLY2ON.
- 2026-12-20 drive: M1 closed on the owner's word (avatar mark); the owner merged the art (PR #2) meanwhile, so M2 step 1 is checked against main next
- 2026-12-20 drive: free look closed; started s-art-merge (M2 step 1, checks the owner's art merge), t-fall-prompt (step 2b, the owner found no free-camera choice) and t-gate-paced (the owner's governor answer)
- 2026-12-20 drive: paced gate and art check closed (M2 step 1 done); fall prompt merged and on the owner's sheet; started s-banners-avatars (step 3) and s-blow-poses (step 4); markers' look asked on drive-calls/2026-12-20m-art-markers
- 2026-12-20 drive: merged s-blow-poses (M2 step 4), held on the owner's poses sheet; closed t-fall-prompt and started t-free-camera-first (F4 toggles) from the owner's answers; s-banners-avatars in its fix round; backlogged banners with effects (B-BSRBWJG3QEZKZD6I)
- 2026-12-20 drive: merged s-banners-avatars (046432d, M2 step 3 looks) and held it on the owner's banners sheet; t-free-camera-first in review
- 2026-12-20 drive: merged t-free-camera-first with the owner's wording and F3 point key (s-spectate, M2), closed it; s-spectate held on the owner's feel call
- 2026-12-20 drive: applied the owner's banners and blow-poses calls (M2), closed s-banners-avatars and s-blow-poses; their follow-ups are backlog, s-chop-thrust's item carries the guard and spear answers
- 2026-12-20 drive: started s-chop-thrust (M2 step 5) at the owner's word, split into t-chop-thrust-rules (started) and t-chop-thrust-bodies (after it)
- 2026-12-20 task/horse-variety (U-VX4TMH24Y3XF4SRK) delivered and closed: content-driven equine coats and coat_groups (warhorse vs common/light), procedural Surface.Horse eyes/muzzles/blazes/local-leg socks/hooves, chunky-under-jaw neck clearance, prominent full-withers heraldic warhorse barding, and procedural scale/lamellar shaders (D-72I46HZRUHYPB4CC, L-3EJBHSALGVKW4UMB); held extra mount-tier and Cataphract/Sarmatian bodies on shelf + backlog (B-RM66XOYVQ7U7MLVH).
- 2026-12-20 drive: merged and closed t-chop-thrust-rules (s-chop-thrust, M2 step 5) after review, one fix round, verification and a lead fix; started t-chop-thrust-bodies
- 2026-12-20 task/ui-layout-spike (U-XX2Z5QCBDMHDNNT3) delivered and closed: Pomar-native Clay-inspired 2-pass layout engine (`client/ui/layout.pmr`), batched GL3 SDF/glyph renderer (`client/ui/draw.pmr`) with explicit GL pass-boundary state contract and Play-mode mouse isolation, 19 UI test suites (77 tests total), and isolated `--ui-fixture` visual harness (`client/ui/demo.pmr`); recorded D-FSLXGLJL6DSV2CRN, L-EXCZ35LZGPDHLYZV, and follow-up backlog B-JCH5T5E7JDEH53UN, B-CE4EMWHQVIJZWTNL, B-UXGKQZQJBMIIQEPV.
- 2026-12-20 task/idle-motion (U-J3RZPXZU2H7HKHGB) delivered and closed: content-driven Hybrid Sparse + Simplex soldier and formation idle motion (`content/render/idle.json`, `client/idle.pmr`, `client/pose.pmr`), grounded ankle-pivoted weight shifts, earlier/softer post-halt settle, Regulars/Levies profiles and study kinds, Tier-1 LOD reach (`<= 200 m`, 318 fps p99 on 5,000-agent `render_bench`), and four locked-camera study scenarios; recorded D-FWWZRFA3A4RE5KW7, L-L2VHVQYJHXXB5LYR, and follow-up backlog B-LHNBDRHDDZGRAXUA, B-47TAIWD4MBYPQKVL.
- 2026-12-21 drive: merged t-chop-thrust-bodies (7e0346a, M2 step 5), gated on the owner's look sheet 2026-12-21a; started t-strafe-stance (D-2TVDGNTQUKDEOZSP)
- 2026-12-21 drive: owner's chop-thrust look sheet applied; t-chop-thrust-bodies closed (D-LNZ4VMVM7D3GNOV5 supersedes D-7CAS6HOYCL2TESCZ); t-blade-edge started; t-strafe-stance in fix work as t-strafe-rider-judge (M2 step s-chop-thrust)
- 2026-12-21 drive: t-strafe-stance merged (633d676) with t-strafe-rider-judge; both closed; protocol and save 9, net:hash 0x9cb2276918320d0c (M2 step s-chop-thrust)
- 2026-12-21 task/idle-motion-r2 (U-XJH3WKHB5TKANVJD) delivered and closed: content-driven warhorse and saddle-coupled seated-rider idle motion (`content/render/idle.json`, `client/idle.pmr`, `client/pose.pmr`), passive standing rearing disabled (`rear_prob = 0.0`) with kinematics kept for event triggers, dedicated earlier/softer horse post-halt settle (`step_track_horse`, ~150 ms earlier, -15% amplitude), shared 2D+t travelling wind rustling across GPU foliage/banners/standards (`client/shaders.pmr`, `client/render.pmr`, ~0.00 ms GPU delta) and CPU camp cloth drapes, Tier-1 LOD reach (`<= 200 m`, 394 / 216 fps p50/p99 on 5,000-agent `gfx_bench_5k`), and four locked-camera study scenarios; recorded D-ORGCN2ZFPWKCNTHR, L-Q6YLI5KWYQJF77DR, and follow-up backlog B-G77JELBPD5FO6JU7.
- 2026-12-21 task/ui-font-ab (U-2F4IOLUIUV7B5M77) delivered and closed: five-way UI typography A/B study on dert (`ui-font-ab.ask.json`) locked PT Sans Regular/Bold (SIL OFL-1.1) as default UI font via pure-CPU `vendor/stb/truetype` 2x1 oversampled `GL_R8` atlas (`client/ui/font.pmr`), kept `5x8` (`content/render/font.json`, `client/card.pmr`) untouched for debug/controls, dropped unchosen study fonts, and recorded D-QF5KGG7CD4KFXE6X and L-HKBIA6FK5DKUO7ZJ.
