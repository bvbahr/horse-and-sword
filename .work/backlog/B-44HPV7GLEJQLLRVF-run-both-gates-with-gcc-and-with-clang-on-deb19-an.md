---
created: 2026-12-30
---

# B-44HPV7GLEJQLLRVF Run both gates with gcc and with clang on deb19 and rob1

## Why
clang became the default on figures from gpc21 and, for the tick, deb38. The gates' own machines have only run gcc's programs, so their next records mix a change of compiler with whatever else changed.

## Done-when
- the sim gate on deb19 and the frame gate on rob1 have run with both compilers on the same commit, with equal digests, and the records say which is which

## Notes
Neither machine needs clang, since the programs are built on gpc21. The tick's p99 flipped between two levels on gpc21 for both compilers, so it says nothing yet.
