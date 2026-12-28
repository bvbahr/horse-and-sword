---
phase: finalize
parent: U-RUBOIRVSAQVTOEIF
owner:
  - BR
  - agy
created: 2026-12-28
success_criteria:
  - UnitKind supports 1..=WEAPON_SLOTS_MOST (4) weapon slots with melee and ranged weapon/quiver schemas, optional hands (one|two), tuning.json weapon_swap_s (1..=255 ticks), shared finite ammo pools (AMMO_POOLS_MOST=4, 1..=65534) and unified unlimited representation (ammo_pool=-1), enforcing all fail-closed kit and troop captain/set slot+pool-key parity rules
  - World tracks per-agent active_slot, swap_ticks, ammo_pool_left, draw_ticks, and draw_pitch with unified ammo helpers (has_ammo, spend_ammo, hud_ammo_left), weapon swap initiation/countdown/cancellation, captain/bearer transitions preserving and clamping finite ammo and dormant bearer pools, and hashes all new state into world::digest
  - Wire (handshake VERSION 25, STANCE_BITS 6 with WEAPON_SLOT/SWAPPING above HALTED bit 2, AvatarState ammo_left/slot_flags, uplink EventKind 4-bit tag + Swap, fight::hear Swap + melee lockout during swap or ranged slot, fight::Pending.weapon_slot, snapshot::held slot/swap decode, core/net/content fit) and Save (header VERSION 27, core/save/battle exact + Under.EditedContent pool-key remapping preserving dormant bearer pools, core/save/host) round-trip cleanly and reject corrupt/older formats
  - Client resolves multi-weapon per-slot render bodies from snapshot active_slot cleanly with zero visual or behavioural regressions for existing single-weapon troops
  - Unit tests cover multi-weapon kits, shared/stack/unlimited ammo pools, swaps, melee lockouts, captain/bearer transitions, edited-save pool remapping, and wire round-trips; mise run check, check:traps, net:hash (1t==4t), save:resume, net:udp, and smoke all pass, and independent astra review approves
---

# slice/s-two-weapons

## Purpose
Lay the multi-weapon carry, shared finite ammo pool, weapon swap, and captain/bearer transition foundation required for M3 archers and javelin skirmishers (D-YMCWSZVFTLXPM4DD), without yet adding ballistic flight, missile replication, or shipped archer troops.

## Scope
In: multi-weapon `UnitKind` slots (`1..=WEAPON_SLOTS_MOST (4)`), ranged/quiver item schemas and optional `hands` (`one`|`two`), `tuning.json#weapon_swap_s`, shared finite ammo pools (`AMMO_POOLS_MOST = 4`) and unified unlimited representation (`ammo_pool = -1`), fail-closed kit & troop captain/set parity checks, `World` per-agent carry/swap/ammo/draw fields + unified helpers + captain/bearer transitions + `world::digest`, wire (`handshake::VERSION = 25`, 6-bit `STANCE_BITS` placing `SLOT_SHIFT = 3` and `SWAPPING = 1 << 5` above `HALTED = 4`, `AvatarState.ammo_left`/`slot_flags`, 4-bit `uplink::EventKind` + `Swap`, `fight::hear` `Swap` + melee lockout + `Pending.weapon_slot`, ranged-aware `snapshot::held`, `core/net/content.pmr#fit`), save (`header::VERSION = 27`, `core/save/battle.pmr` exact + `Under.EditedContent` pool-key remapping preserving dormant bearer pools, `core/save/host.pmr`), client per-slot render body resolution, and full tests + `astra` review.
Out: `core/battle/forms.pmr` (not on `main` yet; comes from M2 `slice/s-contact-shapes`), ballistic flight and `content/battle/missiles.json` (`s-arrows-fly`), `KIND_MISSILES` replication (`s-arrows-seen`), shipped bows/quivers/archer troops/AI shooting (`s-archer-troops`), ranged orders (`s-archers-commanded`), and player `Draw`/`CancelDraw`/`Loose` + bow controls (`s-avatar-bow`).

## Context & constraints
- Follows `D-YMCWSZVFTLXPM4DD` and `a19c5f4:.work/slice/U-34N6SVUZGX2S3BCQ-s-ranged-design/DESIGN.md` (§1, §4, §6A, §6E, §7A Swap/lockout, §8).
- Owner explicitly authorized starting `slice/s-two-weapons` ahead of M2's remaining sim merges (2026-12-28). Note that `core/battle/forms.pmr` lands later with `s-contact-shapes` (so `of_entry_slot` belongs to `s-arrows-fly` / post-`s-contact-shapes`, while client per-slot body lookup lands here).
- Respect `L-BFHCXQZ3IBDTTAUN` (`world::retune` clears derived state identically to `world::arm`), `L-5AXQQ7XJNBCBYZL5` (dead combat cleanup clears swap/draw state), `L-NUZEWPWU4VYC2KFS` (wire sizing constants in handshake-only leaf modules), `L-WOHG5J7H6X2YY4HE` (save holds only state read before write), and `D-RFKOGXCGXOYMT6HW` / `L-2ZBYVQN5GHBDWV63` (bearer kit & transitions).
- Existing shipped battles must remain behaviorally identical (only `net:hash` / `world::digest` moves if new hashed fields shift the digest; `1t == 4t` parity and all M0–M2 gates must hold).


## Next
All criteria verified and independent `astra` review approved; closing unit and merging to `main`.

## Evidence
- Implementation commits on `s-two-weapons`: `3ab9c774` (core multi-weapon carry, shared ammo pools, swaps, v25/v27 wire/save, client per-slot bodies), `83f7f8cb` (R2 hardening: client `Fighter.reconcile_slot` & `Served.receive`, `WorldRestore`, bearer pickup cleanup, `world::has_ammo` draw check, `Seat.swap_until`), `806c178a` (R3 fixes: single-weapon bearer pickup parity, `Fighter.swap_floor`, `WorldRestore.cancelled_guard` -> `fight::get`), `f50ed4e5` (R4 fix: `Fighter.swapping` includes `pending_swap_id > 0` across all combat inputs).
- Wire bit-width adjustment: `STANCE_BITS = 6` (`SLOT_SHIFT = 3`, `SWAPPING = 1 << 5`) instead of draft `5` because `HALTED = 4` already occupies bit 2 on `main`; confirmed acceptable in `astra` R1–R4 reviews.
- Verification on `f50ed4e5`:
  - `mise run check`: PASS (0 errors/warnings; all unit tests, formatting, `reuse lint`, `dp check`, `shellcheck`).
  - `mise run check:traps`: PASS (353 passed, 0 failed).
  - `mise run smoke`: PASS (302.24s, `smoke-resume` passed).
- Full integration gates on `806c178a` (only `core/net/fighter*.pmr` changed in `f50ed4e5`):
  - `mise run net:hash`: PASS (`1 thread(s) and 4 agree`), with exact bit-for-bit AI commander digest & survivor parity vs `main` (`eff95dfc`) at ticks 900 (`alive 5032`, `ai 0xcdabc692bb0c4bdd`), 1800 (`alive 4999`, `ai 0x2908486cd66b2207`), and 3600 (`alive 3477`, `ai 0x9b34fba64ea0ecc`).
  - `mise run save:resume`: PASS (all 4 runs 300/300 ticks, byte-identical final saves).
  - `mise run net:udp`: PASS (15.63s).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) review: R1 (`CHANGES_REQUESTED`, 5 `[MAJOR]`) -> R2 (`CHANGES_REQUESTED`, 3 `[MAJOR]`) -> R3 (`CHANGES_REQUESTED`, 1 `[MAJOR]`) -> R4 `APPROVE` (0 blocking or major findings): `gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.s-two-weapons-review.01MAYADR968EDS6HP7HGQVN1JW.21.md`.

## Harvest
- [x] learning: Fighter swap lockout holds until host confirmation and floors post-swap stamps at completion -> L-WE6NFFAOSFDDHKMI
- [x] learning: Edited-content slot resets propagate guard cancellation into fight::Judge without erasing pre-restore history -> L-XOZ2WHIH3YQBWF4C
