---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - The changes that cost it are named, each with what it costs on one host
  - Each of those costs is either brought down or judged worth it
---

# task/battle-tick-cost

## Purpose
A battle's tick costs two fifths more than it did two days earlier, and nobody chose that. What is to come (more in a fight, more players) goes on the same tick, so the cost is to be known, and what buys nothing taken back.

## Scope
In: which changes between 55fe027e31 and today's main made the crush and the formation battles dearer, by phase of the tick; taking back what buys nothing.
Out: any change to what a battle decides, so the digest stays; speed beyond what was lost; the linker's placing of hot loops (B-AOJRXZKHPYX5OO5V), which is only told apart from a real cost here.

## Context & constraints
- A cost that comes from a fight being another one (slower feet, longer weapons, the contact shapes the owner approved) is not a fault: it is named with what it buys.
- The placing of code alone moves a tick by up to 7 % on deb38.lan, so a smaller difference is none until a phase the change did not touch stands still.
- Measured on deb38.lan, where the two figures below come from, under that host's lock and only when it is quiet; the gate's own host is deb19.lan (D-BVLTGV3LTDOXIAG7).
- agent2's lead owns the contact hits and the reactions of bodies in `core/battle`; both are held by the owner.
- One round of finding and one of mending: what then remains goes to the backlog with its figure.

### Origin
Promoted from backlog: B-TADOIBLC6CFR6SAG Find what made the one-thread battle tick 40 % dearer since 27 December

### Why
The one-thread crush battle costs about 40 % more at the median than on 2026-12-27: on deb38, both built with pomar 0.1.3, p50 / p99 went from 2.58 / 3.43 ms at 55fe027e31 to 3.64 / 4.29 ms at 08edabd30e. The gate's 8 ms at p99 still holds, so nothing complained, and from 2026-12-28 the battle benches could not run at all, because the files sent to the host lacked `content/render`. M1 puts more load on the same tick.

### Done-when
- The changes that cost it are named, each with what it costs on one host
- Each of those costs is either brought down or judged worth it

### Notes
- The two are not the same fight: foot speeds were halved and the contact shapes replaced in between, so compare each phase of the tick, not only the total.
- The compiler does not explain it: 0.2.0 and 0.1.3 take the same time on the same code.


## Next
A sonnet subagent measures the merges between the two commits on deb38.lan (branch `battle-tick-cost`) and names what each cost, before anything is mended.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
