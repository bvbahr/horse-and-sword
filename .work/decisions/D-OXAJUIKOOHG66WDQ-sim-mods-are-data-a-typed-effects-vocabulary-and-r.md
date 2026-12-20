---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are designing modding, the rule evaluator, or any scripting or UI extension point
refs:
  - core/cel/cel.pmr
  - content/campaign/effects.json
---

# D-OXAJUIKOOHG66WDQ Sim mods are data, a typed effects vocabulary and restricted CEL

## Context
Owner's kickoff answer `mod-code`, 2026-12-19: sim mods as data, UI as player-installed scripts.

## Decision
Sim mods are data plus a typed effects/events vocabulary plus restricted CEL for conditions and arguments. UI mods are scripts the player installs, and the script host is deferred until after M0. Servers never push code.

## Why
Mod rules stay deterministic, sandboxed and checkable, which an authoritative multiplayer sim needs, and a server that cannot push code cannot be a way to attack players.

## Consequences
No general scripting in the sim; depth must come from growing the effects vocabulary, and nothing in M0 depends on a UI script host.
