---
date: 2026-12-19
read_if:
  - you rely on the sim being bit-identical across hosts or C libraries
  - you add libm calls or change scenario content the sim digests cover
refs:
  - bench/sim-checkpoints.json
  - .github/workflows/windows.yml
  - core/battle/trig.pmr
---

# L-2WBD3TEPZOA4AU25 Correctness (our design): the battle sim's digest agreed across Linux gcc/glibc and Windows MSVC/UCRT only until orders turned formations, and now the sim uses its own trig

## Observation
Our design in how the digest was trusted; the divergence itself is the C runtime's (L-MGV5NNWPDZRJRH4D). End-of-run digests at 15 checkpoints (two scenarios, 1/3/4 threads) were identical on Linux gcc/glibc (gpc21, deb19) and on Windows MSVC/UCRT on two EPYC models (9V45, 9V74), although the sim then called libm sin, cos and atan2. That held only for inputs that never turn a formation to a new heading: with orders on, glibc's sin was one ulp off the Windows runtime's at one such argument and the net battle's hash parted (L-MGV5NNWPDZRJRH4D). The sim now uses its own trig in core/battle/trig.pmr, bit-identical on both platforms, and its digests did not change.

## Why it matters
The agreement of the plain bench was no evidence for the sim with orders. A new libm call, or content that makes the sim reach new arguments, can break it silently. The weekly run compares against a Linux run of the same commit instead of a stored copy, and the net hash is compared the same way; do not replace either with trust in this result.
