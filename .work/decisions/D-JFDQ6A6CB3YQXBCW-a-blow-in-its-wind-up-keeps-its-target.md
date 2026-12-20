---
status: accepted
date: 2026-12-20
read_if:
  - changing melee targeting or the telegraph
refs:
  - core/battle/sim.pmr#seek
---

# D-JFDQ6A6CB3YQXBCW A blow in its wind-up keeps its target

## Context
The client draws each soldier's blow winding up, so a player reads which side it will land on.

## Decision
A blow winding up stays aimed at the target it began on, and falls on no one if that target has fallen or left reach.

## Why
A telegraph must never show one target and hit another.

## Consequences
Some wind-ups fall on no one (39 % at 200 ms, 48 % at 500 ms on crush), which slows the kill pace.
