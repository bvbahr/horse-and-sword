# Design

## Problem
The language (pomar) and the scale ambitions are unproven together, and every later design choice would rest on them. The biggest risks are the language's ecosystem (rule evaluator, netcode, Windows), battle scale and netcode volume.

## Approach
Three waves, ordered by what each needs. The foundation (toolchain with a skeleton that builds for Windows, and the bench runner) comes first so that all spikes share one toolchain and one runner and their numbers stay comparable. The core spikes need only the foundation and run in parallel: the battle sim, the campaign daily tick (pathing plus rules, one spike because neither half is meaningful alone) and rendering against a stub server, so rendering need not wait for the sim. The integration wave needs the sim: netcode, the state-preserving restart, the render gate with the host server, Windows and the written evaluation. The sim must land by about week 1.5.

The battle is split into a sim spike and a render spike because the gates are measured on different hosts (D-KPT4F4OSPTZG3BFM) and a miss must show which half causes it. The layout from the project's proposed shape (core, server, client, content) is a starting point only.

The exit is a written language evaluation, owned by s-evaluation, that judges only failures the language causes, so the owner can make the call (D-YYKSCS6TKRTJYGEJ, D-QKUEHKSELVD4AB6Y). Spikes keep no tests that pin throwaway code (D-D4FZG3W2Q7WUFBOS).

## Alternatives considered
Racing pomar against Rust on the same spikes would give a direct comparison at twice the cost; the owner chose a gated pomar instead. One combined battle spike would hide which half misses its gate.

## Risks & open questions
- The bench hosts, their load and gpc21's held VRAM make numbers noisy; the quiet-host runner voids noisy runs.
- The owner has not yet set the netcode bandwidth and latency targets, the campaign size and tick budget, or named a Windows host; the slices that need them say "pending".
- Siege navigation and avatar melee latency are left to a later milestone.
