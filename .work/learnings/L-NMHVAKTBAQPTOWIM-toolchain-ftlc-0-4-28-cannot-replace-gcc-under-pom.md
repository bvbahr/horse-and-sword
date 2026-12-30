---
date: 2026-12-28
read_if:
  - you consider another C compiler than clang or gcc for pomar's output
  - a program built with another C compiler panics at its first allocation
refs:
  - mise.toml
  - toolchain/apt-packages.txt
  - core/net/c/udp.c
---

# L-NMHVAKTBAQPTOWIM Toolchain: ftlc 0.4.28 cannot replace gcc under pomar; it refuses SDL3 and GL and silently skips calls pomar's runtime makes

## Observation
Toolchain. Tried on 2026-12-28 with pomar 0.1.3 as its CC. ftlc links no prebuilt library by design, so the client (SDL3, GL) cannot be built. The server and three benches built only with a patched pomar: ftlc type-checks across files at link, where pomar's struct tags differ from file to file, and it skips a call through a function pointer whose struct parameter has another tag, returning 0 with no message. pomar's runtime calls allocator handlers that way, so programs panicked at their first allocation. With both worked around, the net hash and two save/resume cases agreed with gcc's, and the crush's median tick was about 35% slower (5.3 against 3.9 ms at one thread on deb15). Tried again on 2026-12-30 with ftlc 0.5.5 and pomar 0.2.0: every one of these still holds, and the speed was not measured again. The details, a reproduction and a script that repeats the small cases are on the project's shelf, under ftlc-trial.

xc 1.1, tried the same day, fails otherwise: it reads C through clang, links SDL3 and gives gcc's hashes, but the crush's median tick is about 5 times gcc's (shelf, under xc-trial).

## Why it matters
Only gcc, and clang with the flags in toolchain/env.sh (L-444L2RPD7JH4X62J), are known to build the game right; clang is the default on Linux. pomar's C relies on calls the C standard leaves undefined and these two make, so a compiler that builds it without errors may still be wrong: run the net hash, save/resume and toolchain/compiler-test.sh before trusting one. ftlc also targets Haswell by default, whose FMA could part the sim hash; pin the baseline (L-WGJOKQOQQFJ2IAEV). Look again if ftlc links system libraries, or for the server alone once pomar's struct types match.
