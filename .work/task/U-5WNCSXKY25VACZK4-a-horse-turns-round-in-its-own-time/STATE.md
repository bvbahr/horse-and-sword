---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - In the counted battles no horse turns farther in one step than a bound set from how fast a horse can turn, but where it is set down anew
  - Riders reach and strike their foes as often as before, and a run or a ride takes at most a tenth longer
  - A player's own horse obeys the same bound, and the client shows it where the host has it
  - The test with a delayed connection in `core/net/room_test.pmr` also holds the client's halt to the host's, once the first stop has arrived
  - check, check:traps, net:hash, save:resume and smoke pass, and a Windows run
---

# task/a-horse-turns-round-in-its-own-time

## Purpose
Whoever watches or sits a slow horse sees it come round on its feet, where today it can face about within a single step as soon as it is pushed, or sets off, another way than it stands.

## Scope
In: how a horse's heading follows its way (`core/battle/melee.pmr#step` and its callers), for the riders the computer moves and for the player's, on the host and in the client's prediction.
Out: how hard a horse starts, brakes and gallops; what a push does to a body's place; where riders go; the rider's sway (B-LQ4XW53LBAZ7OGVL); the drawing of the legs.

## Context & constraints
- Above `body_turns_mps` (0.3 m/s) a horse faces the way it moves, at once. Below it, it turns at `mounted_pivot_deg_s` (85 degrees a second). A courser gains 0.333 m/s in one step of a thirtieth of a second, so one step is enough to cross over.
- A player's horse whose player holds no key is never turned by its velocity (D-E22YCOJGAHQXU3YE). The computer's riders have no such rule: a push turns their horses.
- The host and the client's prediction step the same function and have to stay the same to the bit. The heading is saved, is on the wire and turns the arcs of the rider's blows and guard.
- How a player's horse feels is the owner's: the bound stays above what a player rides on purpose, and what is left to taste goes on a sheet.
- The design, its trial, counts and tools are on the shelf, a-horse-turns-in-time/. Most turns in one step come from setting off, nearly as many from pushes. The design is one rule for every horse: a bound of 300 degrees a second, and until a horse is under way it goes only where its nose points and no push turns it. It takes the place of D-E22YCOJGAHQXU3YE, which needs a successor when this lands.
- One bound of the design holds only in part: riders have their foe outside their arc for a quarter less of the time, but spells of 2 s are up from 1.3 to 2.9 per 100 minutes. Blows that hit do not fall, so it is taken.

### Origin
Promoted from backlog: B-XGUWLXETLGSMFNRN Player horse stand follow-ups: RTT pre_halted assertion and post-stand body_turns_mps snap, and the line on a pushed horse in B-6MMXGWCM22E2MNNM.

## Next
Built on the branch, with the nose first for the player's horse too, and the six findings of astra's review are mended (shelf, a-horse-turns-in-time/reviews/code-1.md). The look at the mends (code-2.md) settles three of them and leaves three small rests: a rider who can still cross the saddle as a blow ends, but only where blows land by touch, which the game has off; his guard on the other side for one frame when the host corrects the horse right behind him; and a least turning rate that suits 30 ticks a second and not 60. The same coder mends them when one of the two places is free. Then all checks and a Windows run on that head.

Whether the player's horse is to set off nose first is asked on the shelf's drive-calls/2027-01-02-own-horse, question `sets-off`; it lands when the owner has answered. Then D-E22YCOJGAHQXU3YE gets its successor.

## Evidence
- Over 270 battles on `d3203b5c`, against main at `9d9bab93`: most turned in a step 10.0 degrees (180 before); hits 3.433 a rider-minute (3.455), blows begun 5.833 (5.938); a run until its blow 1.025 s (1.020); rides at a flank that strike 98.5 % (96.1); blows of a charge in the air 20.9 % (21.2). Runs with a blow fell from 60.8 to 58.1 %.
- What the forecast that turns costs, 11 pairs of the large battle: its worst tick 4.21 to 4.56 ms at the median, of 8 ms.
- All checks passed on `d3203b5c`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
