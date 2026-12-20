---
status: accepted
date: 2026-12-19
read_if:
  - you are adding an effect or a mechanism
  - you are judging how far mods can go without code
refs:
  - core/campaign_content/build.pmr#signature
---

# D-OIAYBMIE77N24I6L Effects are named presets over a few code mechanisms

## Context
U-YXL6UXBTDOJOZX52: mods are data over a typed effects vocabulary (D-OXAJUIKOOHG66WDQ), while the sim stays deterministic and typed.

## Decision
An effect is a named preset in content over a small set of code mechanisms; content fixes some of a mechanism's parameters and leaves others to be computed by rules.

## Why
Content holds values and code holds mechanisms (D-IXVTAKKSGLMVXCRF); presets let a mod add behaviour by data while each mechanism stays type-checked at load.

## Consequences
The mechanisms are the narrow part: any new kind of behaviour (other-party targets, spawning, set conditions) is a code change per mechanism, or a bigger evaluator. A campaign design will push on this.
