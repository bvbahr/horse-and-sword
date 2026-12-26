---
date: 2026-12-19
read_if:
  - you bump SDL3 or change the Linux packages or the Windows workflow
refs:
  - toolchain/sdl.sh
  - toolchain/apt-packages.txt
  - mise-tasks/check/static
---

# L-PYKJ4F7LKGPFOMAQ SDL3 is a system library pinned in two places that must agree

## Observation
Our design. SDL3 is not vendored: the Linux builds link Debian 13's package, and Windows and both zips take SDL's own release. A check compares the two pins, so a bump of one alone stops at the commit. What no check says: a bump has to wait for Debian to have the version, and pomar's binding was generated against 3.4.2 headers and still runs on 3.2.10. CI also needs the build folder set before mise reads its config, a pinned Python for reuse, and libmagic.

## Why it matters
Two versions would let the game behave one way where we try it and another where a friend plays it. Vendoring would end the two pins, if waiting for Debian ever costs something.
