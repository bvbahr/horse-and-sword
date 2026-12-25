---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-25
success_criteria:
  - 'Gate A: authored 20x20 km Vale + typed world-agnostic campaign mechanisms pass 0-merchant sanity, 3-condition counterfactual (open/flooded/widened path + unseen vs witnessed covert + bidirectional knowledge gating), vale_alt mod swap with zero code edits, and vale_stress_1k <= 50 ms/day p99 & <= 2 ms/frame on deb15.lan'
  - 'Gate B: isolated co-op campaign host (shared party token, live 1x clock + unanimous-consent fast-forward) and checked binary campaign save pass the 4 silent-break invariants (no double-spend/vanish, idempotent deadline/breach across reconnect, step-size invariant arrival/deadline ties, uninterrupted == saved/resumed digest)'
  - 'Gate C: playable 2D cartographic Vale map on client/ui/ (Facts & Pins Journal, grounded Bargain/Enquiry with unbacked third-party promises, encounter situation derivation + Standoff/Yield/Retreat/resolve + exported battle JSON fixture) passes mise run check, xvfb smoke capture, and is ready for blind first-morning playtest via dert'
---

# slice/s-campaign-world-spike

## Purpose
Build and verify a self-contained, playable Campaign World Spike ("The Vale") proving the world-agnostic typed economy, social/epistemic agency, Bannerlord-style free-roam simplified 2D map, co-op shared-party host with live 1x + unanimous-consent fast-forward (and solo loopback pause), checked binary campaign save, and zero-prose UI with per-pack Help Pages without colliding with concurrent M2 melee or `origin/soldier-record` work.

## Scope
In:
- Typed world-agnostic campaign simulation (`core/campaign_world/`), additive graph/CEL/legacy campaign fixes (`core/graph.pmr`, `core/cel/vm.pmr`, `core/campaign/`), authored Vale pack (`content/campaign/vale/`) and swap-in Salt Reach pack (`content/campaign/vale_alt/`), Gate A verification + 1,000-settlement / 500-party stress bench (`bench/campaign_world/`).
- Isolated co-op campaign host & UDP transport (`core/campaign_net/`, `campaign_server/`), checked binary campaign save (`core/campaign_save/`), and the 4 Gate B silent-break `#test` invariants.
- Playable Bannerlord-style free-roam simplified 2D living-world client (`campaign_client/`) on `client/ui/` (`layout.pmr` + `draw.pmr`) with zero-prose `MapBar`, transient left Settlement `GameMenu`, per-pack `[H]`/`[F1]` Help Pages + `[N]` Reference, Ledger, structured non-omniscient Events, grounded Bargain/Enquiry, Encounter Standoff & Battle JSON Fixture export, plus `xvfb-run` captures and Gate C v2 dert review sheet.
- Independent `agent-herder` (`agy` / `carbon-high`) branch review at every stage increment (Stages 1-3, 4A, 4B, 4C) and pre-PR.

Out:
- Modifying forbidden files (`core/battle/`, `core/net/{room,serve,handshake}.pmr`, `core/save/{header,host}.pmr`, `client/{main,served,render}.pmr`, `client/ui/`).
- Live UDP battle-mode handoff (deferred until `origin/soldier-record` merges; spike exports standalone verified battle JSON fixtures).
- 3D terrain map or separate co-op party tokens.

## Context & constraints
- Worktree: `gpc21:/scratch/agent2/horse-and-sword/campaign-spike` (branch `campaign-spike`), isolated with zero file overlap against `origin/soldier-record`.
- Dert shelf: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike` (proposal, research, reviews, evidence logs, shots, sheets).
- Owner answers recorded on `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/campaign-spike-plan.ask.json` (applied): `tabletop-2d`, `live-1x-consent-ff`, `shared-party`, `derive-and-fixture`.
- Owner Gate C answers recorded on `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/gate-c-playtest.ask.json` (applied): `rethink-map` (Bannerlord-style free-roam campaign map, keeping simplified 2D to start — drop tabletop feel), `polish-agency-ui` (remove narrative/tutorial prose from live UI; put all playable info in Help Pages), `approve-fixture-handoff` (keep encounter derivation + battle JSON fixture), `iterate-first` (complete Bannerlord campaign map research pass first).
- Owner Stage 4 redesign answers recorded on `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/bannerlord-map-redesign.ask.json` (applied): `bannerlord-standard` (Left-click move/chase/enter, Double-click FF, WASD & Right/Middle-drag pan, Scroll zoom, Arrow edge-triggered direct steer, Space/1-3 time, Left Alt expand tooltips, Posture on MapBar/Z), `always-live-1x-solo-pause` (live 1x start in solo & co-op, solo pause enabled by default, co-op optional `--allow-pause`), `strict-hud-help-and-ref` (zero prose in live UI/toasts/Events/Encounter/purpose card, per-pack `[H]`/`[F1]` Help Pages + `[N]` Reference), `go-stage-4`.
- Performance measurements run on `ssh deb15.lan` under `flock /run/lock`; builds stay under `$HAS_BUILD`; REUSE (`EUPL-1.2` code, `CC-BY-SA-4.0` content).
- Note on Vale society scope: `content/campaign/vale/society.json` models the 248 valley inhabitants via aggregate settlement `population` + 14 named `PersonSpec` actors across 5 households and 2 offices.

## Next
Run independent Gemini Carbon High (`agy` / `agent-herder`) review on Stage 4A and fix any findings, then execute Stage 4B (co-op free-roam wire, solo pause / `--allow-pause`, bargain-lock protection, save v2 tests, Gate B v2 + Carbon High 4B review), then Stage 4C (living 2D renderer, subtick interpolation, `MapCamera`, zero-prose `MapBar`/Settlement `GameMenu`/Help Pages/Reference, Gate C v2 + `xvfb-run` captures + Carbon High pre-PR sign-off).

## Evidence
- **Stage 4A — Bannerlord Free-Roam Simulation & Geography (Gate A v2 + `deb15.lan` 1k stress)**: Continuous 2D `NavGrid` (`core/campaign_world/nav.pmr`, 8-neighbor A* + string-pulling + authored road polylines + crossing portals), explicit `at_settlement`, 6-factor `SpeedBreakdown` + exact scalar speed parity (`1e-12`), bidirectional woodland/night visibility & resident/party witnessing, `MapTrack` stamping + rain decay + scouting tiers, reactive AI chase/flee/patrol, Save v2 (`core/campaign_save/campaign_save.pmr`), updated `vale`/`vale_alt` geography & per-pack `help.json`.
  - Gate A v2 (`mise run bench:campaign-world -- gate-a content/campaign/vale content/campaign/vale_alt`): **0 failures** across sections `1..7` (0-merchant sanity, 3-condition counterfactual `A: 14|28|40|528|11`, `B: 15|50|20|363|12`, `C: 18|0|40|626|13`, `vale_alt` swap, strict bad-pack/non-ASCII `help.json`/unportaled river rejection, free-roam `at_settlement == -1` gating, heavy-cart vs pack-bridge routing, single-charge ferry portal, woodland/night concealment, `MapTrack` rain TTL & scouting, reactive AI chase/flee, `SpeedBreakdown` parity). Log: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage4a-gate-a.log`.
  - `deb15.lan` 1,000-settlement / 500-party / 30-day stress benchmark (`flock /run/lock/campaign-bench.lock`, `loadavg 0.02`): full campaign day `p99 = 24.216 ms` (`<= 50 ms` PASS), morning planner `p99 = 1.405 ms`, 60 FPS live frame `p99 = 0.013 ms` (`<= 2 ms` PASS), 0 rule faults. Log: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage4a-deb15-stress.log`.
  - Full `mise run check` (`dp check`, `reuse lint`, `pomar fmt --check`, static checks, all core/client/net/save tests) + `pomar test campaign_client --deny-warnings` green; 0 overlapping files vs `origin/soldier-record`.
- **Bannerlord Campaign Map Research Pass & Stage 4A-4C Redesign Proposal**: Primary-source Bannerlord v1.4.7/v1.4.8 campaign map research fetched via `crwl` and synthesized into `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/bannerlord-campaign-map-research.md` + owner decision sheet `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/bannerlord-map-redesign.ask.json` (`dert check` sound, digest `018ebf5754cdf9e8`). Reviewed independently by Gemini Carbon High (`agy` / `agent-herder`): R1 (`gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/bannerlord-research-review-r1.md`, 5 blockers, 6 majors, 3 minors — all resolved) and R2 sign-off (`gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/bannerlord-research-review-r2.md`, `APPROVE` covering `018ebf5754cdf9e8`).
- **Gate A (Stage 1, `5083a9f`, re-verified at Stage 3 HEAD)**: `mise run bench:campaign-world -- gate-a content/campaign/vale content/campaign/vale_alt` passes **52/52 checks** (0-merchant conservation & circulation, 3-condition road/flood/covert/knowledge counterfactuals, `vale_alt` Salt Reach swap with zero code edits, strict bad-pack rejection, battle fixture derivation). Log: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage1-gate-a.log`, fixture: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage1-battle-fixture.json`.
- **`deb15.lan` 1,000-settlement / 500-party stress & M0 baseline (`5083a9f`)**: `vale_stress_1k` full day p99 = **21.480 ms** (budget <= 50 ms), morning planner p99 = **3.425 ms**, 60 FPS live frame p99 = **0.008 ms** (budget <= 2 ms), 0 rule faults; legacy M0 `bench-campaign` daily tick p99 = **2.626 ms**. Log: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage1-deb15-bench.log`.
- **Gate B (Stage 2, `fe72e14`, `247cbe7`, expanded at Stage 3 HEAD)**: Isolated co-op UDP host (`core/campaign_net/`, `campaign_server/`) + checked binary save (`core/campaign_save/`, `.hscw`) pass all 4 silent-break invariants (canonical `(seat, seq)` order & conservation, idempotent dedup/deadline replay, 60 Hz vs 15 Hz exact integer subtick step-size invariance at 1x and 12x FF auto-drop, uninterrupted == mid-transit save/resume digest), plus untrusted wire hardening, per-seat Day 1 purpose isolation after NPC `hal_cart` transfer, negotiation hold release on travel, and live SIGINT crash-safe save/resume smoke. Log: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage2-gate-b.log`.
- **Gate C (Stage 3, `d62dfaf`, `c6cbb8b`)**: 2D cartographic tabletop client (`campaign_client/`) on `client/ui/` passes full `mise run check` + `pomar test campaign_client` (148 tests total, including 11/11 across `core/campaign_save`, `core/campaign_net`, `campaign_client`, plus `dp check` and `reuse lint`), live 2-seat UDP `--join` smoke, conflicting `--join` flag refusal, 7 verified `xvfb-run` captures (`01-first-morning-map.png` .. `07-salt-reach-pack.png` covering Vale, Day 3 flood reroute, Facts & Pins Journal, Settlement Bargain & `HOLD 1x`, Encounter Standoff + battle JSON fixture, 1280x720 layout, and Salt Reach pack), and **0 overlapping files** vs `origin/soldier-record` and forbidden paths. Evidence: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/evidence/stage3-gate-c.log` and `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/shots/`.
- **Independent Carbon High (`agy` / `agent-herder`) Reviews**:
  - Plan review: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/carbon-high-plan-review.md`
  - Stage 1 review: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/stage1-review.md` (5 blockers, 5 majors — all fixed in `5083a9f`)
  - Stage 2 review: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/stage2-review.md` (5 blockers, 4 majors — all fixed in `247cbe7`)
  - Stage 3 & pre-PR review: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/stage3-review.md` (5 blockers B1–B5, 5 majors M1–M5, 5 minors P1–P5 — all fixed in `c6cbb8b`)
  - Final Pre-PR & Gate C sign-off: `gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/stage3-signoff.md` (`APPROVE` on `c6cbb8b`, 0 blockers, 0 majors)

## Harvest
- [ ] learning: Author road `length_km >= euclidean_dist(from, to)` and enforce `min_cost_per_km <= min(surface.base_cost_per_km)` at load time so A* remains provably admissible and consistent across all content packs.
- [ ] learning: Use exact integer subticks (`CLOCK_SUBTICKS_PER_SEC = 3600`) for live campaign clocks and recompute derived `f64` cargo caches from canonical integer lots so step-size invariance and save/resume determinism hold bit-for-bit.
- [ ] learning: Gate per-seat opening choices (`SelectPurpose`) on per-seat actor invariants (unchanged purse, zero reservations/rights/obligations, unchanged initial lots) rather than global world transfer counters so autonomous NPC economy ticks and sibling co-op seats never lock out another seat.
- [ ] learning: Read authoritative host clock bitmasks (`ff_consent_mask`, `negotiating_mask`) directly in the campaign UI instead of optimistic client booleans, and clear host negotiation holds on departure so players cannot get trapped at `HOLD 1x` on the road.
- [ ] learning: Ping-pong two snapshot decode arenas (`snap_arena_a` / `snap_arena_b`) so corrupt or rejected UDP snapshot frames never discard the last good rendered snapshot.
- [ ] backlog: Integrate live UDP campaign-to-battle mode switch once `origin/soldier-record` merges (replacing standalone battle JSON fixture export while keeping encounter situation derivation).
- [ ] backlog: Add `pomar test campaign_client --deny-warnings` to `mise-tasks/check/static` once `origin/soldier-record` and `campaign-spike` both merge to `main` (intentionally omitted during spike to keep 0 file overlap with `origin/soldier-record`).
