---
date: 2026-12-19
read_if:
  - comparing builds or binaries; bisecting a crash that comes and goes between builds; reproducible builds
refs:
  - core/battle/trig.pmr
---

# L-FQY4VWQWDJLWS3EV pomar 0.1.2 builds are reproducible on this host, whatever the CPU count

## Observation
pomar 0.1.1 could emit different code from identical sources (upstream issue bbodi/pomarlang#4, still open, the maintainer says fixed in 0.1.2). On gpc21 with 0.1.2, three release builds of the client gave the same binary, as did builds pinned to 1 and 4 CPUs and with -j 2; the battle bench too. An explicit -j 1 gives a different binary, itself the same on every build, since it shards the C differently.

## Why it matters
A crash or a figure that changes between builds of the same commit is then ours to explain, not codegen's, and a build can be bisected. Language toolchain, fixed upstream. Builds across hosts with other C compilers are not covered; leave -j at its default so every host shards alike.
