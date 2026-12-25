---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - The game builds and mise run check passes on pomar 0.1.3, and the pin and its digests name it
  - 'The battle plays the same: net:hash prints main''s hashes, and save:resume and smoke pass'
  - The optimised client and server are the same programs as with 0.1.2, or the frame gate is run again
  - GitHub's Windows run passes on it
---

# task/pomar-0-1-3

## Purpose
Move the game to pomar 0.1.3, which refuses the split statements the owner reported upstream (2026-12-25, the owner pointed at the release).

## Scope
In: the pin and its digests, our own check for split lines, the records that name what 0.1.2 did.
Out: filing reports upstream, which is the owner's (B-SW7ZGT6S6AWHW3MX).

## Context & constraints
Open branches get the new pin when main is brought into them.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- mise run check passes on 0.1.3 (check.log, exit 0, 2026-12-25); the lock's five digests are those the release publishes. The optimised server is byte for byte the one 0.1.2 builds from the same folder; the client differs in 23 bytes, its build id and the 3 in three embedded paths, so its code and the frame times stand. The issue's example and seven variants are refused; a call over a split line at the end of a block used as a value is not, and our line-start check catches it.
- net:hash prints main's hashes at 1 and 4 threads (0x8049ce0340fbae88, 0x47200c764a0dba1d, 0x57a090e9f576342b); save:resume, smoke and check:traps pass on f73e916. GitHub's Windows run of it passes: https://github.com/bvbahr/horse-and-sword/actions/runs/51787538064

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
