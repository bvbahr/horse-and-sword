---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - A client draws every rider it is told of, soldier or another player, turned as the host has them turned, within the step the wire sends it in, and a test through the real snapshot and served view fails when it does not
  - A rider who turns to a foe, loses them or dies is drawn turning smoothly, and one on foot is drawn as before
  - What it adds to a snapshot is measured in the battles net:hash and the bench use, and a snapshot stays within its budget
  - mise run check, pomar check for linux, macos and windows, fmt, line starts, reuse lint, dp check, net:hash and smoke pass
---

# task/rider-turn-on-the-wire

## Purpose
Tell clients which way a rider is turned on their horse. The host sends a mounted soldier's horse heading as `face` and nothing of the rider, so every rider but the player's own is drawn facing the horse's nose. The mounted sword (`U-FBXKSOR4MSQDLKQC`) stands side-on to its foe, so in a served game its rider would be seen striking about 50 degrees away from the man.

## Scope
In: `core/net/{agent_code,snapshot}.pmr`, `client/served.pmr`, their tests.
Out: how a rider turns or fights in the simulation, the poses, `content/render/`, the player's own rider (drawn from their own input already).

## Context & constraints
- `client/observer.pmr` already shows the turn; `battle_view::AgentView.trunk_yaw` is what the poses read, and `client/glide.pmr` smooths it.
- A coarse step will do: a soldier's `face` goes in 32 steps of the turn. Only the mounted should pay for it, and only when it changes.
- It lands on main before the mounted sword does. The mounted sword's coder leaves these files alone.


## Next
A coder on a branch from main as soon as a slot is free; one review; gates; land before `mounted-bearer-sword`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
