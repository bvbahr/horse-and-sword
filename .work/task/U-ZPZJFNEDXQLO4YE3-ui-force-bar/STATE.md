---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agent
created: 2026-12-21
success_criteria:
  - Validated content/render/hud.json defines configurable HUD immersiveness levels (off, minimal, standard) and force-bar layout/style/metric parameters with fail-closed loading, plus a live HUD cycle binding in controls.json reflected on the F1 controls card.
  - Live battles compute per-side force strength (standing count, remaining health, and unit-derived combat power) from client/served.pmr without wire protocol changes, and render a non-interactive top-center ~20%-width force bar via client/ui/layout.pmr and client/ui/draw.pmr with zero Play-mode mouse capture and zero interference with non-battle Army scenarios or --ui-fixture.
  - Unit tests verify hud.json strict validation, force strength calculation across balanced/asymmetric/zero-survivor states, exponential smoothing snap-on-first-frame, immersiveness cycling, and layout bounds across 1920x1080, 1280x720, and 800x600; mise run check and mise run smoke pass cleanly.
  - Owner review sheet on dert compares visual treatments, colour sources (heraldic vs semantic), strength formulas, and default immersiveness level on real battle screenshots with measured GPU/CPU overhead, ready for owner sign-off.
---

# task/ui-force-bar

## Purpose
Build the first real, diegetic-first in-game battle UI element — a configurable top-center (~20% screen width) relative force indicator wired to live battle state on the Pomar-native Clay/PT Sans UI stack — with content-driven HUD immersiveness levels and an owner review sheet on dert.

## Scope
In:
- Validated `content/render/hud.json` defining configurable HUD immersiveness levels (`off`, `minimal`, `standard`) and force-bar geometry, palette, smoothing, colour-source, and strength-metric tokens.
- Live HUD immersiveness cycle keybinding (`hud` = `F2`) in `content/render/controls.json`, reflected automatically on `content/render/card.json`, plus `--hud <level>` CLI override.
- Live per-side force snapshot calculation (`standing`, `health`, and unit-derived `combat_power`) in `client/served.pmr` without changing the wire protocol.
- First real in-game battle HUD module (`client/ui/hud.pmr` + `client/ui/hud_test.pmr`) built on `client/ui/layout.pmr`, `client/ui/draw.pmr`, and PT Sans (`client/ui/font.pmr`), wired into `client/stage.pmr` and `client/main.pmr` for live `Battle` feeds only (click-through, zero interference with `Army` feeds or `--ui-fixture`).
- Owner visual A/B review sheet on `dert` comparing visual treatments, heraldic vs semantic colours, strength formulas, and default immersiveness level on real battle scenes, followed by pruning unchosen A/B options once signed off.

Out:
- Full multi-panel HUD screens (command strips, combat chronicles, two-side inventory — tracked separately in `B-UXGKQZQJBMIIQEPV`).
- Wire protocol or host simulation changes (`handshake::VERSION` stays unchanged).
- Changes to `client/card.pmr`, `client/prompt.pmr`, `content/render/font.json`, or `--ui-fixture` demo behaviour.

## Context & constraints
- Follows `PILLARS.md` ("Content holds values, code holds mechanisms"; fail-closed content loading; zero shortcuts), `D-FSLXGLJL6DSV2CRN` (Pomar-native Clay layout + batched GL3 renderer; `--ui-fixture` isolation), `D-QF5KGG7CD4KFXE6X` (PT Sans primary UI typography), `D-4EWODMYIKPHJUIB3` (controls card reflects all bound actions), and `L-EXCZ35LZGPDHLYZV` (explicit GL pass-boundary state contract and Play-mode mouse isolation).
- Diegetic-first principle from the owner: start very small (top-center ~20%-width relative force bar) with configurable immersiveness levels so players choose how much UI to show.

## Next
Await owner answers on `gpc21:/opt/coding/share/horse-and-sword/ui-force-bar/ui-force-bar.ask.json` (`http://10.11.1.21:8766/_/s/d4wt3b2aiu`), then lock in the winning defaults in `content/render/hud.json`, prune unchosen A/B-only flags/styles, mark the sheet applied, run a final check/smoke/review pass, and open the PR.

## Evidence
- `a85cbc2`: Implemented content-driven HUD immersiveness levels (`off`, `minimal`, `standard`) and force-bar config (`content/render/hud.json`), `F2` live cycle binding (`content/render/controls.json`, `content/render/card.json`, `client/controls.pmr`), `sides::colour_of`, live per-side force telemetry in `client/served.pmr` (zero wire changes), `client/ui/hud.pmr` + 5 unit tests in `client/ui/hud_test.pmr`, and `client/stage.pmr`/`client/main.pmr` battle-feed wiring (`--hud` + A/B study overrides).
- `eda1667`: Layered passive `battle_hud` beneath the F1 controls card and F3 fallen prompt in `client/stage.pmr`, and tuned semantic enemy crest trim to parchment ink.
- `mise x -- mise run check`: passed (58 client tests + all core tests, `dp check` ok, `reuse lint` ok).
- `mise x -- mise run smoke`: passed end-to-end (including standalone server, multi-scenario battle checks, and key-based battle resume with default `minimal` HUD active).
- RTX 3080 Ti GPU/CPU benchmark (`render_gate_crush`, 5,000 agents, 1920x1080, 4x MSAA, 240 frames after 60 warmup, `SDL_VIDEO_DRIVER=offscreen`):
  - `--hud off` baseline (pair): frame p50 `2.79 / 2.43 ms` (`358–411 fps`), gpu p50 `2.81 / 2.39 ms`.
  - `--hud minimal` (`iron_bar`): HUD layout avg `5.5 us`, GL draw submit avg `7.9 us` (`13.4 us` total CPU); frame p50 `2.53 ms` (`395 fps`), gpu p50 `2.56 ms`.
  - `--hud standard` (`iron_bar` + PT Sans counts): HUD layout avg `6.3 us`, GL draw submit avg `8.4 us` (`14.7 us` total CPU); frame p50 `2.13 ms` (`470 fps`), gpu p50 `0.85 ms`.
  - `--hud standard` (`crest_bar` + shields + counts): HUD layout avg `12.2 us`, GL draw submit avg `13.2 us` (`25.4 us` total CPU); frame p50 `2.32 ms` (`431 fps`), gpu p50 `0.89 ms`.
- Owner review sheet (`dert check` sound): `gpc21:/opt/coding/share/horse-and-sword/ui-force-bar/ui-force-bar.ask.json` — `http://10.11.1.21:8766/_/s/d4wt3b2aiu` (14 live battle screenshots + 3 2x zoomed comparison strips at `http://10.11.1.21:8766/_/s/etwl2d4thr`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: In-game battle HUD immersiveness tiers (`off` / `minimal` / `standard`, cycled via `F2`) and top-center force indicator defaults (visual treatment, colour source, strength metric, default level) once owner signs off on `ui-force-bar.ask.json`.
