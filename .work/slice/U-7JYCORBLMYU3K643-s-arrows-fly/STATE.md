---
phase: execute
parent: U-RUBOIRVSAQVTOEIF
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - content/battle/missiles.json holds the arrow kinds, is part of the battle content digest, and a battle whose ranged item names an unknown missile, or shoots one too fast for its drag, is refused at load with the key named
  - A missile's flight is a pure fixed-step function from a quantised launch, the same on host and client, that ends at the ground, the field's edge or its longest flight
  - A missile meets the drawn bodies and shields, shields at rest included, mounted and pinned riders included, with no hit lost to a cheaper bound against a brute-force oracle
  - Missiles fly in the sim from a fixture-only shooter, hit with summed armour, are saved in flight, and are the same at 1 and 4 threads
  - The volley probe re-run on merged M2 main and the sim gate (8 ms p99 at 5,000 on deb19) hold
---

# slice/s-arrows-fly

## Purpose
Arrows fly and land in the sim by what they touch, so that archers can be built on it.

## Scope
In: missile kinds as content, ballistic flight, the contact test of a leg of flight against posed bodies and shields, then the pool, the runner phase, damage and the save of missiles in flight, with a fixture-only shooter.
Out: the wire and the look of arrows (s-arrows-seen), bows and archer troops in the shipped content (s-archer-troops), player bows (s-avatar-bow).

## Context & constraints
- The design is in the closed slice `U-34N6SVUZGX2S3BCQ` (`dp dig`), its reasons in `D-RPXTEBYEFLLWUSEA`, `D-5EHJMYBNWY2UI3IH`, `D-46LZ2D2GMD4OVZTW`, `D-YMCWSZVFTLXPM4DD`.
- On 2026-12-30 the owner asked for the flight, the kinds and the contact test now, ahead of the milestone's wait for M2's sim slices, because they touch none of the files that the open M2 tasks change. They add nothing to a tick until something shoots.
- The rest of the slice still waits: `slice/s-contact-hits` closes, then the volley probe is run again on that main, and only then are missiles wired into the world, the runner and the save.
- The probe never hit a horse, so mounted targets have no evidence from it.
- The flight, the kinds and the contact test are on main since `f959e151` (`core/battle/{ballistics,missiles,missile_contact}.pmr`), and nothing calls them yet.
- `missile_contact` bounds a fighter to the sides only. The walk of the grid is to pass over fighters that a missile flies above, for which `forms` must first tell the height of its tallest shape.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The first three criteria hold on main at f959e151 but for the end of a flight at its longest time, which the pool will count; the proof is in the closed tasks U-QKDKX5MEW6SBPU4E and U-DNY5B57CVQO7XUZZ (dp dig).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
