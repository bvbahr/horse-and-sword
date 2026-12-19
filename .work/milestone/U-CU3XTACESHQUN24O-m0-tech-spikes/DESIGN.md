# Design

## Problem
The language (pomar) and the scale ambitions are unproven together, and every later design choice would rest on them. The biggest risks are the language's ecosystem (rule evaluator, netcode, Windows), battle scale and netcode volume.

## Approach
Parallel spikes, each reporting against its own criteria, so a failure shows up where it is cheapest. The battle is split into a sim spike and a render spike because the sim gate and the render gate are measured on different hosts (D-KPT4F4OSPTZG3BFM) and a miss must show which half causes it. A foundation wave comes first so that all spikes share one toolchain, layout and bench runner and their numbers stay comparable.

Order: foundation (toolchain, then bench runner in parallel with it where possible), then the spikes in parallel. The one dependency among spikes is that s-net builds on the sim of s-battle-sim. s-campaign is cut first if the time box is tight. The layout from the project's proposed shape (core, server, client, content) is a starting point only.

The exit is a written language evaluation that judges only failures the language causes, so the owner can make the call (D-YYKSCS6TKRTJYGEJ, D-QKUEHKSELVD4AB6Y).

## Alternatives considered
Racing pomar against Rust on the same spikes would give a direct comparison at twice the cost; the owner chose a gated pomar instead. One combined battle spike would hide which half misses its gate.

## Risks & open questions
- The bench hosts, their load and gpc21's held VRAM make numbers noisy; the quiet-host runner voids noisy runs.
- Numeric targets for netcode bandwidth and the campaign size are not set yet.
- Siege navigation and avatar melee latency are left to a later milestone.
