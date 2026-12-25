---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - 48 battles each of the ones players are given, coop above all, with the kits as dealt, exchanged between the sides, and alike, show whether the winner follows the kits
  - If he does, men in the same place in both armies wear the same kit
---

# task/fair-kits

## Purpose
`Troop.entry_of` deals kits by agent number, so in a given scenario one side has the better-dressed men in the front rank every time it is fought. Whether that decides battles has to be known before M2's gates and playtest judge how strong the troops are. It is not shown to matter: with the kits as dealt the west wins 25 of 48 battles of four_tiers, with the same kits on both sides 27.

## Scope
In: the measuring; and, if the winner follows the kits, dealing them by the place in the company instead.
Out: how strong a kit is; an advantage that comes from the layout of a battle, which is reported and not mended here.

## Context & constraints
- From the design of U-YSXROH2DZUKYP4PQ. An earlier trial was unfair with equal kits too until its lines met at varying ticks, which points at the layout and not at the kits.
- Soldiers of a troop differ by the gear they carry (D-6JB2OE7R4UTDWKBB): a front rank all dressed alike is no cure.

## Next
Close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, bounds written first (gpc21:/scratch/agent1/horse-and-sword/scratch/fair-kits/criteria.txt): 48 seeds each of the eight shipped battles with several kits to a troop, as dealt, exchanged and alike. West's wins as dealt and exchanged, and the shift of the margin beside its bound, in points of a hundred: coop 0 and 0, +0.07 of 0.89; four_tiers 23 and 27, +0.52 of 1.44; army_center_breakthrough 48 and 48, 0.00 of 0.77; army_dynamic_reserves 1 and 0, -0.40 of 1.06; army_personas 10 and 4, -0.02 of 1.59. On 96 seeds: coop_adaptive 96 and 96, +0.72 of 2.55; army_refused_flank 49 and 41, -0.67 of 2.75; tactical_flank 96 and 96, -0.72 of 1.08, its interval reaching 1.25, over the bound by the letter on the first 48 and well inside it on 48 fresh ones. The winner does not follow the kits. The lead recomputed the table from the raw battles: the same.
- The second criterion asks for nothing, as the winner does not follow the kits: no code or content changed.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
