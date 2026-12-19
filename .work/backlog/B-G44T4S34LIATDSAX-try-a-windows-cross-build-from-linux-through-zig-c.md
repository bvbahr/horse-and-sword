---
created: 2026-12-19
---

# B-G44T4S34LIATDSAX Try a Windows cross-build from Linux through zig cc

## Why
Windows builds today only on a hosted Windows runner; a cross-build from Linux would let a developer make a Windows binary without one.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From s-toolchain (U-OTD7JLYGERDBCK67): pomar emits C, so zig cc targeting x86_64-windows could build it, but the SDL3 and GL import libraries and the MSVC runtime are the open questions.
