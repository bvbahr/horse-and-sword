---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
  - 'TODO: person and/or agent'
created: 2026-12-20
success_criteria:
  - The encoder owns the header's size (worst case and the bench's count both come from it), and the content check and the bench read it from there
  - 'The encoder owns the header''s size: the content check''s worst case and the bench''s count both come from it'
  - bench:net runs the server's host tick and command handling (core/net), or the task records why the remaining difference must stay
---

# task/t-net-header-and-host-tick

## Purpose
The snapshot header's size has one owner, and the netcode bench runs the host tick the server runs, so a net fix lands once and the bench measures what is served (support work for M1's playtest and gates)

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-6P7HAYO4LAERVI3V The snapshot header's size is written in three places

### Why
The header's size is written in the encoder (core/net/snapshot.pmr), as `SNAPSHOT_HEADER_BYTES` in core/net/content.pmr (the worst case, which the content check fits blocks against) and as a literal 16 in bench/net/snapshot_run.pmr (the figure the bench counts). They can drift apart without any check noticing, and the bench's header share and the load-time refusal of oversized blocks would then be wrong.

### Done-when
- The encoder owns the header's size (worst case and the bench's count both come from it), and the content check and the bench read it from there

### Notes
TODO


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
- 2026-12-20 Also takes B-LSHSPLRPG76MO7TW (core/net/serve.pmr repeats bench/net/snapshot_run.pmr's tick and command code, so a fix lands twice), dropped into this task
- 2026-12-20 header_code owns the snapshot header's layout and sizes
