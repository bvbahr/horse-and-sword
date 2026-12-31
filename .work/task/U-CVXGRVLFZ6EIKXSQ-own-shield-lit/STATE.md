---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - A raised shield is lit as the rest of the body is
  - With the display off no marker is drawn over the avatar, or the options say that it stays
---

# task/own-shield-lit

## Purpose
In the next playtest a player may fight in first person, where stopping blows is half of the fight. A shield that turns black as it is raised hides what they are to read.

## Scope
In: why the own raised shield is dark in first person, and its mend; the marks over avatars at the display's level "off".
Out: how much of the view a raised shield covers, and the other small faults of the view (B-6MMXGWCM22E2MNNM); the light of the scene as a whole, which is the owner's.

## Context & constraints
- A mark over each avatar is the owner's choice, so that players find themselves and each other (D-L4D3JETRYKL32WPX). Only a player who turns the display off loses it, by a value of that level in `content/render/hud.json`.
- If the shield is as dark in third person, seen from the same side in the same light, nothing is broken in first person: then the light is the question, which is the owner's, and it goes on a sheet with pictures.
- The frame gate's limits stay true: 16.67 ms at p50 and 33.3 ms at p99.

### Origin
Promoted from backlog: B-WEPCU5L22UP5WIXD First person: a raised shield turns nearly black, and the avatar's marker ignores --hud off

### Why
Seen while filming hits in first person: the player's own raised shield goes nearly black and covers much of the picture. The marker over the avatar stays when the display is turned off with `--hud off`, which spoils clean clips and may not be what a player asks for.

### Done-when
- A raised shield is lit as the rest of the body is
- With the display off no marker is drawn over the avatar, or the options say that it stays


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
A sonnet subagent finds the cause, mends it and hides the marks at "off". Then an independent review, and landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
