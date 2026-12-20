---
date: 2026-12-19
read_if:
  - you add a transcendental to anything the sim or campaign digests
  - you weigh a language on cross-platform determinism
refs:
  - core/battle/trig.pmr
---

# L-IZZOOWSF6KHSDAI6 Correctness (library): pomar's sin, cos and atan2 are builtins over the C library, as Rust's are, so the cross-platform trig divergence was the C runtime's, not the language's

## Observation
Library. pomar 0.1.2 declares sin, cos, atan2, exp and pow as builtins in std/core.pmr that compile to the C library's functions, so the build's C runtime decides their last bit; glibc and the Windows runtime differed by one ulp (L-MGV5NNWPDZRJRH4D). Rust's float methods also call the platform's math library, so a Rust sim would have parted the same way, and the cure there is a pure-Rust libm crate where ours is core/battle/trig.pmr.

## Why it matters
The divergence cost two Windows CI rounds and a small trig file, and it does not count against pomar in the language gate. Portable transcendentals in std would let every pomar program skip that file, so they are a fair upstream request, not a reason to switch.
