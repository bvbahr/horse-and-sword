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
TODO
