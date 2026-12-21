---
status: accepted
date: 2026-12-21
read_if:
  - changing when soldiers raise or lower their guards, or how the player's look picks an aim
refs:
  - core/battle/sim.pmr#read_wind_ups
  - core/battle/sim.pmr#lower_guards
  - core/battle/melee.pmr#aim_at
  - content/battle/melee.json
---

# D-T7XJ5Q5WSWQDVEBJ A soldier reads a blow as its wind-up begins and holds the guard briefly; the player's aim has a deadzone

## Context
Soldiers raised a guard only as a blow landed, so a guard never showed before the hit, and a guard once up stayed up. The owner's call on the chop-thrust sheet (2026-12-21a): raise early, hold briefly, and give the player's aim a small deadzone so a glance does not flip the guard.

## Decision
A soldier reads a blow when its wind-up begins, in resolve's serial phase where the last read wins, and lowers its guard after guard_hold_ms, one content value for every troop. An avatar's cocked blow is read at the press and again at its release. The player's aim keeps its side of the pitch threshold within aim_deadzone_deg, held on the client.

## Why
Reading at the wind-up lets the guard show before the blow, which is what makes reading a foe possible for players. A hold that runs out keeps a guard from standing for ever after a single read. Reading again at the release stops a held blow from outwaiting the hold. The serial phase keeps reads deterministic across threads. The deadzone is about input feel, so it belongs to the client and costs the host nothing.

## Consequences
Kill pace on the co-op battle rose about 4%: in a crush a later read at the other aim overwrites an earlier one. A hold per kind of troop waits for troop brains (B-BRJRCT7LUADWGP3N). Both values are content and the owner judges them in play.
