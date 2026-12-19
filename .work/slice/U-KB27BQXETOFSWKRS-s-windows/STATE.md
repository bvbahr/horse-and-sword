---
phase: finalize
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
Evidence recorded for the current workflow; merge (windows.yml jobs, bench/sim-checkpoints.json, .github/scripts), the owner looks at the shots on a sheet, then finalize promotes the Harvest items.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The digests were identical at 1 and 4 threads on gpc21 (i7-11700KF) and deb19 (i5-7500, load 0.13). The workflow now records them in a Linux job of the same commit (artifact linux-sim-digests) instead of a copy in the repo.
- Run https://github.com/bvbahr/horse-and-sword/actions/runs/50513750913 (workflow_dispatch on a0631bb, the current workflow; success, both jobs). Linux job about 47 s; Windows job about 74 s (windows-2025-vs2026, MSVC 14.52, runner CPU AMD EPYC 9V74 80-Core, 4 threads). An earlier run of the first version of the workflow (50513132520, Linux digests recorded in the repo, EPYC 9V45) also matched everywhere.
- Sim criterion: all 15 comparisons match, crush at 1/10/100/600 ticks and bench at 3600, each at 1, 3 and 4 threads, against digests a Linux job recorded from the same commit (a0631bb, both sides printed; artifact linux-sim-digests, 349 bytes), e.g. crush 600: 0xbc172a22a9f0be45, bench 3600: 0xe257a656a7e0fec6. The two runs landed on different EPYC models and matched alike, and the digests equal those recorded earlier on gpc21 and deb19, so gcc/glibc and MSVC/UCRT agree on four CPUs. Build of the debug server 6.3 s and client 7.1 s in parallel; release bench build plus the 15 runs about 14 s.
- Client criterion: real render (content/render, render_bench) drew through Mesa 26.3.2 llvmpipe (LLVM 23.1.7) as GL 4.6 core, 960x540, 600 fixed steps; shots at 0 s, 4 s and 8 s were saved 14.3 s after the first (about 34 fps in debug, not a measurement) and uploaded as windows-client-shots (366 KB). The lead looked at the shots of both runs: the 8 s shot shows both armies on the field, correct. The owner gets them on a dert sheet (their call on look).
- Build criterion: the existing server and 5-frame client steps pass. The workflow runs weekly (cron) and on workflow_dispatch only. The owner's friend's machine is not exercised: compare-sim-digests.ps1 runs by hand (usage in its header) against the digests file of a Linux run of the same commit; not tried there.
- Failure attribution: none occurred. The libm question is settled for these inputs only: glibc's and MSVC UCRT's sin, cos and atan2 gave bit-identical sim states at every checkpoint, which covers the scenarios' headings and the atan2 arguments the march phase met in 3600 ticks of two scenarios. It does not cover other inputs, other C library versions or CPU-dispatched code paths on other CPUs (both libraries pick FMA variants by CPU; this EPYC and the two Linux CPUs happen to agree); a content change or a new libm call can break it.
- The lead looked at the shots of run 50513132520: the 8 s shot shows both armies drawn on the field, correct.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner names the Windows host (set in D-SI2UIL3H3IARI4KM)
- [x] learning: correctness (our design; the library is neutral): the battle sim's digest equals across Linux gcc/glibc on two CPUs and Windows MSVC/UCRT on an EPYC at 1 and 4 threads for 5 checkpoints, although it calls libm sin/cos/atan2; the claim reaches only these inputs and C libraries, so keep the weekly comparison with a same-commit Linux run rather than trusting it
- [x] learning: toolchain (language): pomar 0.1.2 builds the server, client and release sim bench on a hosted Windows runner with MSVC 14.52 (VS 18, windows-latest now windows-2025-vs2026) with no source change, 6.5 to 7.3 s cold in debug
- [x] learning: FFI (library): pomar's SDL3 binding with SDL3 3.2.10 and Mesa 26.3.2's opengl32.dll beside the exe runs the real render, shaders and instancing included, as GL 4.6 core on llvmpipe on a GPU-less Windows runner; it proves it draws, not that a real Windows driver does
- [x] learning: performance (library): llvmpipe on the 4-vCPU runner draws the 5,000-agent camera path at 960x540 in debug at about 46 fps; only a does-it-draw figure, and no sim timing was taken from the runner
- [x] learning: friction (library): the runner image moved windows-latest to VS 18, and ilammy/msvc-dev-cmd still targets Node 20 (deprecation warning in the run); a pin bump of that action is due

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-windows → slice/s-windows (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 workflow steps added to windows.yml: digest compare, client screenshots, artifact upload
- 2026-12-19 review fixes: digests from a same-commit Linux job, 1/3/N threads, skip-on-failed-build steps, usage note
- 2026-12-19 phase execute → finalize
