---
created: 2026-12-19
---

# B-TJ72U3ET2U6JFYFC Pin float contraction off before any arm64 build

## Why
pomar compiles the program's C in GCC's default GNU mode, which fuses multiply-adds where FMA exists, so an arm64 build (Apple Silicon included) would differ from x86-64 in the sim's trig and the campaign's distances, and the cross-host hash would fail (L-WGJOKQOQQFJ2IAEV).

## Done-when
- release builds pass -ffp-contract=off or its equivalent, through pomar or upstream
- an arm64 build's sim hash matches x86-64

## Notes
- 2026-12-30: toolchain/env.sh now names the C compiler with its flags for Linux and macOS, so -ffp-contract=off can go there without pomar. On x86-64 it would change nothing, as pomar asks for no FMA.
- 2026-12-30: core/battle/ballistics.pmr depends on this too. A client flies a missile along the host's path from its launch alone, so a build that fuses would show arrows on another path.
