---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - mise run check fails on a line whose first token is - or & continuing the line before
  - it accepts a & argument of a call split over lines (the line before ends in ( or ,), as in core/campaign/rules.pmr
  - The pre-commit check reuses one build folder, or removes its own when it ends (B-6FUBAF76652VJZNI)
---

# slice/s-check-hygiene

## Purpose
check refuses pomar's silent statement split, and the pre-commit check leaves no build folder behind (support work for every M1 slice)

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-K3GRPA7UU44GYTSH Make mise run check refuse a pomar line that continues the line before with a leading - or &

### Why
pomar 0.1.2 silently starts a new statement at such a line, even under --deny-warnings (L-QOMVWHCSGFUU5BKG); the evaluation names this check as what closes that risk until upstream warns.

### Done-when
- mise run check fails on a line whose first token is - or & continuing the line before
- it accepts a & argument of a call split over lines (the line before ends in ( or ,), as in core/campaign/rules.pmr

### Notes
None such is in the code today.


## Next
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

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 absorbs B-6FUBAF76652VJZNI: Every commit's check runs in a fresh snapshot folder, and mise keys build output by the checkout's path, so each commit leaves a build folder under /scratch/$USER/horse-and-sword that nothing removes; about fifty piled up in one day. Seen in .githooks/pre-commit (the snapshot from mktemp) and mise.toml#HAS_OUT (config_root hashed).
