---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-25
success_criteria:
  - Content-driven per-troop combat brains (content/battle/brains.json, referenced by units.json, fail-closed validated) drive distinct, observable fighting behavior across rabble, levy spear, retainer sword, household guard, bare duelist, and shock cavalry with zero hardcoded unit IDs and zero magic damage/health/speed tier multipliers (D-KFSHJL3IKMMU7E5P).
  - A pure, deterministic skill-modulation seam (brain::SkillMod) mediates tactical judgment probabilities and guard timings with neutral defaults so person-owned Model C proficiency (slice/actor-skills) plugs in without restructuring sim.pmr or brains.json.
  - 'Player and AI combat rules are reconciled on shared mechanics: AI cocking/feinting uses w.cocked, stance_share, release-time cooldown, and reads_change; AI foot turning uses bounded foot_turn_deg_s instead of 1-tick 180-degree snaps; and mounted riders (player avatars and AI horsemen alike) keep driving through lance wind-up under mounted_swing_drive_share with matching client prediction and rewind landing projection.'
  - Mounted cavalry (ShockCavalry) executes a readable charge-pass-breakoff-wheel cycle with closing-speed wind-up lead and pinned-melee fallback while remaining obedient to Formation Hold/March orders and Layer 3 flanking manoeuvres.
  - Determinism (1t == 4t bit-identical net-hash and Save v20 save-resume across crush_1k, coop, four_tiers, tactical_flank, spar), mise run check (0 warnings), zero snapshot wire bloat, 5,000-agent deb15.lan performance within gates, and mise run bench:trials before/after ratios are all measured and verified.
---

# slice/s-soldier-brains

## Purpose
Build Layer 1 (Individual Combat Soldier Brains) so every soldier fights according to its troop's role, weapon class, fighting discipline, and mounted/unmounted kit under shared player-AI combat rules — replacing the single uniform melee rule shared by all troops today.

## Scope
In:
- Content-driven `content/battle/brains.json` profiles bound by troop in `units.json`, removing duplicated AI-only judgment keys from `melee.json` so `melee.json` owns shared physical combat rules and `brains.json` owns AI fighting brains.
- Extensible brain style enum (`RabbleMob`, `SpearLine`, `SwordShield`, `BareFighter`, `ShockCavalry`) with a clean future extension seam for `Skirmisher` and `Archer` once ranged weapons exist (no dead ranged code).
- Per-brain tactical judgment (`read_chance`, `read_change_chance`, `see_chance`, `guard_hold_ms`, `guard_commit_ms`), weapon-aware weighted strike selection, proactive ready-guard policy, and post-block riposte initiative — all routed through a neutral `brain::SkillMod` integration hook for `slice/actor-skills`.
- AI cocking & feinting using the exact player `w.cocked` + `stance_share` + `max(wind_up - held, release)` + release-cooldown + `reads_change` pipeline, visible on clients with zero snapshot wire changes (plus `state.cocked` in AI `lock_combat`).
- Race-free threat-aware target selection (active attacker, front-arc, and spear anti-cavalry priority) and bounded on-foot turn rate (`foot_turn_deg_s` with optional stance-turn scaling).
- Mounted `ShockCavalry` charge-pass-breakoff-wheel cycle (strictly inside Layer 2 Formation `eff_leash` envelope) plus shared player/AI `mounted_swing_drive_share` wind-up parity (host `sim.pmr`, `fight.pmr` moving-release projection, `client/served.pmr`, `client/avatar.pmr`). No speed-based charge damage multiplier in this slice (movement-first per owner call).
- Compact persisted per-agent brain state (Save v20), fail-closed validation, deterministic `1t == 4t` tests, `deb15.lan` 5k perf gates, `bench:trials` report, and dert visual evidence.

Out:
- Person-owned skills, XP, familiarity, or proficiency storage/math (owned by `slice/actor-skills`, `U-2HTHZVYAUZKES26M` and `soldier-record`, `U-B4RIGQINFMGKONCQ`).
- Infantry melee spacing / arm's-length standoff tuning (owned by `slice/s-arms-length`, `U-YSXROH2DZUKYP4PQ`).
- Ranged weapons, projectiles, ammunition, or active `Skirmisher`/`Archer` execution (no ranged weapon system exists yet).
- Formation-level (`company.pmr`) or army-commander Slice 2 (`B-553ORL46FD3FI3UG`) changes beyond existing Formation -> Soldier directives.
- Magic per-tier damage, health, armour, speed, or cooldown multipliers (forbidden by `D-KFSHJL3IKMMU7E5P`).

## Context & constraints
- `D-KFSHJL3IKMMU7E5P`: Troop tier describes kit and role, never hidden damage/HP/speed multipliers. Personal skill belongs to the person (`slice/actor-skills`, Model C).
- `D-BO75YJHZJRGPGLYU`: Serial wind-up reading at swing start (`read_wind_ups` / `defend_thrown`) is preserved; this slice fulfils its explicit deferral to move `read_chance`, `read_change_chance`, `see_chance`, `guard_hold_ms`, and `guard_commit_ms` into per-troop brains.
- `D-JFDQ6A6CB3YQXBCW`: Target-locked AI wind-up telegraphing (`falls_on`) stays intact.
- `L-E7Y7MYDA5E6ECSCN`: `sim::steer` executes in parallel across arbitrary worker slices (`1t == 4t` bit-identical); cross-agent reads during `steer` must touch only immutable start-of-tick state, and guard/threat mutations commit serially in `sim::resolve`.
- `L-WOHG5J7H6X2YY4HE`: Save v20 persists only state read by the next tick; transient steer intents and derived fields are never saved.
- `L-5CV3Z6RFD5GP4DI7`: Brain changes move balance trial ratios; `mise run bench:trials` must be measured on `deb15.lan` and reported transparently before/after.
- Terminology: all new code, comments, and docs use `Formation` (never introducing new `company`/`doctrine` terms).
- Sibling slices `slice/actor-skills` and `slice/s-arms-length` are active on separate branches; keep interfaces cleanly decoupled.

### Origin
Promoted from backlog: B-BRJRCT7LUADWGP3N Troop brains: fighting behaviour per kind of troop

### Why
After Layers 4, 3, and 2 (army operational planning, tactical execution, and fluid formations), every individual soldier on the field — rabble, levy spearman, retainer swordsman, household guard, bare fighter, and mounted lancer — still executes the exact same uniform melee loop, snaps 180 degrees in a single tick on foot, never feints or raises a ready guard, and brakes to a dead halt on horseback to poke like infantry.

### Done-when
- All five `success_criteria` above verified by tests, `deb15.lan` measurements, and owner review of feel/balance calls.

### Notes
The owner (drive-calls/2026-12-21a-chop-thrust, on soldiers' guards): "look into different brains for different types of troops at some point". Today every soldier fights by one rule with the same dice (see_chance, read_chance). Relates to B-LAUSP74POXC4JWN3 (attributes and skills) and B-DWOTJ6AUMZ7TTODA (phalanx shield wall).
- From t-guard-feel: guard_hold_ms is one value for all troops; a hold per kind of troop belongs with the brains. The owner judges the 2° deadzone and the 1.2 s hold in the s-chop-thrust playtest.
- 2026-12-23, the owner: a rabble and a retainer should be differently good at blocking, on the brain level; skills come first (B-LAUSP74POXC4JWN3).
- 2026-12-24/25, the owner queued Layer 1 right after fluid formations, asking for differentiation across veterancy seam, unit type (melee inf, melee cav, future skirmisher/archer seam), troop tier (professional vs levy), and weapon/attack type, plus player-AI constraint parity and a mounted cavalry charge cycle.

## Next
Merged via PR #12 (`a63ef5b`); harvested durable records and ready to close `slice/s-soldier-brains`.

## Evidence
- PR #12 (`https://github.com/bvbahr/horse-and-sword/pull/12`) merged to `main` at `a63ef5b`.
- Design & plan drafted and revised after read-only Astra 6.3 (`high`) review (`design-review-astra.md` archived on the dert shelf): all 6 Critical, 9 High, and Medium findings addressed.
- Owner answered all 6 design calls on `soldier-brains/soldier-brains-design.ask.json` (all 6 `(a)` recommended options confirmed: `constrained-hybrid`, `movement-first`, `bounded-foot-turn`, `full-shared-feints`, `brains-only`, `strict-formation-envelope`); sheet marked `applied`.
- Implementation complete across Steps 1–5 (`bd54d5c`, `d9a0b4a`, `a42e2df`, `139ade4`, `26419ca`) and hardened across Astra 6.3 (`high`) code reviews #1–#4 (`c02d45f`, `62bb2fb`, `7e2b171`, `0bf4f02`, plus Review #4 `N3` fix; reviews archived on the dert shelf: `http://10.11.1.21:8766/_/s/y6vpc3vfq5`, `http://10.11.1.21:8766/_/s/43mv4nyukh`, `http://10.11.1.21:8766/_/s/zn4wxc6teh`, `http://10.11.1.21:8766/_/s/vbtydqb7lj`).
- Verification complete (`http://10.11.1.21:8766/_/s/r2b436iy4f` + `soldier-brains/shots/` on the dert shelf):
  - `mise run check` green (**369 tests passed**, 0 failed: `217 core`, `145 client`, `2 dev`, `5 bench`; **0 warnings**, `dp check` ok, `reuse lint` ok); `mise run check:traps` **217/217 passed**.
  - Determinism: `net-hash` (`eight` 3600t `0x388552d6180b4db5`, `five` 1800t `0x227a6f6d70b8d5b3`, `melee` 1200t `0x8ca0fe68edce4d25`) `1t == 4t` bit-identical; full-length `1t == 4t` `world::digest` parity verified on `crush`, `crush_1k`, `coop`, `four_tiers`, `tactical_flank`, `spar`, `spar_bare`; `save:resume` `300/300` ticks and tick-2,715 bytes (`3,376,512 B`) identical at 1t and 4t; mid-battle Save v20 tests covering mid-cock, mid-charge/breakoff, `ChargePhase` code compatibility (`Melee=3`, `Wheel=4`), `EditedContent` cancellation provenance, fail-closed `Pending`/`SwingWindow` cross-validation, and rapid-handover pending-queue eviction (`N3`).
  - Quiet-host `deb15.lan` gates vs `main` (`6f8b5d0`, measured at `7e2b171`; subsequent Review #3/#4 fixes leave shipped scenario AI/alive outcomes bit-for-bit unchanged): `battle-crush-1t` p99 `4.336 ms` (main `3.706`, gate `<= 8.0`), `battle-crush-4t` p99 `1.493 ms` (main `1.410`, gate `<= 8.0`), `battle-coop-1t` p99 `2.187 ms` (main `1.850`), `battle-coop-4t` p99 `1.090 ms` (main `0.960`), `battle-coop-paced-1t` p99 `2.925 ms` (main `2.795`, gate `<= 8.0`), peak RSS `+444 KiB` (`crush`) / `+0 KiB` (`coop`), Save v20 `+70.9 KiB` (`+2.14%`), snapshot upload `0.444 Mbit/s` mean / `0.764` worst 1s (`eight`, budget `3.0`, 0 new wire fields; `orders:` matches `main` baseline), aimed melee latency `0` over `33 ms` own / `0` over `200 ms` defence.
  - Quiet-host `deb15.lan` `bench-trials` vs `main`: `retainers-levies` `181 -> 176`, `levies-rabble` `144 (7/8) -> 147 (8/8)`, `guards-retainers` `139 -> 139`, `without-shield` `1.01/0.91 -> 0.91/0.94` (flagged transparently for owner balance review per `L-5CV3Z6RFD5GP4DI7`, not retuned unilaterally), `pace-four-tiers` `68s (11.6% stopped) -> 71s (15.8% stopped)`, `pace-coop` `95s (10.7% stopped) -> 101s (15.9% stopped)`.
  - Visual evidence captured across `four_tiers`, `tactical_flank`, `spar`, and `spar_bare` and published on the dert shelf (`http://10.11.1.21:8766/_/s/r2b436iy4f`).

## Harvest
- [x] decision: `D-PQKRP7TP742ZRI5A` Individual combat brains live in `brains.json` under shared player-AI combat rules.
- [x] learning: `L-H5BXNV5745ZCP2GS` Save v20 restores need explicit cock cancellation provenance and scoped rapid-handover pending checks.
- [x] backlog: couched-lance speed damage (`B-3G3MYWJ3FFC35SHS`) and ranged weapons/troops (`B-SBNZEFSBKX2VOGZY`) are already tracked in the backlog.
