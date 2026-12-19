---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are judging M0, a battle-scale spike or a performance budget
refs:
---

# D-BL4EQ7G7ZG3F3M3I M0 scale gates: 5,000 agents on the reference machine

## Context
Owner's kickoff-2 answer `scale-gate` (choice `two-gates-5k`), 2026-12-19. It sets the numbers of the battle-scale design target (D-OMKHUH23DAJ3PO62) as M0 gates.

## Decision
M0 has two gates on the reference machine, both at 5,000 agents. First, the sim runs headless at a 30 Hz tick within 8 ms at p99. Second, rendered with the host server on the same machine at 1920x1080, it holds 60 fps with p99 at least 30 fps. The gates are tightened once measurements show headroom. Battle size is a host setting. turd1 is checked by hand at lower settings, with no gate.

## Why
Separating the sim from the rendered whole shows which one misses, and running the host server on the same machine matches single player, which runs both there.

## Consequences
The spikes must hit these numbers or explain the miss. Battle size must be configurable per host.
