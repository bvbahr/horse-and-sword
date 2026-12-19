# Design

## Problem
The language (pomar) and the scale ambitions are unproven together, and every later design choice would rest on them. The biggest risks are the language's ecosystem (rule evaluator, netcode, Windows), battle scale and netcode volume.

## Approach
The order is s-toolchain, then wave/core-spikes, then wave/integration, then s-evaluation. s-toolchain runs first and alone, because the bench runner and every spike stand on its pinned toolchain, layout and gate, and so that all numbers stay comparable; its skeleton builds for Windows so a Windows problem shows up in week one. The core spikes need only s-toolchain and run in parallel: the bench runner, the battle sim, the campaign daily tick (pathing plus rules, one spike because neither half is meaningful alone) and rendering against a stub server, so rendering need not wait for the sim. The integration wave needs the sim: netcode, the state-preserving restart, the render gate with the host server and Windows. s-evaluation runs last, directly under the milestone, because it reads every other slice. A wave holds only slices that do not depend on each other (D-YXRECRDVY7QL7TCF). The sim must land by about week 1.5.

The battle is split into a sim spike and a render spike because the gates are measured on different hosts (D-KPT4F4OSPTZG3BFM) and a miss must show which half causes it. The layout from the project's proposed shape (core, server, client, content) is a starting point only.

The exit is the written language evaluation that judges only failures the language causes, so the owner can make the call (D-YYKSCS6TKRTJYGEJ, D-QKUEHKSELVD4AB6Y). Spikes keep no tests that pin throwaway code (D-D4FZG3W2Q7WUFBOS).

## Alternatives considered
Racing pomar against Rust on the same spikes would give a direct comparison at twice the cost; the owner chose a gated pomar instead. One combined battle spike would hide which half misses its gate.

## Risks & open questions
- The bench hosts, their load and gpc21's held VRAM make numbers noisy; the quiet-host runner voids noisy runs.
- The CI runner has a different CPU from deb19 and no GPU, so cross-platform hash mismatches are not attributable to the compiler alone and Windows rendering is only a does-it-draw check.
- Siege navigation and avatar melee latency are left to a later milestone.
