---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - One snapshot's blocks share datagrams up to wire.datagram_bytes whatever their baselines or gaps between them, and a lost datagram still costs only the blocks it carried
  - Datagrams per snapshot at p50 in a coop battle of 5,000 fall from 34 to a handful, and bytes on the wire do not rise, shown by the host's report before and after
  - bench:net stays within its order and bandwidth budgets with 1 % loss, and the host's encode time stays within its budget
  - A damaged or foreign datagram is still refused and leaves the history as it was
---

# task/t-pack-snapshots

## Purpose
A snapshot goes to each client as 34 datagrams of about 80 bytes at p50, up to 40, because blocks with different baselines cannot share one. On Wi-Fi each datagram costs airtime, and the owner's client got its snapshots up to 172 ms apart. Fill datagrams to their budget instead.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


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
