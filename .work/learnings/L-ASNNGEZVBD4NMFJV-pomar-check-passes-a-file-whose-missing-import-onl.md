---
date: 2026-12-31
read_if:
  - a build fails on a name that pomar check let through
  - you use another module in a file that has a test beside it
refs:
  - core/net/seating.pmr
---

# L-ASNNGEZVBD4NMFJV pomar check passes a file whose missing import only its test file has

## Observation
A file used a module it did not import. `pomar check` and the tests passed, since the test file beside it shares its module (L-T6MQ5ZY6TNJILLR3) and had the import. Only a build of the programs, which leaves tests out, named the fault.

## Why it matters
A green check says nothing of such a file: whoever tries a change with it alone hands on code that does not build.
