---
date: 2026-12-19
read_if:
  - you add a sim phase that carries state across ticks
  - you change what a save holds
refs:
  - core/save/battle.pmr#encode
  - core/save/battle.pmr#restore
  - core/battle/orders.pmr#apply
---

# L-WOHG5J7H6X2YY4HE Correctness (our design): a save holds only the state the next tick reads before any phase writes it

## Observation
Our design: everything else is derived at restore from content and the spawn, and the proof is byte-identical saves from a straight run and a restarted one, in both the bench and the crush scenarios (U-QVGJ2XANLGIFBTHU's Evidence). A new phase that carries state across ticks (a field written late and read early) silently breaks this, and one already has: orders and avatars (U-Z3NABSC7DBIZKVBW) put a formation's order and goal and the players' avatars and drive into the world, the tick reads them, and save format version 2 holds none of them. Today only the dev loop saves, and its battles have neither orders nor players, so its proof still stands.

## Why it matters
Keep the digest comparison of a straight and a restarted run as a bench when the sim grows (a check for s-bench-runner, or the decision on tests D-D4FZG3W2Q7WUFBOS).
