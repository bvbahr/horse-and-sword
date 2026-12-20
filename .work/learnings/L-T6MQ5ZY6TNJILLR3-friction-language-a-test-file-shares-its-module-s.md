---
date: 2026-12-20
read_if:
  - a pomar test gets an import cycle
  - a method on a type is refused
refs:
  - core/net/seating_test.pmr
---

# L-T6MQ5ZY6TNJILLR3 Friction (language): a _test file shares its module's import graph, and methods on a module's own type are declared fn Type.name

## Observation
In pomar 0.1.2 a `_test` file is part of its module's import graph, so a test that imports a module which imports the tested one makes an import cycle; such a test goes in a file of its own (core/net/room_test.pmr and seating_test.pmr). A method on a module's own type must be declared `fn Type.name`.

## Why it matters
Both decide where tests and methods can live, and the cycle's message does not point at the test file as the cause.
