---
phase: finalize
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
On main as `b0998e93`. Close.

## Evidence
- Drawn as the host has them: `test_other_riders_are_drawn_turned_as_the_host_has_them` runs world, snapshot, socket and served view for a soldier and another player on both sides. In a battle seen by a second client the error of the turn is 11.6 degrees rms, where it was 47.6; as a blow lands, 4.3 in the middle and 16.3 at p95, where it was 9.7 and 99. With the foe 50 degrees to the side, 450 ms after turning to him, it is at most 7.2, inside the step of 11.25.
- Smooth: the same test sees no turn go back or jump; one about to fall keeps his turn, one on foot has none. Left: a sway of some 4 degrees while the horse turns under a held aim (backlog).
- Cost: 3.8 to 4.5 % more bytes with 1,000 of 5,000 men mounted, 0.9 % in tactical_flank, none on foot. bench:net 0.470 to 0.471 Mbit/s a player with eight, worst second 0.747 of 3.0. Worst agent 216 of 277 bits.
- One review, nothing above low: 28 breakages, all caught but one that costs nothing.
- All gates, net:hash and smoke pass on the merged code `52ea1234`.

## Harvest
- [x] decision: riders' turn in 32 steps with a hold, behind a bit that says who rides
- [x] learning: seating a player re-arms the agent
- [x] backlog: the sway under a held aim
