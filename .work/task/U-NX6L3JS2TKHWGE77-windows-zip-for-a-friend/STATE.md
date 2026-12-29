---
phase: execute
owner:
  - BR
  - claude
created: 2026-12-29
success_criteria:
  - The windows workflow keeps the zip it unpacked and played from as an artifact, packed from a pushed commit
  - The owner has the zip to try, and it goes up on horse-and-sword.surge.sh on their word
---

# task/windows-zip-for-a-friend

## Purpose
A friend of the owner is to try the game on a Windows 10 machine. The windows workflow already packs a zip and plays from it, but loses it with the runner.

## Scope
In: the workflow keeps the zip; the owner tries it; it goes up on surge.
Out: tags, the Linux zip and releases that run by themselves (B-JC2NYBOWIDDRQ5PO); a join screen; signing.

## Context & constraints
The owner's answer on drive-calls/2026-12-26h-with-friends (publishing): the zips wait as a draft until the owner has tried them, then go to horse-and-sword.surge.sh. The player text names the commit as the source, so the zip is packed from a pushed one.


## Next
Run the windows workflow on the branch, fetch its zip and hand it to the owner to try.
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
