---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - A scenario names a body by group and member and the pieces it wears, and that body fights with exactly those, whoever steers it
  - Picks from a file and picks from a person pass one function, with every refusal it had and a reason each
  - Host and client agree on the entry of every agent through joining, falling, taking over, leaving, rejoining and a save read back
  - A fighter with a kit of their own starts with the fighter's whole health and pace in any troop, and never bears the standard
  - A battle without own kits runs as it did, shown by an unchanged state digest over the shipped scenarios, and costs no more on deb38.lan
  - mise run check passed on the merged code, and an independent review with nothing at medium or above
---

# task/own-kits

## Purpose
One fighter can wear a kit of their own in a battle, whichever troop they lead. The campaign needs it so that players choose their
own gear (the owner, 2026-12-31, on the campaign skills sheet: "we should add inventory and gear so that the player may change and
choose for themselves which gear they have equipped"); a scenario can use it for any bout.

## Scope
In:
- Step 1: picks to a kit as a function without a file, split off `core/battle/content.pmr#Kit.read_kit`.
- Step 2: `own_kits` in a scenario, `fighter` in `content/battle/units.json`, one entry for each own kit at the end of the table of
  units, asked for wherever a body gets its health, kind, ammunition and look, on the host and in the client. A new scenario in which
  a levy's captain fights with sword and shield.

Out: bodies put together from parts (step 3, waits for the owner's answer `mixes`), a rider's kit, bows and second weapons
(B-FHJTPXX24ELDZAWF), weight, everything in the campaign.

## Context & constraints
- Design and plan are the slice own-gear, U-O6NZJNKZM5SGA3JB, on branch `own-gear`: its DESIGN.md ("One fighter, one entry of their
  own", "What a kit may be") and PLAN.md, steps 1 and 2. That slice belongs to the campaign line; this task is the part of it for main.
- `World.kind` is one byte (D-O5POPJ36FLPMY5D7). A kit whose items no standing body wears is refused by name.
- The kit belongs to the body, named by group and member, not to whoever steers it.
- No message and no save changes its form.
- Other open branches change nearby code: `mounted-bearer-sword` and `mounted-guard-clear` (`core/battle/{content,forms,items,sim}.pmr`),
  `player-rewind-contact` (`core/battle/{forms,world}.pmr`), `commander-keeps-his-order` (`core/battle/content.pmr`). Whoever lands
  later merges; keep the change to those files small.

## Next
Step 1, then step 2, by one coder on branch `own-gear-battle`; then an independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
