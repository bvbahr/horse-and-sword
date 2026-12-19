---
date: 2026-12-19
read_if:
  - you consider code hot reload by dlopen
  - you judge pomar's build speed or the dev loop's one-second bar
refs:
  - dev/loop.sh
  - dev/battle/main.pmr#main
---

# L-TWUAJJ2YKNTXSYSC Performance (language): a debug build is 40 to 70 ms, so a state-preserving restart is 0.14 s and dlopen code reload has little left to buy

## Observation
Language/toolchain: pomar's default debug build of the 9,700 line, 35 module program takes 40 to 70 ms (the compiler's own object, no C compiler), and a release build 1.24 s. A whole restart of the 5,000-agent battle (save, build, start, restore) is about 0.14 s on gpc21, with the build under half of it.

## Why it matters
The one-second bar for the dev loop holds with room, so code hot reload by dlopen would buy little and cost a second mechanism; revisit only if builds grow by an order of magnitude.
