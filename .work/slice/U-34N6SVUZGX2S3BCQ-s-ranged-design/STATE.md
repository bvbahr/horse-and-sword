---
phase: execute
parent: U-RUBOIRVSAQVTOEIF
owner:
  - BR
  - agy
created: 2026-12-27
success_criteria:
  - DESIGN.md specifies general ballistic flight, hit geometry for both remaining contact branches (shared contact shapes or missile-only shapes; shields at rest included), tick placement and determinism, snapshot/wire state and bounded landed-missile display, player lag rule, multi-weapon carry, content schemas (long bow, steppe recurve bow, missiles, quivers), and archery/throwing skills integration
  - Throwaway volley+melee probe runs on deb19 on 1, 2, and 4 threads (serving included) on top of contact-hits-cost (8846739) and reports per-phase costs and headroom against the 8 ms sim gate and 3 Mbit/s wire budget, with pre-stated disproving bounds
  - Independent review by astra (agent-herder) passes with all findings resolved, and structural design decisions are recorded in .work/decisions/
---

# slice/s-ranged-design

## Purpose
Design general ballistic missiles and archers before any permanent code: flight physics, hit geometry (shared contact shapes or arrow-only shapes), tick placement, wire state, player lag rule, two-weapon carry, and archery/throwing skills integration, backed by a throwaway volley+melee probe on deb19

## Scope
In: architectural and data design (`DESIGN.md`) for general content-driven ballistics, multi-weapon carry, hit geometry (both remaining branches under `unless-contact=arrows-touch`: shared contact shapes if 26b-contact is yes, or missile-only contact shapes if no), tick placement and 1t==4t determinism, snapshot/wire state and bounded landed-missile display, player lag rule, content schemas (missile kinds, long bow, steppe recurve bow, quivers, `brains.json` ranged section), and `archery`/`throwing` skills integration; a throwaway volley+melee perf and wire probe on `deb19` (1, 2, 4 threads, serving included) built on `contact-hits-cost` (`8846739`); independent review by `astra`; structural decisions recorded in `.work/decisions/`.
Out: permanent simulation, net, save, or render code (waits for M2's sim slices to merge and 26b-contact to be answered); art/look and aiming-feel tuning; mounted archer implementation (design keeps the door open).

## Context & constraints
- Owner answers from drive-calls/2026-12-27a-archers/archers.answers.jsonl: bows first (suggested: long bow and steppe recurve bow), `unless-contact=arrows-touch` (shields at rest included even without melee contact hits), `player-bows=in-cut`, `quiver=limited` (content-driven), `friendly-fire=hits-anyone-careful`, `ordered-into-melee=order-overrides`, `mounted-archers=later`, and integrate `archery` (then `throwing`) skills.
- Performance baseline: `contact-hits-cost` (`8846739`) is 6.78 ms p99 on 1t, 3.80 ms on 2t, 2.48 ms on 4t on `deb19` against the 8 ms sim gate (D-BL4EQ7G7ZG3F3M3I); wire budget is 3 Mbit/s per player at 20 Hz snapshots (D-HIF5COZLUTITDA4D).
- Code is logic, content is moddable (PILLARS.md, D-IXVTAKKSGLMVXCRF); prose holds only why; every structural trade-off goes in `.work/decisions/`.
- The volley probe will be run again on M2's merged code before `s-arrows-fly` starts.


## Next
Complete Round-4 independent review with `astra` (`has-ranged`) verifying the two Round-3 save/epoch fixes (`saved_tick_hz` in `Under.EditedContent` and confirmed `KIND_MISSILES` epoch-reset delivery + modular epoch advance); once approved, record the 5 structural design decisions in `.work/decisions/`, finalize, and close `slice/s-ranged-design`.

## Evidence
- Owner scope calls applied: `drive-calls/2026-12-27a-archers/archers.answers.jsonl` (9/9 answered, pushed `4f33234`); `drive-calls/2026-12-26b-contact/contact.answers.jsonl` (`touch=yes`, `inside=counts`, `clash=any`, `comrades=stop`) reflected in design & probe without modifying `task/contact-hits-trial`'s sheet.
- `DESIGN.md` specifies general ballistic flight with canonical quantized launch state and fail-closed stability/wire bounds, swept contact geometry for both branches (exposing shared `contact::meets_segment`; shields at rest included; non-stopping shield & explicit `has_exit` ground/field-exit clipping), generation-checked CAS variable-length `Runner.share_out` & complete `world::digest`, multi-weapon carry with unified `ammo_pool = -1` unlimited / shared finite ammo pools and retained `world::arm` captain/bearer transitions, weapon-driven ranged AI (`brains.json#ranged`) + Model C `archery`/`throwing` skills, ranged-aware `snapshot::held` decode + `1,033 B <= 1,200 B` uplink proof with configurable `datagram_bytes` fit check + `(rev_epoch, published_rev)` 16-slot `KIND_MISSILES` with duplicate-ack convergence, unknown-slot resync, and confirmed modular epoch-reset delivery (even with 0 airborne missiles) under a shared per-seat `<= 3.000 Mbit/s` scheduler, authoritative player bow `Draw`/`Loose` lifecycle with `Launched` `missile_id` prediction reconciliation & exact `rewind::History` collision stands, and physics-safe (`tick_hz`/`gravity`/`drag_k`) `Under.EditedContent` save remapping.
- Strictly quiet `deb19.lan` throwaway probe on `contact-hits-cost` (`8846739`), `load_before <= 0.30` before every single block (all 18 blocks × 5 repeats + 2 oracles; `deb19-volley-probe-quiet.log`; independently verified PASS by `astra` in Round 2):
  - Adopted `26b-contact` (`inside=counts, clash=any`) Branch A: headless p99 **`5.660 / 3.281 / 2.289 ms`** (1t/2t/4t), served 8 seats p99 **`5.869 / 3.596 / 2.762 ms`** (1t/2t/4t), peak active-seat upload **`2.545 Mbit/s`** (missiles `0.381`), `max_dgram=1200 B`, unreachable `0 B`, `1t==2t==4t` digests `0x983e6621fb209c4d` (headless) / `0x57532cbbe39928a5` (served), brute-force oracle **`12,693 checked, 0 mismatches`**, `shield_stops=588 (at_rest=360)`, `body_hits=3,700`.
  - Baseline `consistent` (`8846739`) Branch A: headless p99 **`6.348 / 3.626 / 2.468 ms`**, served p99 **`6.786 / 4.084 / 2.958 ms`**, peak upload **`2.593 Mbit/s`**, brute-force oracle **`12,705 checked, 0 mismatches`**.
  - Branch B (missile-only): headless p99 **`3.280 / 2.060 / 1.488 ms`**, served p99 **`3.647 / 2.427 / 1.845 ms`**, peak upload **`2.344 Mbit/s`**.
  - Measurement limits explicitly logged as mandatory M3 slice gates: M2 merge baseline re-probe, delayed-worker CAS runner & atomic-ordering test, mounted-target oracle (`horse_hits=0` in probe), 16-slot shared-scheduler burst/reconnect/5%-loss/empty-rollback/epoch-rollover test, AI FF hold-off & override binding/expiry tests, and player bow rewind microbench.
- Independent review (`astra`, `openai-codex/gpt-6.3-astra` via `agent-herder`):
  - Round 1: `REVISE` (9 blocking + 7 non-blocking findings).
  - Round 2: `REVISE` — quiet benchmark, runner CAS, historical stand reconstruction, and snapshot/uplink math verified PASS; 6 protocol/state-transition findings + 6 non-blocking caveats raised.
  - Round 3: `REVISE` — all Round-2 protocol, scheduler, `Launched.missile_id`, `has_exit`, ammo/bearer, and non-blocking items verified resolved; 2 remaining save/epoch edge cases raised (`saved_tick_hz` in `Under.EditedContent`, guaranteed empty-world epoch-reset delivery + modular epoch advance). Round-4 revisions applied in `DESIGN.md`; Round-4 verdict pending.

## Harvest
- [ ] decision: weapon-driven ranged AI with optional brains.json#ranged replacing D-PQKRP7TP742ZRI5A future BrainStyle consequence
- [ ] decision: general content-driven ballistic missiles and shared posed contact geometry (shields at rest included)
- [ ] decision: publication-revisioned atomic missile snapshot blocks under a shared per-seat bandwidth scheduler and bounded visual-only landed display
- [ ] decision: authoritative player bow lifecycle with exact historical stand rewind to release tick followed by live host flight
- [ ] decision: multi-weapon carry with shared ammo pools, retained captain/bearer transitions, and Model C archery/throwing person-only skill integration
