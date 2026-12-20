---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you size a scenario, seat players or split troops between players
  - you change who may order which formation
refs:
  - content/battle/formations.json
---

# D-LKWEVU5MVMZVUFT5 Each seat owns a fixed set of formations named in the scenario

## Context
Sheet drive-calls/2026-12-20c, answer `troops`: fixed-per-seat, as recommended. The bench's west side is three formations of 1,000, 1,000 and 500 agents, which 8 seats cannot share. The alternatives were splitting a side over the players who join, or a scenario per player count.

## Decision
Each seat owns a fixed set of formations, named in the scenario, which has at least 8 formations a side. A player orders only their own. The AI runs the formations of empty seats, or they are frozen, as the host's settings say.

## Why
- Troops are not split by how many players join, so the army's shape and the gates' scenario stay the same at any head count.
- It keeps one scenario to gate and to save, and fits a host that holds or freezes an empty seat (D-Y2CTB5SOQUWWXMAL).

## Consequences
- With two players each holds about 312 agents and the AI runs the other 75 % of their side.
