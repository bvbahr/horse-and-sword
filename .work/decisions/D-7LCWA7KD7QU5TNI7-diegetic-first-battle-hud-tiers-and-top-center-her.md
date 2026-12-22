---
status: accepted
importance: structural
date: 2026-12-21
read_if:
  - you are adding, styling, toggling, or laying out in-game battle HUD elements, immersiveness levels, or force telemetry
refs:
  - content/render/hud.json
  - client/ui/hud.pmr#Overlay
  - client/ui/hud.pmr#build_battle_hud
  - client/served.pmr#forces
  - client/stage.pmr#show
  - client/sides.pmr#colour_of
  - content/render/controls.json
  - content/render/card.json
---

# D-7LCWA7KD7QU5TNI7 Diegetic-first battle HUD tiers and top-center heraldic combat-power force bar

## Context
Following the Pomar-native Clay UI stack (D-FSLXGLJL6DSV2CRN) and PT Sans typography (D-QF5KGG7CD4KFXE6X), task U-ZPZJFNEDXQLO4YE3 built the first real in-game battle HUD element. Because the game is diegetic-first while allowing players to opt into richer tactical UI over time, the owner reviewed visual treatments (bare iron_bar vs framed crest_bar vs always-on bar_counts), colour sources (heraldic vs semantic), strength metrics (combat_power vs health vs headcount), and default immersiveness level on dert sheet ui-force-bar.ask.json.

## Decision
Define battle HUD immersiveness levels in validated content/render/hud.json (`off`, `minimal`, `standard`, and `practice` to train by; default `minimal`) cycled live in-battle via the `hud` control binding (`F2`, mirrored on content/render/card.json per D-4EWODMYIKPHJUIB3) or selected at launch via `--hud <level>`. Render the top-center force indicator as a bare forged-iron bar (`~20%` viewport width clamped to `180..420 px`) floating directly over the scene with a 1 px dark halo, subtle 10% segment grooves, 50/50 center hair-ticks, and a tarnished-brass moving fulcrum needle; `standard` mode adds shadowed PT Sans Bold standing headcounts flanking the bar without a backing box. Colour the player's own side (left) and opposing side (right) from live faction `banner_field` swatches in content/render/sides.json (scaled by `heraldic_tone_gain`), and drive the exponentially smoothed ratio (`0.25 s` half-life, instant snap on first live battle frame) from unit-derived combat power (`health_share * sqrt(max_hp * dps)`) computed client-side in client/served.pmr with zero wire protocol changes. Keep the passive battle HUD strictly click-through (never capturing Play-mode mouse or wheel), active only on Battle feeds when `--ui-fixture` is unset, and layered beneath the F1 controls card and F3 fallen prompt.

## Why
Owner review selected `iron_bar`, `heraldic`, `combat_power`, and `minimal` default because the bare bar respects the gritty-lowfi aesthetic with minimal visual intrusion, faction heraldry ties the bar directly to surcoats and standards on the field, and `sqrt(hp * dps)` emerges honestly from content/battle/units.json without hand-tuned weights (distinguishing 75 spearmen vs 75 swordsmen at 41.5% vs 58.5% while smoothly tracking wounds). On RTX 3080 Ti (5,000 agents, 1920x1080, 4x MSAA), the live HUD costs 5.5-6.3 us CPU layout and 7.9-8.4 us GL draw submit (~0.014 ms total), adding zero measurable whole-frame regression.

## Consequences
Future in-game battle HUD widgets (order strips, formation chips, combat feed) plug into the `levels` flags in content/render/hud.json rather than inventing ad-hoc toggles, preserving `off` as a clean pure-diegetic mode and `minimal` as a quiet default. Non-battle Army scenarios and `--ui-fixture` remain completely isolated from battle HUD state, and adding future accessibility colour overrides or extra tactical tiers remains a clean content-driven extension.
