---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-23
success_criteria:
  - 'B-MEKQ62E4D6LOJY55 cleanup complete: mirrored rear ScreenFlank bypass with completed-sideways latch, content-driven stall/reinforce factors, tighter loader checks, and flank stall anchor carry-over'
  - 'Content schema in ai.json separates shared execution tuning, melee::taken-grounded assessment parameters, three operational plan families (envelopment, defensive_counter, direct_assault), and personas (three adaptive: cautious_castellan, calculating_marshal, audacious_warlord; plus fixed stand/assail/envelop), validated fail-closed across all resolved combinations'
  - Composition assessment separates geometric weighting, casualty headcount, melee::taken-calibrated combat strength, and AI-commandable resources, using optional troop tactical affinities and derived physical eligibility without hardcoded unit IDs
  - Same adaptive persona selects different feasible plans for materially different army compositions or flank geometry, and different personas execute visibly distinct battles from identical armies, with coherent degradation on manoeuvre failure
  - Save v17 persists full SidePlan and per-formation Assignment state with fail-closed validation, EditedContent reconciliation, co-op seat handoff invariants, and bounded support for player-owned formations
  - mise run check and smoke pass on gpc21; deb15.lan net:hash (world + AI digest), save:resume, bench:trials calibration, bench:battle (with separate review-tick latency and 128-formation stress), and bench:net hold within gates; visual and diagnostic evidence published on dert
---

# slice/s-army-commander

## Purpose
Add a composition-aware, persona-driven whole-army planning and execution brain above the Layer 3 tactical executor, plus `B-MEKQ62E4D6LOJY55` executor polish.

## Scope
In:
- `B-MEKQ62E4D6LOJY55` tactical executor cleanup in `core/battle/ai.pmr`, `core/battle/content.pmr`, `core/battle/ai_test.pmr`.
- Unified `ai.json` schema (`execution`, `assessment`, `plans`, `personas`) migrated across `content/battle/ai.json` and `core/net/testdata/{battle,sideways}/ai.json`.
- Optional troop-level tactical affinity (`neutral`, `anvil`, `shock`, `mobile`) on `Troop` in `content/battle/units.json` and `core/battle/content.pmr`.
- New modules `core/battle/ai_assess.pmr` (composition & strength assessment) and `core/battle/ai_plan.pmr` (whole-army planner, 3 operational plan families, 3 phases, `PlanIntent` contract).
- Tactical executor integration in `core/battle/ai.pmr`, Save v17 (`core/save/header.pmr`, `ai::put`/`ai::get`/`ai::digest`), co-op seat handoff and bounded player-support invariants.
- Verification enhancements (`bench/battle/main.pmr` review-tick latency, `bench/net-hash/main.pmr` AI digest check) and showcase scenarios for persona & composition contrast.

Out:
- Pre-battle deployment / auto-placement before tick 0 (deferred).
- Dynamic mid-battle reserve cohort creation / reassignment (Slice 1 keeps authored reserve membership and makes commitment timing & employment dynamic; frozen initial dynamic reserve cohort deferred).
- Full Refused-Flank repositioning, massed Center-Breakthrough echelon passage, order vocabulary expansion (`March`/`Hold`/`Engage` unchanged), generic competence noise, and seeded non-argmax plan variety (all deferred per Astra 6.3 high review).
- Mechanical rename of existing `core/battle/company.pmr` / `content/battle/companies.json` (tracked in its own backlog item to avoid churning ~25 files across in-flight `m2-readable-melee` slices; all new code/docs/schema use `Formation`).

## Context & constraints
- Reviewed by `openai-codex/gpt-6.3-astra` at `high` (`http://10.11.1.21:8766/_/s/6gxtbsjyby`); owner approved Astra's tightened Slice 1 scope and `Formation` terminology on 2026-12-23.
- Base commit `07042bd` on `main` already bumped `core/save/header.pmr` to Save `VERSION = 16` (`s-four-aims`); this slice bumps to Save `VERSION = 17`.
- `D-4V36OLH2HLC3LFL4` (same `orders::Order` channel as players), `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms, zero hardcoded unit IDs), `D-Y2CTB5SOQUWWXMAL` (host-authoritative deterministic save/resume), `D-SPIGKMVSQSTISJ23` (non-linear `melee::taken` armour subtraction).
- `bench/trials` uses `coop` (`stand` vs `assail`); fixed-policy personas preserve troop-worth calibration integrity and `strike_apart` stationary smoke behavior.
- Quiet performance & determinism measurements run on `ssh deb15.lan`; `mise run smoke` and `mise run check` run on `gpc21`.

## Next
Ready for owner PR review and merge (finalize `slice/s-army-commander` after PR merge). Explicit owner review items on the PR:
- Confirm pre-existing `bench-net` snapshot order-budget baseline disposition (tracked under `B-WT7L56LVAGSPQOME`, `needs: owner`, reopening `D-HIF5COZLUTITDA4D`, same failure classes reproduced on untouched `origin/main` `07042bd` on `deb15`).
- Confirm S4 reserve-commitment semantics: `commit_loss` commits reserves defensively without forcing `BattlePhase.Release` counter-attack (documented in `DESIGN.md`).

## Evidence
- Commits on `army-commander`: `b88f43e` (slice init), `326904d` (`B-MEKQ62E4D6LOJY55` executor polish), `9b0c484` (unified `ai.json` + `TroopAffinity`), `90cabe8` (`ai_assess.pmr` + `ai_plan.pmr`), `ca500e4` (Layer 4 integration + Save v17), `3e7c669` (`army_personas` & `army_asymmetric` showcase scenarios), `93ebbbd` (Round 1 Astra fix pass `M1–M9`, `S1–S7`, `N1–N2`), `4ac2f12` (Round 2 Astra fix pass `F1–F9`, `N1`, `N2`, `S7`), `549fe7c` (R2 evidence), `c2501bc` (Round 3 Astra fix pass `R3.1–R3.8` + F1 60-tick continuation), `abf6bbf` (owner-requested follow-up backlog `B-O67ENFMRSE4R4ODY`), `5cf0626` (R3 evidence), `bd1af46` (Round 4 Astra fix pass `R4.1–R4.3` + 5 nits), `9935665` (R4 evidence), `43d30d4` (`bench/battle/main.pmr` label fix `ai_digest` -> `ai` for `.github/scripts/record-sim-digests.sh` greedy `sed`), `f0d8ab9` (Round 5 Astra fix pass `R5.1`, `R5.2`, and all 4 nits), `24d9f7d` (queued owner drop as backlog `B-LYGJ6CQ735NQJDZE`), `73bbfcb` (R5 evidence), `bc30a4b` (Round 6 `R6.1`–`R6.2` `FlankStage` reconciliation stall-precedence fix + regressions; no R7 per owner direction).
- Reviews & design records on dert:
  - Proposal: `http://10.11.1.21:8766/_/s/4am6ow63hw`
  - Architectural review (`openai-codex/gpt-6.3-astra`, `high`): `http://10.11.1.21:8766/_/s/6gxtbsjyby`
  - Implementation review R1 (`openai-codex/gpt-6.3-astra`, `high`, Request changes): `http://10.11.1.21:8766/_/s/6ylmysyybx`
  - Implementation review R2 (`openai-codex/gpt-6.3-astra`, `high`, Request changes): `http://10.11.1.21:8766/_/s/zftrbueqiv`
  - Implementation review R3 (`openai-codex/gpt-6.3-astra`, `high`, Request changes): `http://10.11.1.21:8766/_/s/xuovxx26ue`
  - Implementation review R4 (`openai-codex/gpt-6.3-astra`, `high`, Request changes): `http://10.11.1.21:8766/_/s/houpvnyaxo`
  - Implementation review R5 (`openai-codex/gpt-6.3-astra`, `high`, Request changes): `http://10.11.1.21:8766/_/s/k6ofivgega`
  - Implementation review R6 (`openai-codex/gpt-6.3-astra`, `high`, verified all R5 fixes/nits/evidence; residual `R6.1`–`R6.2` fixed in `bc30a4b`): `http://10.11.1.21:8766/_/s/sga3uch6ln`
- Post-R6 fix verification (`bc30a4b`): full `mise run check` (`255 passed, 0 failed`, `dp check` ok, zero warnings), `.github/scripts/record-sim-digests.sh` (`exit 0`, exact world digests), and `deb15` parity check confirming 100% bit-identical digests across `net-hash` (1t vs 4t), `save-resume` (Save v17, 1t & 4t, 300/300 ticks, `3,305,140 bytes`), and all 7 paired 1t/4t `bench-battle` workloads (`crush`, `bench`, `coop`, `tactical_flank`, `army_personas`, `army_asymmetric`, `--stress-128`) matching the archived quiet-host `24d9f7d` baseline.
- Showcase, quiet-host measurements, and verbatim transcripts on dert (`24d9f7d`, code `f0d8ab9`):
  - Showcase & measurement summary: `http://10.11.1.21:8766/_/s/aisu42r6rt`
  - Quiet-host `deb15` benchmark/determinism/trace log (plus matched `origin/main` `07042bd` snapshot baseline): `http://10.11.1.21:8766/_/s/o3c53523qx`
  - Verbatim `gpc21` `mise run check`, `record-sim-digests.sh`, and `mise run smoke` log: `http://10.11.1.21:8766/_/s/is463m23le`
- Build, tests, CI digest extractor, and smoke (`gpc21`, `24d9f7d`, code `f0d8ab9`):
  - `mise run check`: `255 passed, 0 failed` (`155 core`, `98 client`, `1 dev`, `1 bench/trials`), `check:static` (`pomar fmt --check`, tests, `reuse lint`) clean, `check:records` (`dp check`) ok, zero warnings (`66.64 s`).
  - `.github/scripts/record-sim-digests.sh`: passed (`exit 0`), extracting world digests matching `bench-battle` (`crush` 600 = `0x30d119966c697a80`, `bench` 3600 = `0x269077928bd8e285`).
  - `mise run smoke`: passed (`exit 0`, `302.72 s`), including `dev/smoke-resume.sh` Save v17 SIGTERM/resume/reseat.
- Quiet-host verification (`deb15`, Intel i7-4790, load `1.18, 1.21, 1.01` before, `24d9f7d`, code `f0d8ab9`):
  - `net-hash` (1t vs 4t, `eight`, 3,600 ticks): exact agreement on world hash and `ai::digest` at ticks 900, 1,800, 3,600 (`0xf3b548cd3f3e9801` / `0xe4fa76d36985f14c`).
  - `save-resume` (Save v17, tick 2,415, 1t & 4t): 300/300 ticks bit-identical, byte-identical final saves (`3,305,140 bytes`), save `8.5–9.6 ms`, load `7.3–7.4 ms`.
  - `bench-trials`: `retainers-levies` `100 swordsman == 177 spearman` (`174..180`, 8/8 crossing); `without-shield` `1.27×` at 20 s, `1.06×` at 60 s.
  - `bench-battle` (8.0 ms p99 gate): all paired 1t/4t scenarios bit-identical on `digest` and `ai` (`crush` 1t `3.797 ms` / 4t `1.259 ms`; `bench` `1.588 / 0.815 ms`; `coop` `1.508 / 0.785 ms`; `hosting coop` 1t-only `2.055 ms`; `tactical_flank` `0.913 / 0.521 ms`; `army_personas` `0.726 / 0.426 ms`; `army_asymmetric` `0.651 / 0.399 ms`; `--stress-128` 128 formations / 5,120 agents `3.176 / 2.160 ms`, 1t `command` p99 `0.656 ms`, 4t `command` p99 `0.655 ms`, 1t `command (tactical)` `0.623/0.691 ms (n=100)`, 1t `command (review)` `0.642/0.815 ms (n=20)`).
  - `bench-net`: `lockstep` (`0` stalls, `0` desyncs of 273 digests, host p99 `0.145 ms`, orders p99 `239.0 ms`), `melee` (all within budget), and `udp` pass cleanly. Both `snapshot` order-gate failures (`eight`: `108/108, p99 248.0, worst 252.0 ms: OVER (1 late)` vs `origin/main` `p99 232.0, worst 255.0 ms (1 late)`; `five`: `16 given, 15 shown: OVER` same as `origin/main`) are pre-existing baseline failure classes already tracked for owner decision in `B-WT7L56LVAGSPQOME` (`needs: owner`, reopening `D-HIF5COZLUTITDA4D`); flagged explicitly for owner confirmation at PR review rather than silently waiving the gate.
- Residual risk note: `net-hash` exercises fixed-policy multiplayer (`eight`) at 1t vs 4t; adaptive soft-pivot + seat-handoff determinism is covered by deterministic host save/restore and unit/integration tests (`test_army_commander_coop_handoff_support_cap_and_all_cavalry_release_guard`, `test_host_save_restore_flank_legs_seat_handoff_and_digest_completeness`), with full adaptive multi-seat network stress deferred to a follow-up scenario.

## Harvest
- [ ] backlog: close B-MEKQ62E4D6LOJY55 once cleanup lands and passes review
- [ ] decision: record Army Commander Brain architecture (PlanIntent boundary, separated strength/geometry, hybrid affinities, 3 plans x 3 adaptive personas)
- [ ] backlog: follow-up slice for initial dynamic reserve allocation (frozen cohort), delayed-wing RefusedFlank, and optional opening variety
