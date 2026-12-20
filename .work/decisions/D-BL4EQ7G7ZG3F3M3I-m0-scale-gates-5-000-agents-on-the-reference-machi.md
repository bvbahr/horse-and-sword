---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are judging M0, a battle-scale spike or a performance budget
refs:
  - content/bench/benches.json
---

# D-BL4EQ7G7ZG3F3M3I M0 scale gates: 5,000 agents on the bench hosts

## Context
Owner's kickoff-2 answer `scale-gate` (choice `two-gates-5k`), 2026-12-19. It sets the numbers of the battle-scale design target (D-M3YZU7M3PKAOCSG2) as M0 gates, first on one reference machine; D-KPT4F4OSPTZG3BFM split the hosts soon after.

## Decision
M0 has two gates, both at 5,000 agents; the hosts are D-KPT4F4OSPTZG3BFM's, the sim gate on deb19 and the render gate on gpc21. First, the sim runs headless at a 30 Hz tick within 8 ms at p99. Second, rendered with the host server on the same machine at 1920x1080, the median frame is within 16.67 ms (60 fps) and p99 within 33.3 ms (30 fps). The gates are tightened once measurements show headroom: B-2TCIV6THOJZVEHAM sets the new bars once M1 adds its load. Battle size is set by the scenario; B-SIMV2QWHUDVI2KM4 holds the idea of letting a server scale it. turd1 is checked by hand at lower settings, with no gate.

## Why
Separating the sim from the rendered whole shows which one misses, and running the host server on the same machine matches single player, which runs both there.

## Consequences
The spikes must hit these numbers or explain the miss. The battle size of a gate run is the scenario's (crush 5,000).
