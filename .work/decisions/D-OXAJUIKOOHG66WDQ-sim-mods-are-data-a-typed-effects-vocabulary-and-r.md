---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are designing modding, the rule evaluator, or any scripting or UI extension point
refs:
---

# D-OXAJUIKOOHG66WDQ Sim mods are data, a typed effects vocabulary and restricted CEL

## Context
The owner chose this on 2026-12-19 in the kickoff sheet. Mod rules stay deterministic, sandboxed and checkable, which an authoritative multiplayer sim needs, and a server that cannot push code cannot be a way to attack players.

## Decision
Sim mods are data plus a typed effects/events vocabulary plus restricted CEL for conditions and arguments. UI scripting comes after M0. Servers never push code to clients.

## Consequences
No general scripting in the sim; depth must come from growing the effects vocabulary, and client UI scripting is a later, separate decision.
