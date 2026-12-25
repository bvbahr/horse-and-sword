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
Build and verify a self-contained, playable Campaign World Spike ("The Vale") proving the world-agnostic typed economy, social/epistemic agency, co-op shared-party host with live 1x + unanimous-consent fast-forward clock, checked binary campaign save, and 2D tabletop cartographic UI without colliding with concurrent M2 melee or `origin/soldier-record` work.

## Scope
In:
- Typed world-agnostic campaign simulation (`core/campaign_world/`), additive graph/CEL/legacy campaign fixes (`core/graph.pmr`, `core/cel/vm.pmr`, `core/campaign/`), authored Vale pack (`content/campaign/vale/`) and swap-in Salt Reach pack (`content/campaign/vale_alt/`), Gate A verification + 1,000-settlement / 500-party stress bench (`bench/campaign_world/`).
- Isolated co-op campaign host & UDP transport (`core/campaign_net/`, `campaign_server/`), checked binary campaign save (`core/campaign_save/`), and the 4 Gate B silent-break `#test` invariants.
- Playable 2D cartographic tabletop client (`campaign_client/`) on `client/ui/` (`layout.pmr` + `draw.pmr`) with Facts & Pins Journal, grounded Bargain/Enquiry, Encounter Standoff & Battle JSON Fixture export, plus xvfb captures and Gate C dert review sheet.
- Independent `agent-herder` (`agy` / `carbon-high`) branch review at Stage 1, Stage 2, and Stage 3 (pre-PR).

Out:
- Modifying forbidden files (`core/battle/`, `core/net/{room,serve,handshake}.pmr`, `core/save/{header,host}.pmr`, `client/{main,served,render}.pmr`).
- Live UDP battle-mode handoff (deferred until `origin/soldier-record` merges; spike exports standalone verified battle JSON fixtures).
- 3D terrain map or separate co-op party tokens (owner chose 2D tabletop map, live 1x + unanimous-consent FF, and shared party token).

## Context & constraints
- Worktree: `/scratch/agent2/horse-and-sword/campaign-spike` (branch `campaign-spike`), isolated with zero file overlap against `origin/soldier-record`.
- Owner answers recorded on `campaign-spike/campaign-spike-plan.ask.json` (applied): `tabletop-2d`, `live-1x-consent-ff`, `shared-party`, `derive-and-fixture`.
- Performance measurements run on `ssh deb15.lan` under `flock /run/lock`; builds stay under `$HAS_BUILD`; REUSE (`EUPL-1.2` code, `CC-BY-SA-4.0` content).
- Note on Vale society scope: `content/campaign/vale/society.json` models the 248 valley inhabitants via aggregate settlement `population` + 14 named `PersonSpec` actors across 5 households and 2 offices.

## Next
Finish Stage 1 Carbon High review fixes, run `mise run check` + Gate A + `deb15.lan` stress & M0 legacy campaign benchmarks, commit & push, then build Stage 2 (`core/campaign_save/`, `core/campaign_net/`, `campaign_server/`, Gate B tests, and Stage 2 Carbon High review).

## Evidence
- Stage 1 independent Carbon High review archived at `campaign-spike/reviews/stage1-review.md` (5 blockers, 5 majors, minors — all addressed in Stage 1 fix commit).
- Pending updated Gate A, `deb15.lan` 1k stress + M0 campaign baseline, Stage 2 Gate B + review, and Stage 3 xvfb captures + review.

## Harvest
- [ ] learning: Author road `length_km >= euclidean_dist(from, to)` and enforce `min_cost_per_km <= min(surface.base_cost_per_km)` at load time so A* remains provably admissible and consistent across all content packs.
- [ ] learning: Use exact integer subticks (`CLOCK_SUBTICKS_PER_SEC = 3600`) for live campaign clocks and recompute derived `f64` cargo caches from canonical integer lots so step-size invariance and save/resume determinism hold bit-for-bit.
