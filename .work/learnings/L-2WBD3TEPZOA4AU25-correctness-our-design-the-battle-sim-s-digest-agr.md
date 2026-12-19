---
date: 2026-12-19
read_if:
  - you rely on the sim being bit-identical across hosts or C libraries
  - you add libm calls or change scenario content the sim digests cover
refs:
  - bench/sim-checkpoints.json
  - .github/workflows/windows.yml
---

# L-2WBD3TEPZOA4AU25 Correctness (our design): the battle sim's digest agrees across Linux gcc/glibc and Windows MSVC/UCRT despite libm

## Observation
Our design, the library is neutral. End-of-run digests at 15 checkpoints (two scenarios, 1/3/4 threads) were identical on Linux gcc/glibc (gpc21, deb19) and on Windows MSVC/UCRT on two EPYC models (9V45, 9V74), although the sim calls libm sin, cos and atan2. The claim reaches only these inputs, these C library versions and these CPUs: both libraries choose FMA variants by CPU, and the four CPUs happen to agree.

## Why it matters
A content change or a new libm call can break the agreement silently. The weekly run compares against a Linux run of the same commit instead of a stored copy, so it keeps catching that; do not replace it with trust in this result.
