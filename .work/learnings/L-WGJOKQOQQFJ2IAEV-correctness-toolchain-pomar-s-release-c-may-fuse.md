---
date: 2026-12-19
read_if:
  - you rely on cross-platform determinism of campaign or rule results
  - you build for arm64 or change the compiler flags of a release build
refs:
  - core/campaign/motion.pmr#nearest_player_squared
  - core/battle/trig.pmr#sin_small
---

# L-WGJOKQOQQFJ2IAEV Correctness (toolchain): pomar's release C may fuse multiply-adds, so floats are not bit-identical across platforms unless the build says so

## Observation
Toolchain. `pomar build --release` compiles the generated C with `-O2 -flto` and no `-std` or `-ffp-contract` flag (seen in the compiler's command lines with 0.1.2, and pomarlang src/main.c#compile_and_link). `-std=c99` applies only to the library, cross-target and prebuilt debug runtimes; a release build compiles rt/rt.c in the link step with `-O2 -flto=auto -w -DPMR_RELEASE` and no `-std`. GCC's default mode is GNU C, where it fuses `a * b + c` into one fused multiply-add wherever the target has one: arm64 always, x86-64 only with a `-march` that has FMA, which pomar does not pass. darg-pomar L-3N4AVYYDKHPOP5PS's "pomar's C build uses ISO mode" is false for the program and, in a release build, for the runtime too. U-YXL6UXBTDOJOZX52 replaced libm's hypot with sqrt, which IEEE pins, but the sum of squares under it is itself such a multiply-add, and so are the battle sim's own trig polynomials.

## Why it matters
Host-authoritative snapshots (D-HIF5COZLUTITDA4D) need no bit-identical floats, so drift between an x86-64 and an arm64 machine matters only for the cross-host hash check (`net:hash`) and any future lockstep or replay. macOS on Apple Silicon is arm64. Rust never contracts floats unless asked, so this counts against pomar's toolchain; it costs nothing until an arm64 build exists, and `-ffp-contract=off` in pomar's release build would close it (GCC ignores the C pragma that asks for it). See L-EOXN2QQK25MEQHQW for the identical-C finding.
