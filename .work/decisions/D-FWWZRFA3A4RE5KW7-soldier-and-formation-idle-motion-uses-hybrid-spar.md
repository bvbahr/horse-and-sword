---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are tuning, extending, or adding idle motion profiles, spatial/temporal formation distributions, post-halt settling, or LOD cutoffs for standing soldiers and formations
refs:
  - content/render/idle.json
  - client/idle.pmr
  - client/pose.pmr
  - content/render/bodies.json
---

# D-FWWZRFA3A4RE5KW7 Soldier and formation idle motion uses Hybrid Sparse + Simplex at 1.0x up to Tier-1 LOD

## Context
Standing formations previously looked frozen between marches. Task U-J3RZPXZU2H7HKHGB built a content-driven idle engine and compared four distributions (frozen, direct 2D+t Simplex noise, independent sparse cooldown slots, and hybrid sparse + Simplex mood/wind), four restraint scales (0.0x, 0.6x, 1.0x, 1.5x), close-up limb vocabulary, post-halt ripple settling, Regulars vs Levies profiles, and Tier-0 vs Tier-1 LOD cutoffs on dert review sheet idle-motion/idle-motion.ask.json.

## Decision
Use Hybrid Sparse + Simplex (mode hybrid, default scale 1.0, max_tier 1 <= 200 m) in content/render/idle.json as the soldier and formation idle baseline: deterministic per-agent cooldown slots with a guaranteed calm refractory gap, skewed per-agent personality, hold-and-step ankle-pivoted weight shifts (keeping boots planted within 15 mm), slow tier-0 breathing, sparse head glances with rigidly attached headgear, shield/weapon re-grips, and a 2D+t Simplex field driving travelling wind gusts on spears/banners plus localized restlessness pockets and light gaze contagion. Keep the post-halt staggered settle, softened ~35% from the initial study, and begin it while the soldier still brakes: a soldier on foot by how soon he would stand, a horse by its speed, suppress idle completely during active melee blows and guards (D-7CAS6HOYCL2TESCZ), and retain both Regulars/Levies profiles in idle.json and the levy_spearman/levy_swordsman study kinds in content/render/bodies.json.

## Why
Direct Simplex noise caused whole ranks to sway continuously like grass, while purely independent slots lost coherent wind ripples across spears and banners. Hybrid keeps most soldiers quietly still between isolated readable beats while preserving breeze coherence and localized restlessness. At 1.0x and max_tier=1 on gpc21 (5,000 agents, 1920x1080 4x MSAA, gritty_lowfi, zero culling), posing runs at 0.39 / 2.77 ms p50/p99 and 318 fps p99 (> 5x headroom inside 60 fps). A settle that begins during the braking, with softer amplitudes, catches forward momentum right as boots plant instead of lagging behind the stop.

Since 2026-12-26 the settle on foot is told by how soon the man would stand, as the owner still found it about 150 ms late. Men in battle brake from a run in a fifth of a second, so no speed is both low enough to mean a halt and early enough. Two values that look like one are kept apart for a reason: the speed that makes a stop a halt, and the speed from which the stride hides a settle. As one value they left men who close up slowly without a settle.

## Consequences
All idle parameters remain content-driven in content/render/idle.json with strict load validation and zero silent fallbacks. Future morale/veterancy modulation (B-LHNBDRHDDZGRAXUA) and Round 2 horse/environmental idle (B-47TAIWD4MBYPQKVL) build on this profile and LOD structure.

The levy kinds and their two profiles are gone since 2026-12-24, as their gear was what the kit of around 830 replaced (D-3VOD47REEAKK7P5Z). A steady and a restless profile are still both kept, which was the point: the rabble's moves a man as much and as often as the levy spearman's did, and idle_discipline shows it beside the regulars.
