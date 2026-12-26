---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - One task packs a Windows zip whose programs start, unpacked, on a Windows without our tools, SDL3 or a compiler's runtime
  - 'The Windows workflow makes that zip and plays from it as unpacked: alone, and a client that joins its server'
  - The zip holds every licence text it owes and a player text in Windows' own words
---

# task/a-zip-for-windows

## Purpose
The owner's friends play on Windows. One of them should unpack a zip and play, with nothing to install, as on Linux.

## Scope
In: `mise run pack` on Windows; the player text for Windows; a check in the Windows workflow that plays from the unpacked zip.
Out: the workflow that releases from a tag and how a release goes out (B-JC2NYBOWIDDRQ5PO, the owner's call); signing; what a failed start says (U-5PVN43U2HC7HESMF).

## Context & constraints
- GitHub's runner is the only Windows we have, and it has the compiler and its runtime, which a player's machine lacks. What the programs need is therefore read from the programs.
- The zip is not put anywhere the public can fetch it before the owner has said how releases go out.
- What a zip holds must be free to ship (D-472JAFC3SW525AZP), with its licence texts.

## Next
A worker builds it on the branch a-zip-for-windows; then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
