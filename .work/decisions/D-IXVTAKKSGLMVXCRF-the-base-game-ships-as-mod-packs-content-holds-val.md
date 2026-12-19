---
status: accepted
importance: cornerstone
date: 2026-12-19
read_if:
  - you are deciding whether something is content or code, or changing how the base game is packaged
refs:
---

# D-IXVTAKKSGLMVXCRF The base game ships as mod packs: content holds values, code holds mechanisms

## Context
Owner's kickoff-2 answer `cornerstones` (choice `content-as-mods`), 2026-12-19, confirming this as a cornerstone. It states the content and moddability pillars as a project invariant.

## Decision
The base game ships as mod packs, and the engine holds mechanisms while content holds the values.

## Why
Strategic depth is mostly numbers and rules, so it can grow through content without engine work, and third-party mods then change the game by the same means as the base game itself.

## Consequences
Anything a designer or modder might want different is content. The base game gets no private path that mods lack.
