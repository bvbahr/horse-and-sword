---
date: 2027-01-01
read_if:
  - you add a way to draw or wait that goes through the stage's loop
  - a build fails with "is expanded 8 times"
refs:
  - client/stage.pmr#show_with
  - client/field.pmr#End
---

# L-5HMYWF36VLHNLAU3 Pomar copies a function that takes a block to each place that calls it, and warns at the eighth copy of a large one

## Observation
The client has seven copies of the stage's loop, of some 1465 nodes each. One more call chain that hands it a block of its own, in a test fixture too, is the eighth, and `--deny-warnings` makes its warning fail the check.

## Why it matters
A new screen or wait goes through a call that is there already, such as the one that shows the empty field while something is waited for. The other way out is to take what does not call the block out of the loop.
