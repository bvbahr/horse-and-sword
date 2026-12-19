---
date: 2026-12-19
read_if:
  - you rely on cross-platform determinism of campaign or rule results
refs:
  - core/campaign/motion.pmr
---

# L-WGJOKQOQQFJ2IAEV Correctness (our design): campaign floats are not bit-identical across platforms unless the build says so

## Observation
`pomar build --release` compiles the C with -O2 and no -ffp-contract flag, so a target with fused multiply-add (arm64) may differ from x86-64 in float results that decide a route or a rule. U-YXL6UXBTDOJOZX52 replaced libm's hypot with an own sqrt, which IEEE pins.

## Why it matters
Host and clients that must agree on campaign state can drift on such targets; see L-EOXN2QQK25MEQHQW for the identical-C finding.
