---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-21
success_criteria:
  - Players and AI share Layer 0 combat constraints (race-free guard/swing mutual exclusion on authoritative timeline, foot stance speed cap, mounted slow pivot and release-time heading reconciliation, front-arc read perception and threat priority, clean ownership transfer)
  - Companies run a serial Company Brain (content-driven professional_line, levy_mob, cavalry_wing profiles; kinematically bounded wheeling with feed-forward; contact hysteresis and pressing; within-file rank closing; slot-anchored non-deadlocking leash)
  - AI facing is visible on clients via quantized Quant.face while keeping horse body heading distinct from rider torso facing, verified against net upload and datagram budgets
  - All static checks, smoke tests, 1-thread vs 4-thread determinism (including professional company fixture), save/restore continuation, battle benches, and owner visual comparison captures on dert pass
---

# slice/s-company-brains

## Purpose
Reconcile AI and player Layer 0 physical combat constraints and introduce a content-driven serial Company (Formation) Brain so disciplined companies march, wheel, hold, press contact, and close ranks as cohesive bodies while levies fight loosely — establishing the cross-tier seams for future individual soldier and tactical brains.

## Scope
In:
- Increment 1: Shared combat invariants (race-free guard/swing intents, authoritative player guard exclusion on `[release, land]`, guard commitment policy, front-arc read gating & threat priority, shared foot `stance_share`, explicit combat ownership on takeover/release).
- Increment 2: Mounted heading parity (per-agent `heading` + deterministic fixed-point slow stationary pivot, release-time heading in rewind/judging, `AvatarState` heading reconciliation, valid start-arc AI check).
- Increment 3: Company content (`content/battle/companies.json`), formation structural state (`u32` `slot_index`), save/wire version 11, digest & restart-only live-reload validation.
- Increment 4: Disciplined company manoeuvre (`core/battle/company.pmr`: two-pass index-unbiased step, kinematically bounded wheeling with feed-forward, contact hysteresis & pressing, within-file rank closing with player slot reservation, slot-anchored non-deadlocking leash & staggered rear-rank self-defense).
- Increment 5: AI facing visibility on clients (quantized `Quant.face`, horse body vs torso separation), benchmarks, and owner visual comparison captures on dert.

Out:
- Individual soldier brains per veterancy/weapon/role (B-BRJRCT7LUADWGP3N, B-LAUSP74POXC4JWN3 — follow-up slices).
- Tactical/strategic side commander overhaul (`core/battle/ai.pmr`).
- Proactive front-rank guard (deferred to opt-in experiment after baseline).
- Cavalry charge / collision / pass-through / rally cycle (B-3G3MYWJ3FFC35SHS — tracked as part of overall combat-brains effort, deferred until charge mechanics arrive).
- Phalanx shield-wall guard-while-striking exception (B-DWOTJ6AUMZ7TTODA).

## Context & constraints
- Revised plan: `gpc21:/opt/coding/share/horse-and-sword/combat-brains/plan.md` (reviewed by `openai-codex/gpt-6.3-astra` medium in `plan-review-astra.md`).
- Must preserve `D-K3DMTQMUGWL5MFSR` (f32 SoA, parallel `steer` race-free, bit-equal 1 vs 4 threads), `D-JFDQ6A6CB3YQXBCW` (wind-up keeps target), `D-MH5F4IX5YALQHA3Y` (host authoritative), `PILLARS.md` (content holds values, fail-closed load), 8 ms p99 battle sim budget at 5k agents (`L-UYSWFZZEQBIVWCNK`), and 3.0 Mbit/s / 1,200 B net upload budget.
- Branch `company-brains` in worktree `gpc21:/scratch/agent2/horse-and-sword/company-brains` (base `a2f528a`).

## Next
Owner review of visual showcase (http://10.11.1.21:8766/_/s/w4xyndwz4l), optional 6.3-astra branch/PR review, then merge company-brains to main and finalize slice.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Checks on 1e13786: mise run check (75 passed, 0 failed, dp check & reuse lint clean), mise run smoke (all render gates, server join, held-strike judging, smoke-resume pass).
- Determinism & saves on 1e13786: net:hash 1t==4t (5040 agents, 1200 ticks, 0x60a0b90a576e8466); save:resume 1t==4t (5040 agents, save v11 at tick 2415, 300/300 ticks bit-identical 0xe9132085aee78fa4, tick 2715 saves identical 2683204 B).
- Benchmarks on 1e13786: bench:battle crush p99 4.571 ms (1t) / 5.895 ms (4t) <= 8.0 ms gate (march p50 0.068 ms); bench p99 1.655/3.658 ms; coop p99 1.596/1.630 ms; hosting coop p99 2.211 ms. bench:net eight upload mean 0.476 / peak 0.774 Mbit/s <= 3.0 Mbit/s (0 inexact, 0 unusable, 0 starved, 108/108 orders <= 250 ms; lockstep 0 stalls, 0 desyncs). bench:melee 5-seed pooled 0 clicks/held > 33 ms, 0 defence > 200 ms.
- Visual showcase & benchmark report published on dert: http://10.11.1.21:8766/_/s/w4xyndwz4l (folder: http://10.11.1.21:8766/_/s/4ew5qb7bvk, shelf gpc21:/opt/coding/share/horse-and-sword/combat-brains).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
