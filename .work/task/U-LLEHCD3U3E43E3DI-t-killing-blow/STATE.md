---
phase: finalize
parent: U-RZFZBSQMAH5J23SH
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - The host records the blow kind and the direction of the blow that killed an agent, whoever struck it, and a save keeps both
  - Every client is told both in the snapshots, also one that joins later, without a living agent costing a bit more
  - 'The battle is unchanged: net:hash prints the hash it did before, and save:resume passes'
---

# task/t-killing-blow

## Purpose
Every client knows which blow killed each of the fallen and from which way it came, so all draw the same kill.

## Scope
In: core/ records, saves and tells the killing blow; client/served.pmr fills AgentView.fell.
Out: what any client draws of it (t-corpses, t-blood).

## Context & constraints
Every blow lands through `land` in core/battle/sim.pmr, so it alone records a death: `kill_blow` and `kill_from` of world::World, both -1 while an agent lives and for a death no blow dealt. A blow the host judged after rewinding takes its direction from where it was judged, not from where the two stand then.

The world digest does not cover the two fields: they are read by no tick, and they mean something only for the fallen, which the digest skips (L-OPS23E2ZTBODPR3Z), so covering them would change the printed hashes to catch nothing in the battle. A save keeps them and save:resume compares the saves byte for byte.

On the wire the dead say the kill in fields that mean nothing for them: see `Quant` in core/net/snapshot.pmr.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- `mise run net:hash`: ticks 300, 600, 1200 print 0xe29ed75684b72e49, 0xf73bce53d0e4ef0e, 0x657a9f6485ec381b at 1 and 4 threads, as before the change.
- `mise run save:resume`: passes at 1 and 4 threads; the save holds 2205 fallen.
- `mise run check`: passes; the save test keeps a killing blow, and the snapshot test tells one whole and one as a delta.
- `mise run bench:net`, default seed, mean upload per player: 0.503 Mbit/s with 8 players and 0.358 with 5, both unchanged; worst client 0.573 to 0.574, worst second 0.798 to 0.800.
- `mise run smoke`: passes.
- Not covered by a test: that `land` keeps the first killing blow, and `since_s` in client/served.pmr.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: a sim test that the blow which brings an agent down stays its kill when more land on the same tick; the save and snapshot tests set the kill by hand.
