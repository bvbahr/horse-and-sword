---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-23
success_criteria:
  - Layer 3 Tactical Commander coordinates synchronized order-preserving line advances, footprint-safe multi-leg cavalry envelopment (ClearWing -> PassWing -> FlankStrike), flank screening, and distressed-ally reserve reinforcement (including co-op players) using only save-safe persisted world state and content/battle/ai.json values
  - Layer 3 -> Layer 2 targeting seam (orders::Aim.Engage { target } + persisted assigned_enemy) respects physical blocking contact > assigned_enemy > hysteretic nearest, and players can issue targeted Engage orders over wire v16 (zero extra bytes) via client controls (G key, banner/unit pick, crimson tracking marker)
  - Room seat handoff clears stale AI task plans on ownership change without clobbering last orders, and atomic Save v15 (including ai::put/get/digest and EditedContent reconciliation) passes save:resume and 1t==4t determinism
  - All static checks, smoke tests, battle/net benchmarks (including dedicated tactical_flank showcase scenario), and matched before/after visual verification on dert pass within budgets
---

# slice/s-tactical-brain

## Purpose
Replace the M1 placeholder tactical AI (`core/battle/ai.pmr`) with a save-safe, content-driven Layer 3 Tactical / Side Commander Brain (coordinated order-preserving line advances, footprint-safe multi-leg cavalry envelopment, flank screening, and distressed-ally reserve reinforcement including co-op players), build the Layer 3 → Layer 2 target-directed `Engage` seam with physical blocking contact precedence, and expose player targeted `Engage` orders on the wire (v16) and client controls.

## Scope
In:
- Shared pure OBB geometry (`core/battle/geometry.pmr`) used by Layer 2 (`company.pmr`) and Layer 3 (`ai.pmr`).
- Layer 3 → Layer 2 targeting seam (`orders::Aim.Engage { target: int }`, `orders::ANY_ENEMY`, `world::Formation.assigned_enemy`, Layer 2 precedence: physical blocking front contact > valid live `assigned_enemy` > hysteretic nearest).
- Expanded `content/battle/ai.json` (`assail`, `stand`, `envelop`) with zero hardcoded magic numbers in `ai.pmr` and fail-closed validation in `core/battle/content.pmr`.
- Complete 6-phase deterministic Layer 3 Tactical Commander in `core/battle/ai.pmr` (save-safe `build_tactical_snaps`, `body_box` vs `target_box`, bounded `BattleFrame`, pure distress, global `ScreenFlank`/`ReserveReinforce`/`commit_loss`/`FlankStage(ClearWing -> PassWing) -> FlankStrike`/`AdvanceLine`/`HoldLine`, wheel-aware stall detection, anchor-coordinate `March` arrival and `give` deadband bypasses).
- Player `Engage` on wire (`uplink::OrderKind.Engage`, `handshake::VERSION` `15 -> 16`, zero extra bytes per order) and client controls (`G` key in `controls.json`/`card.json`, 3D enemy banner/unit pick with nearest fallback, crimson tracking flag marker in `marks.json`/`marks.pmr`/`served.pmr`).
- Immediate room seat handoff (`ai::on_seat_handoff` on actual `take_seat`/`free_seat` ownership change) and atomic Save v15 (`core/save/header.pmr`, `battle.pmr`, `host.pmr`, `ai::put/get/digest`, `EditedContent` reconciliation, `bench/save-resume` `ai::digest`).
- Dedicated `tactical_flank.json` showcase scenario (`480 x 440 m`, 128 m open flank corridors), comprehensive pure/save/host tests, benchmarks, and matched before/after visual evidence on dert.

Out:
- Individual soldier brain changes (`melee.pmr`/`melee.json` — orthogonal to `slice/s-four-aims`).
- Absent player avatar steering (`B-WDA3IJZQTZNOHIOK` second half).
- Multi-phase cavalry withdraw/reform charge cycle (`B-3G3MYWJ3FFC35SHS`) and morale/routing (`B-BSRBWJG3QEZKZD6I`) — hooks kept clean.

## Context & constraints
- Owner sign-off (2026-12-23): Q1:A, Q2:A, Q3:A, Q4:A, Q5:B, Q6:A; reviewed by `openai-codex/gpt-6.3-astra` (`medium`) at `gpc21:/opt/coding/share/horse-and-sword/tactical-brain/plan.md`.
- Keep changes completely orthogonal to `slice/s-four-aims` (`melee.json`/`melee.pmr`).
- Save v15 and handshake v16 introduced atomically (rebased onto `main` `b800275`); `ai::decide` reads only persisted world fields (`L-WOHG5J7H6X2YY4HE`) and uses `core/battle/trig` (`L-2WBD3TEPZOA4AU25`).
- All budgets in `PILLARS.md` hold (`<= 8.0 ms` sim p99 at 5k, `<= 3.0 Mbit/s` per player, `<= 1,200 B` datagram, `<= 250 ms` order delay, `0` lockstep desyncs, `1t == 4t`, `save:resume` bit-identical).

## Next
Review and merge the GitHub PR (`tactical-brain` → `main`), then finalize `slice/s-tactical-brain` (`U-EBKB7IFKA4A3N4F7`) and harvest the recorded backlog items and learnings.

## Evidence
- **Post-rebase verification at `6e6dbba` (rebased onto `origin/main` `b800275`, Wire v16, Save v15)**:
  - `mise run check` (`gpc21`): **135** core + **90** client + **1** dev + **1** trials = **227** tests passed, 0 warnings, `pomar fmt`, `reuse`, `dp check` green.
  - `mise run smoke` (`gpc21`): all 7 render gates (including stationary `strike_apart`), live server join, and `smoke-resume` key rejoin green (`262.87 s`).
  - `mise run net:hash` (`deb15.lan`, `Intel Core i7-4790`, load `0.00`, `eight`, 3,600 ticks): `1t == 4t` exact `0xef41961f4ac49578` (`alive 3871`, `8` take-overs, `2` given up).
  - `mise run save:resume` (`deb15.lan`, tick `2415 → 2715`): `300/300` ticks match (`0x1fb9fa7f9bfd2f10`, `7.6 ms` save / `6.6 ms` read); `room-1.save == room-4.save` bit-identical (`sha256: 4b1f86b24d1e357d17116e1e48ecb3642ab116d4787cb8fafa32be3693ad8186`).
  - `mise run bench:battle` (`deb15.lan`, vs `<= 8.0 ms` p99 gate):
    - `crush` 1t/4t: **`3.697` / `1.219 ms`** (`0x30d119966c697a80`).
    - `bench` 1t/4t: **`1.605` / `0.798 ms`** (`0x269077928bd8e285`).
    - `coop` 1t/4t: **`1.501` / `0.792 ms`**, `command` p99 **`0.061` / `0.061 ms`** (`0x141b1ffc76005080`); 3,600-tick workload `16/20` contact, scatter `0.9%`, lag `0.03 m`.
    - hosted `coop` (8 seats): **`2.239 ms`** (`0x7a6b2dbb16d0e498`).
  - `bench-battle` `tactical_flank` (`deb15.lan`, 1t/4t, 1,800 ticks + 3,600 workload): **`0.785` / `0.452 ms`**, `command` p99 **`0.034` / `0.035 ms`** (`0xa163f71b44462a10`); workload p99 **`0.917 ms`**, `13/14` contact, scatter `5.3%`, lag `0.13 m`.
  - `bench-battle` `stress128` (`deb15.lan`, 128 formations, 5,120 agents): tick p99 **`2.827 ms`**, `command` p99 **`0.598 ms`** (worst `0.627 ms`).
  - `mise run bench:net` (`deb15.lan`, `eight`, 40 s): `snapshot` mean **`0.463 Mbit/s`**, worst second `0.774 Mbit/s` (vs `3.0`), host cost p99 `3.020 ms`, orders `108/108` p99 `239.0 ms` (`1` late at `274 ms` under simulated 1% loss/jitter), `0` decode diffs, `0` snaps; `lockstep` `0.038 Mbit/s`, host cost p99 `0.146 ms`, orders `108/108` p99 `239.0 ms` (`0` late), `0` stalls, **`0` desyncs** across `273` digests.
- **Independent `claude-opus-5-6` (`xhigh`) reviews & dert artifacts**:
  - Evidence & matched before/after visuals: `http://10.11.1.21:8766/_/s/unsoe2cjzm` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/evidence.md`)
  - Approved plan: `http://10.11.1.21:8766/_/s/dbpm5teovx` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/plan.md`)
  - Opus `xhigh` review round 1: `http://10.11.1.21:8766/_/s/26oc37jfto` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/opus-xhigh-review.md`)
  - Opus `xhigh` follow-up review round 2: `http://10.11.1.21:8766/_/s/oeztgx4bwm` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/opus-xhigh-rereview-1.md`)
  - Opus `xhigh` final verification review round 3 (**Verdict: Approve** — 0 Blockers, 0 Majors, 1 backlog Minor): `http://10.11.1.21:8766/_/s/kkvrwf2omh` (`gpc21:/opt/coding/share/horse-and-sword/tactical-brain/opus-xhigh-rereview-2.md`)

## Harvest
- [ ] backlog: Update `B-WDA3IJZQTZNOHIOK` at finalize to note player `Engage` orders are shipped in `slice/s-tactical-brain`; only absent player avatar steering remains open.
- [ ] backlog: Follow-up tactical AI polish from Opus `xhigh` round-3 review (`opus-xhigh-rereview-2.md`): add a mirrored rear `ScreenFlank` bypass leg with explicit finished-sideways latch when a stationary threat parks behind an open wing (Minor 1), move remaining `stall_timeout_ticks / 2` and `2.0 * reinforce_gap_m` ratios to `content/battle/ai.json`, tighten `flank_plan_slack_m + flank_reval_relax_m >= arrive_tol_m` and cadence-aware `line_sync_horizon_m` loader checks, restore progress anchor on flank stall carry-over, and refresh stale `ai_test.pmr:601-618` fixture values/comment.
- [ ] learning: Match `line_sync_lead_m` to actual inter-unit speed drift over scenario approach distances (a `16 m` threshold never fired on `coop`'s `11 m` drift; `6 m` with a content-driven `line_sync_horizon_m` keeps lines dressed at `~2.2 m` without waypoint braking).
- [ ] learning: Route screening/flank intercept orders through `geometry::segment_clears_box` against friendly wing infantry using a two-stage lateral-then-forward outer-lane bypass with hysteresis and `footprint_fits_on_field` checks so defending cavalry swings outside its wing without cutting across friendly ranks or parking at the map border.
