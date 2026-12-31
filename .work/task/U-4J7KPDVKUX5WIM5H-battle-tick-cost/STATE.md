---
phase: finalize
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
Nothing: both criteria are met. The placing of code is B-AOJRXZKHPYX5OO5V's, next.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
One thread on deb38.lan, medians of 5 runs by turns, built with clang; "even" means built so that the placing of code plays no part (`-falign-functions=64 -mbranches-within-32B-boundaries`):

| p50 / p99, ms | `55fe027e31` | main `7fece2bd` | even, both |
|---|---|---|---|
| Crush | 2.05 / 2.60 | 3.37 / 3.89 | 1.98 to 3.04 |
| Co-op | 1.41 / 1.76 | 1.32 / 2.00 | 1.31 to 1.20 |

- **`104412eb`: 1.14 ms of the crush, 0.22 of the co-op at that time, all of it steering.** Its two values do it, with the same number of men in reach: `room_m` 1.4 has every man look for a foe over 5.8 cells in place of 3.2 (0.91 ms of today's crush), and `look_every_ms` 100 has him choose his foe anew by a dearer search (0.28 ms; the two overlap). Both buy what the owner approved: men who keep their distance and turn to the nearer foe.
- **`a8e96654` and `46cf04f8`: 0.12 and 0.25 ms as built, nothing when even.** Jumps of one loop came to lie on 32-byte lines.
- Every other change between the two: under 0.1 ms. The compiler (0.1.3 to 0.2.0): nothing.
- **The one mend tried is not kept** (`989736b8`, taken back by `d0dffe74`): the grid says whose men a cell holds, and walks that look for foes leave out cells of comrades alone. Even builds: the crush's steering fell by 0.148 ms of the 0.15 asked for beforehand, and the co-op tick rose by 0.030 ms, all it was allowed. 10 % fewer instructions in the crush, 3 % more in co-op, the digests the same.
- **Judged worth it:** what `104412eb` costs is what the owner approved, and the crush is at half the gate's 8 ms at p99 with one thread. What the placing of code costs is worth nothing and is B-AOJRXZKHPYX5OO5V's.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: a cost of the tick is judged on builds in which the placing of code plays no part, or by counting instructions (into L-LY3C7TPTHFZR75XU)
- [x] backlog: what both flags win on today's main (noted on B-AOJRXZKHPYX5OO5V)
- [x] backlog: the mend that was tried, for when the tick runs short (noted on B-RJTPSPV4Z2LOEPFY)
