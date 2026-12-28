---
phase: execute
parent: U-RUBOIRVSAQVTOEIF
owner:
  - BR
  - agy
created: 2026-12-28
success_criteria:
  - UnitKind supports 1..=WEAPON_SLOTS_MOST (4) weapon slots with melee and ranged weapon/quiver schemas, optional hands (one|two), tuning.json weapon_swap_s (1..=255 ticks), shared finite ammo pools (AMMO_POOLS_MOST=4, 1..=65534) and unified unlimited representation (ammo_pool=-1), enforcing all fail-closed kit and troop captain/set slot+pool-key parity rules
  - World tracks per-agent active_slot, swap_ticks, ammo_pool_left, draw_ticks, and draw_pitch with unified ammo helpers (has_ammo, spend_ammo, hud_ammo_left), weapon swap initiation/countdown/cancellation, captain/bearer transitions preserving and clamping finite ammo and dormant bearer pools, and hashes all new state into world::digest
  - Wire (handshake VERSION 25, STANCE_BITS 5 with WEAPON_SLOT/SWAPPING, AvatarState ammo_left/slot_flags, uplink EventKind 4-bit tag + Swap, fight::hear Swap + melee lockout during swap or ranged slot, fight::Pending.weapon_slot, snapshot::held slot/swap decode, core/net/content fit) and Save (header VERSION 27, core/save/battle exact + Under.EditedContent pool-key remapping preserving dormant bearer pools, core/save/host) round-trip cleanly and reject corrupt/older formats
  - Client resolves multi-weapon per-slot render bodies from snapshot active_slot cleanly with zero visual or behavioural regressions for existing single-weapon troops
  - Unit tests cover multi-weapon kits, shared/stack/unlimited ammo pools, swaps, melee lockouts, captain/bearer transitions, edited-save pool remapping, and wire round-trips; mise run check, check:traps, net:hash (1t==4t), save:resume, net:udp, and smoke all pass, and independent astra review approves
---

# slice/s-two-weapons

## Purpose
Lay the multi-weapon carry, shared finite ammo pool, weapon swap, and captain/bearer transition foundation required for M3 archers and javelin skirmishers (D-YMCWSZVFTLXPM4DD), without yet adding ballistic flight, missile replication, or shipped archer troops.

## Scope
In: multi-weapon `UnitKind` slots (`1..=WEAPON_SLOTS_MOST (4)`), ranged/quiver item schemas and optional `hands` (`one`|`two`), `tuning.json#weapon_swap_s`, shared finite ammo pools (`AMMO_POOLS_MOST = 4`) and unified unlimited representation (`ammo_pool = -1`), fail-closed kit & troop captain/set parity checks, `World` per-agent carry/swap/ammo/draw fields + unified helpers + captain/bearer transitions + `world::digest`, wire (`handshake::VERSION = 25`, 5-bit `STANCE_BITS`, `AvatarState.ammo_left`/`slot_flags`, 4-bit `uplink::EventKind` + `Swap`, `fight::hear` `Swap` + melee lockout + `Pending.weapon_slot`, ranged-aware `snapshot::held`, `core/net/content.pmr#fit`), save (`header::VERSION = 27`, `core/save/battle.pmr` exact + `Under.EditedContent` pool-key remapping preserving dormant bearer pools, `core/save/host.pmr`), client per-slot render body resolution, and full tests + `astra` review.
Out: `core/battle/forms.pmr` (not on `main` yet; comes from M2 `slice/s-contact-shapes`), ballistic flight and `content/battle/missiles.json` (`s-arrows-fly`), `KIND_MISSILES` replication (`s-arrows-seen`), shipped bows/quivers/archer troops/AI shooting (`s-archer-troops`), ranged orders (`s-archers-commanded`), and player `Draw`/`CancelDraw`/`Loose` + bow controls (`s-avatar-bow`).

## Context & constraints
- Follows `D-YMCWSZVFTLXPM4DD` and `a19c5f4:.work/slice/U-34N6SVUZGX2S3BCQ-s-ranged-design/DESIGN.md` (§1, §4, §6A, §6E, §7A Swap/lockout, §8).
- Owner explicitly authorized starting `slice/s-two-weapons` ahead of M2's remaining sim merges (2026-12-28). Note that `core/battle/forms.pmr` lands later with `s-contact-shapes` (so `of_entry_slot` belongs to `s-arrows-fly` / post-`s-contact-shapes`, while client per-slot body lookup lands here).
- Respect `L-BFHCXQZ3IBDTTAUN` (`world::retune` clears derived state identically to `world::arm`), `L-5AXQQ7XJNBCBYZL5` (dead combat cleanup clears swap/draw state), `L-NUZEWPWU4VYC2KFS` (wire sizing constants in handshake-only leaf modules), `L-WOHG5J7H6X2YY4HE` (save holds only state read before write), and `D-RFKOGXCGXOYMT6HW` / `L-2ZBYVQN5GHBDWV63` (bearer kit & transitions).
- Existing shipped battles must remain behaviorally identical (only `net:hash` / `world::digest` moves if new hashed fields shift the digest; `1t == 4t` parity and all M0–M2 gates must hold).


## Next
Survey `core/battle/{items,content,world,sim,skills,melee,brain}.pmr`, `core/net/*`, `core/save/*`, and `client/{units,served,pose}.pmr`, then implement multi-weapon carry, ammo pools, swaps, wire/save bumps, and tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
