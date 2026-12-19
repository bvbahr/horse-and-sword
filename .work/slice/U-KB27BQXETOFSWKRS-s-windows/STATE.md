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
Waiting for the lead to push the branch and run windows.yml on it; then read the digests and screenshots and record Evidence and learnings.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Linux digests recorded in bench/sim-digests.json (crush 1/10/100/600 ticks, bench 3600), identical at 1 and 4 threads on gpc21 (i7-11700KF) and deb19 (i5-7500, load 0.13): the CPU does not change them there. Windows run pending (windows.yml steps: digest compare, llvmpipe screenshots artifact).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner names the Windows host (set in D-SI2UIL3H3IARI4KM)
- [ ] learning: correctness (our design): the sim calls libm's sin, cos and atan2 (core/battle/content.pmr, sim.pmr), so its digest across C runtimes (glibc, MSVC UCRT) depends on them, not on the CPU; the Windows run says whether that bites

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-windows → slice/s-windows (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 workflow steps added to windows.yml: digest compare, client screenshots, artifact upload
