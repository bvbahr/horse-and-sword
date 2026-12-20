---
status: proposed
date: 2026-12-20
read_if:
  - changing the melee controls
refs:
  - content/render/controls.json
  - client/controls.pmr#guarded
---

# D-3U5QR3BGKJDHHMYP Melee keys: arrow keys guard while held, left click strikes toward the guard

## Context
The player's avatar strikes and guards in one of four directions, beside moving, turning the camera and giving orders.

## Decision
A guard key per direction raises that guard while held; the left button strikes toward the guard held, or the last one guarded.

## Why
No collision with moving, the camera, the order keys or the seat keys. A first mapping: the owner's melee feel sheet (drive-calls/2026-12-20-melee-feel) chooses the one to keep.

## Consequences
The sheet's answer may replace this.
