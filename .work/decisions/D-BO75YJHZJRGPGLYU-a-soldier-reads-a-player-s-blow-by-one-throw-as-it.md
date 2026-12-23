---
status: accepted
date: 2026-12-23
read_if:
  - changing when soldiers raise or lower their guards
  - changing what a foe makes of a blow that is changed, dropped or drawn again
refs:
  - core/net/fight.pmr#hear
  - core/battle/sim.pmr#defend_thrown
  - core/battle/sim.pmr#read_wind_ups
  - core/battle/sim.pmr#lower_guards
  - content/battle/melee.json
supersedes:
  - D-T7XJ5Q5WSWQDVEBJ
---

# D-BO75YJHZJRGPGLYU A soldier reads a player's blow by one throw as it is drawn, and a late change is a trick read by a chance of its own

## Context
Soldiers raised a guard only as a blow landed, so a guard never showed before the hit, and once up it stayed up; the owner asked for guards raised early and held briefly (drive-calls/2026-12-21a). Reading a player's blow at the draw and again at the release then answered it 58 times in 100 at a chance of 35, and with four ways to choose from a player who watches the guard could draw again until the foe stood wrong. The owner wants a blow free to change until it is let go, "to allow for being tricky" (drive-calls/2026-12-22f-four-aims).

## Decision
- A soldier reads a blow as its wind-up begins, in the serial phase, and lowers the guard after one time in content for every troop.
- A player's blow is read by one throw, at the draw. A foe who could not be asked then is asked at the release; one who missed it stays unaware.
- A way changed within a short grace is the same blow. Changed later, or drawn anew after a blow the foe had read, it is a trick: that foe reads it with a chance of its own, higher than the ordinary one and below certainty.
- A blow held longer than a guard is held is read anew at its release.
- What a foe read lasts while the guard it raised stands, no longer than a guard is held, and until another foe is shown a blow. A blow drawn at nobody ends nothing.

## Why
- Reading at the wind-up lets the guard show before the blow, which is what makes reading a foe possible for a player.
- One throw a blow makes the chance in content the chance in play.
- A foe who has seen one blow is on their toes. Without the higher chance, watching the guard and changing would nearly always win; with a second plain throw, an honest feint would be stopped more often than a plain blow.
- The grace is there because a flick may come as the attack starts.
- The serial phase keeps the reads the same whatever the number of threads.

## Consequences
- A player who sees a guard go up may drop the blow, wait until the guard falls and draw afresh, and the foe reads it as any new blow. It costs time only; the owner judges it in play.
- A draw at a second foe in between makes the first forget, too: remembering one blow for each foe is not worth its state in the save.
- In a crush a later read overwrites an earlier one, so the kill pace hangs on the hold too.
- A hold for each kind of troop waits for troop brains (B-BRJRCT7LUADWGP3N).
