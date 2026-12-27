---
status: accepted
date: 2026-12-27
read_if:
  - you change horse turning, crowd pushing on mounts, or mounted combat arcs
refs:
  - core/battle/melee.pmr#step
---

# D-E22YCOJGAHQXU3YE An unsteered player horse is never turned by its velocity

## Context
Mounted fighters align their horse's heading with its movement velocity. When a player's horse was stopped dead by a spear or stood idle among infantry, crowd-push velocity spun the horse and rotated the rider's attack and guard arcs.

## Decision
A horse whose player holds no drive key is never turned by its velocity; only active steering turns it toward its travel direction.

## Why
Without this rule, surrounding men pushing a halted player horse spin the rider unpredictably and corrupt the melee arc they are aiming.

## Consequences
Crowd pushes still separate overlapping bodies, while an unsteered player mount keeps the heading the player chose.
