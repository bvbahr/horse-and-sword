---
date: 2026-12-19
read_if:
  - you add a libm call (sin, cos, atan2, pow, exp, log) to anything the sim digests
  - you rely on the sim being bit-identical across machines, for lockstep or replays
refs:
  - core/battle/trig.pmr
  - .github/workflows/windows.yml
---

# L-MGV5NNWPDZRJRH4D Correctness (library): glibc and the Windows runtime differ in sin, so a sim calling the C library's trig parts across platforms once orders turn formations

## Observation
The library's sin differed by one ulp between glibc and the Windows runtime at an argument only orders produce (a formation turned to a new heading), and the net battle's hash parted from Linux's at tick 150. The plain sim matched at all 15 checkpoints and gave no hint, because it never makes such angles. The sim now uses its own sine, cosine and arctangent from f64 sums and floor, rounded to f32, in core/battle/trig.pmr, and the hashes then matched on both platforms. Two Linux CPUs of different generations had already agreed bit for bit, so the CPU was never the risk; the C library was. pomar's std/math has no transcendentals of its own.

## Why it matters
Lockstep, replays and any cross-platform digest need what decides the state to be exact under IEEE: + - * / sqrt and floor, no C library transcendentals, no flags that fuse or reorder floats. Checking against the plain bench is not enough; check with the inputs that change angles.
