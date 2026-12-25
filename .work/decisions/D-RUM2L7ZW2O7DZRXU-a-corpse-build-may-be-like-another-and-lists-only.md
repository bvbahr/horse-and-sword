---
status: accepted
date: 2026-12-24
read_if:
  - you add a troop's corpse build or change how men fall, lie or are cut
refs:
  - client/corpses.pmr#Build.base
  - content/render/corpses.json
---

# D-RUM2L7ZW2O7DZRXU A corpse build may be like another and lists only what differs

## Context
The household guard falls, lies and is cut as the retainer does, in a longer coat. His corpse build was a copy of the retainer's with 22 numbers changed, and every further tier would have brought another copy.

## Decision
A corpse build may name one listed before it that it is like, and then lists only the parts, cuts and turns that differ, each entry whole.

## Why
A copy hides what differs, and a fault mended in one stays in the others. Whole entries rather than single numbers keep a build readable by itself: whoever reads a part sees all of it.

## Consequences
A change to a build reaches every build like it, so the test that holds a lying head low and a stump in sight runs over every build of men, not over one.
