---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-27
success_criteria:
  - Foot archers (long bow and steppe recurve bow in content, limited quiver, sidearm) and players shoot ballistic arrows that hit bodies and shields they touch, integrated with archery skills, friendly-fire hold-off (overridden by attack orders), orders, and AI commander
  - Javelins (with throwing skill), charge (B-3G3MYWJ3FFC35SHS), the orders menu by category (B-IHOIMSWUL2YMJO5P), and guard countermeasures (B-MZWO5AMUL756IGVU) follow before M3 closes
  - 'M0, M1 and M2 gates hold: sim (8 ms p99 at 5,000), render, serve (3 Mbit/s, no late ticks), 1t == 4t determinism, save and resume'
  - 'Feel (owner): after playtesting archers (and the remaining M3 slices), the owner judges ranged combat and M3 acceptable or says what to change'
---

# milestone/m3-ranged-and-tactics

## Purpose
Ranged weapons (ballistic bows first, then javelins) with plausible contact hits, shields, skills, commands, and player shooting, followed by the remaining M3 candidates (charge, orders menu, guard countermeasures)

## Scope
In: general content-driven ballistics and archers first (two-weapon carry, ballistic flight and contact hits including shields at rest, wire/render/stuck missiles, foot archer troops with long bow and steppe recurve bow, archery skill integration, limited quivers, friendly-fire hold-off overridden by attack orders, orders & AI commander, player bows, archer gates and playtest), followed by javelins (with throwing skill) and the remaining M3 candidates (charge B-3G3MYWJ3FFC35SHS, orders menu B-IHOIMSWUL2YMJO5P, guard countermeasures B-MZWO5AMUL756IGVU).
Out: mounted archers (deferred; design keeps the door open); crosshair height for melee strokes and riders (B-3KDWCCLV7T4LXUMF); per-part armour coverage before gear carries coverage (D-SPIGKMVSQSTISJ23 holds until then).

## Context & constraints
- Owner answers recorded on drive-calls/2026-12-27a-archers/archers.answers.jsonl (2026-12-27): `what-is-m3=ranged-first`, `when=design-now`, `first-cut=bows`, `unless-contact=arrows-touch`, `player-bows=in-cut`, `quiver=limited`, `friendly-fire=hits-anyone-careful`, `ordered-into-melee=order-overrides`, `mounted-archers=later`, plus comments suggesting long bow and steppe recurve bow and integrating archery and throwing skills.
- Only `s-ranged-design` ran beside M2; `drive-calls/2026-12-26b-contact` has since adopted shared contact hits (`touch=yes`, `inside=counts`, `clash=any`, `comrades=stop`), and `s-two-weapons` → `s-arrows-fly` wait until M2's open sim slices (including contact hits) merge to `main`, followed by re-running the volley probe on merged M2 `main` before starting `s-arrows-fly`.
- Reference hosts and budgets (D-BL4EQ7G7ZG3F3M3I, D-BVLTGV3LTDOXIAG7): 8 ms p99 sim at 5,000 on deb19; 3 Mbit/s a player and no late ticks; 1t == 4t determinism; save version bumped and old saves refused with a reason on every slice adding saved state.
- `contact-hits-cost` (U-6RWQAFCZM22UHHNQ, branch `contact-hits-cost` at `8846739`) brought the 5,000-man crush with contact hits to 6.78 ms p99 on 1 thread on deb19 (3.80 ms on 2, 2.48 ms on 4); the grid half is already on `main` (`81a8c88`, 3.53 ms on 1 thread without contact hits).

### Origin
Promoted from backlog: B-SBNZEFSBKX2VOGZY Ranged weapons: javelins and bows, with plausible hits and shields

### Why
The owner wants ranged weapons next after M1 (sheet drive-calls/2026-12-20c): "the next after that is ranged weapons - e.g. javelins, bows and arrows, and best case we can make it very realistically plausible wrt where they hit and if shields take the hits or not". It builds on directional melee (D-FS6BUG4M7H6CJYBH), where a blow's direction and what stops it are already content.

### Notes
Needs M1's netcode for aiming and hit judging (D-FGZVB444O5T66XOK) to carry projectiles.
- Owner scope calls answered on drive-calls/2026-12-27a-archers (2026-12-27). Shared contact hits adopted on drive-calls/2026-12-26b-contact (`touch=yes`).


## Next
Wait for M2's remaining open sim slices (notably `s-contact-shapes` / `core/battle/forms.pmr`) to merge to `main`, re-run the volley probe on merged M2 `main`, then open `slice/s-arrows-fly` (general ballistic flight + `of_entry_slot`).

## Evidence
- `slice/s-ranged-design` (`U-34N6SVUZGX2S3BCQ`) closed with `astra` Round-4 `APPROVE`, strictly quiet `deb19.lan` 5,000-agent volley+melee probe passing all pre-stated bounds (adopted `26b-contact` Branch A served 8 seats 1t/2t/4t `5.869 / 3.596 / 2.762 ms <= 8.0 ms`, peak upload `2.545 Mbit/s <= 3.0 Mbit/s`, `0` brute-force oracle mismatches across `12,693` checks, `1t==2t==4t` digest parity), and 5 structural decisions recorded: `D-FVIQ5YUNTRIAS6VZ`, `D-RPXTEBYEFLLWUSEA`, `D-5EHJMYBNWY2UI3IH`, `D-46LZ2D2GMD4OVZTW`, `D-YMCWSZVFTLXPM4DD`.
- `slice/s-two-weapons` (`U-UXDZ7HPKIAKVKOC2`) closed with `astra` Round-4 `APPROVE` (0 blocking/major findings), full M0–M2 gates passing (`check`, `check:traps` 353/353, `net:hash` 1t==4t with exact `main` AI commander digest parity, `save:resume` 4/4, `net:udp`, `smoke`), multi-weapon carry/shared ammo pools/swaps/v25 wire (`STANCE_BITS = 6`)/v27 save/client per-slot body lookup landed, and 2 learnings recorded (`L-WE6NFFAOSFDDHKMI`, `L-XOZ2WHIH3YQBWF4C`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
