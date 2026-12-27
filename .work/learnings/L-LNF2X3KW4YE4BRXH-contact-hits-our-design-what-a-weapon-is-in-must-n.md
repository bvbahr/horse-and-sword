---
date: 2026-12-27
read_if:
  - you design or port how a weapon leaves or enters a solid
refs:
  - .work/decisions/D-ENMXGY6ZVKDLQPSP-blows-hit-what-the-drawn-weapon-touches-under-phys.md
---

# L-LNF2X3KW4YE4BRXH Contact hits (our design): what a weapon is in must not hang on a prefilter

## Observation
In the contact-hits trial, which solid a weapon is "in" comes from a ball test run before the exact test, and that ball test is not conservative: widening it by 1 mm changes the crush's digest. The geometry alone does not decide what a weapon has left.

## Why it matters
A rule whose outcome hangs on a prefilter cannot be made cheaper or more exact without changing results. The design must define being in a solid by the exact test alone, so its prefilters are free to change.
