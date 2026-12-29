---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-29
success_criteria:
  - The game builds and mise run check passes on pomar 0.2.0, and the pin and its digests name it
  - Each result the new rule found dropped is either used or dropped on purpose, and one that hid a fault is fixed
  - 'The battle plays the same: net:hash prints main''s hashes, and save:resume and smoke pass'
  - The optimised client and server hold the same code as with 0.1.3, or the frame and sim gates are run again and hold
  - GitHub's Linux and Windows runs pass on it
---

# task/pomar-0-2-0

## Purpose
Move the game to pomar 0.2.0, which refuses a call whose result is dropped without saying so. The owner pointed at the release on 2026-12-29.

## Scope
In: the pin and its digests, what the release's breaking changes ask of our code, the records and comments that name what 0.1.3 did, and whether our own split-line check is still needed.
Out: taking up what the release adds (unchecked slices, new maps, `pomar test --failed`), which is judged in the backlog, and filing reports upstream, which is the owner's (B-SW7ZGT6S6AWHW3MX).

## Context & constraints
- 0.2.0 refuses 61 lines of main at d6ec337b at first check, all results dropped without saying so; errors stop the later checks, so more may follow.
- Open branches get the new pin when main is brought into them, and with it the same errors in the code they add.
- `slice/s-fast-commits` changes the check tasks at the same time, so this task leaves them alone.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
A worker moves the code and compares the battle's hashes and the optimised programs; then review, and the gates if the programs differ.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
