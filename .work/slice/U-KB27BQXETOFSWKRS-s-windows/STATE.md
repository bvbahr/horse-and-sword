---
phase: execute
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - The sim's state hash after N ticks on Windows matches Linux, as a one-off run recorded in Evidence; the runner's CPU differs from deb19's, so a mismatch may come from the compiler or the CPU
  - The client draws a frame on a hosted Windows CI runner, which has no GPU, through Mesa's software renderer (llvmpipe's opengl32.dll beside the client), and someone looks at it; rendering on real Windows drivers is out of scope
  - The checks run on a hosted CI runner (GitHub Actions), periodically and not on every merge, and can be run on demand on a real Windows machine of the owner's friend (D-SI2UIL3H3IARI4KM)
  - Any failure is attributed to the language, a library or our design
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-windows

## Purpose
Prove the same build runs on Windows, since pomar's Windows support is unproven in practice.

## Scope
In: Running the skeleton's successors (sim and client) on Windows.
Out: A Windows installer, packaging and macOS.

## Context & constraints
The Windows host is a hosted CI runner (D-SI2UIL3H3IARI4KM); the owner's headless Windows machine, without ssh yet, is a possible later host. The skeleton already builds for Windows in s-toolchain, so this slice's risk is runtime behaviour.

## Next
Finished pending integration: merge the branch (windows.yml steps, bench/sim-digests.json, .github/scripts/compare-sim-digests.ps1); the owner looks at the shots on a sheet; finalize promotes the Harvest items.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Linux digests recorded in bench/sim-digests.json (crush 1/10/100/600 ticks, bench 3600), identical at 1 and 4 threads on gpc21 (i7-11700KF) and deb19 (i5-7500, load 0.13): the CPU does not change them there. Windows run pending (windows.yml steps: digest compare, llvmpipe screenshots artifact).
- Run https://github.com/bvbahr/horse-and-sword/actions/runs/50513132520 (workflow_dispatch on this branch, windows-2025-vs2026 image, MSVC 14.52.37025 / VS 18, UCRT 10.0.26100, runner CPU AMD EPYC 9V45 96-Core, 4 threads): success on every step, whole job about 1 min.
- Sim criterion: all 10 digests match Linux's, crush at 1/10/100/600 ticks and bench at 3600, each at 1 and 4 threads (e.g. crush 600: 0xbc172a22a9f0be45, bench 3600: 0xe257a656a7e0fec6); Linux's were identical on gpc21 (i7-11700KF) and deb19 (i5-7500), so three CPUs and gcc vs MSVC agree. Release bench-battle built and ran all ten runs in 6.6 s.
- Client criterion: real render (content/render, render_bench) drew through Mesa 26.3.2 llvmpipe (LLVM 23.1.7) as GL 4.6 core, 960x540, 600 fixed steps in about 11 s debug (about 46 fps, not a measurement); shots 0 s, 4 s, 8 s uploaded as artifact windows-client-shots (366 KB), also in the run's artifacts. The lead looked at them: the 8 s shot shows both armies on the field, correct. The owner gets them on a dert sheet (their call on look).
- Build criterion: debug server 6.5 s and client 7.3 s (in parallel, cold cache) with MSVC; the existing 5-frame client and server steps pass. The workflow runs weekly (cron) and on workflow_dispatch only. Running on the owner's friend's machine is not exercised: bench-battle and client take the same flags, but the compare script is PowerShell for the hosted runner and needs no CI to run by hand (-Exe, -Recorded).
- Failure attribution: none occurred. The libm question is settled for these inputs only: glibc's and MSVC UCRT's sin, cos and atan2 gave bit-identical sim states at every checkpoint, which covers the scenarios' headings and the atan2 arguments the march phase met in 3600 ticks of two scenarios. It does not cover other inputs, other C library versions or CPU-dispatched code paths on other CPUs (both libraries pick FMA variants by CPU; this EPYC and the two Linux CPUs happen to agree); a content change or a new libm call can break it.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner names the Windows host (set in D-SI2UIL3H3IARI4KM)
- [ ] learning: correctness (our design): the sim calls libm's sin, cos and atan2 (core/battle/content.pmr, sim.pmr), so its digest across C runtimes (glibc, MSVC UCRT) depends on them, not on the CPU; the Windows run says whether that bites
- [ ] learning: correctness (our design; the library is neutral): the battle sim's digest equals across Linux gcc/glibc on two CPUs and Windows MSVC/UCRT on an EPYC at 1 and 4 threads for 5 checkpoints, although it calls libm sin/cos/atan2; the claim reaches only these inputs and C libraries, so keep sim-digests.json compared on the weekly run rather than trusting it
- [ ] learning: toolchain (language): pomar 0.1.2 builds the server, client and release sim bench on a hosted Windows runner with MSVC 14.52 (VS 18, windows-latest now windows-2025-vs2026) with no source change, 6.5 to 7.3 s cold in debug
- [ ] learning: FFI (library): pomar's SDL3 binding with SDL3 3.2.10 and Mesa 26.3.2's opengl32.dll beside the exe runs the real render, shaders and instancing included, as GL 4.6 core on llvmpipe on a GPU-less Windows runner; it proves it draws, not that a real Windows driver does
- [ ] learning: performance (library): llvmpipe on the 4-vCPU runner draws the 5,000-agent camera path at 960x540 in debug at about 46 fps; only a does-it-draw figure, and no sim timing was taken from the runner
- [ ] learning: friction (library): the runner image moved windows-latest to VS 18, and ilammy/msvc-dev-cmd still targets Node 20 (deprecation warning in the run); a pin bump of that action is due

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-windows → slice/s-windows (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 workflow steps added to windows.yml: digest compare, client screenshots, artifact upload
