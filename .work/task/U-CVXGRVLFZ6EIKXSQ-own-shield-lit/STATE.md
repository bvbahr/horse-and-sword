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
The owner's answers on the shelf's `drive-calls/2026-12-31-own-shield/own-shield.ask.json`: `shield-shade`, `blood-colour`, `sign-at-off`. Whatever they want changed is built in a worktree of its own from main, with pictures before it lands; the two redder colours tried are in the Evidence.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
The shield (measured on 08dba0bd at 1280x720 under llvmpipe, as the mean brightness of 255 of the shield's inner face):
- In the same light it is as dark in third person: 29.7 in first person and 30.5 from behind the shoulder, under a high guard at the default hour. The bound for a fault was more than 15 % below.
- The first person changes no pixel of it: drawn from the same eye with the head and nothing hidden, the picture is the same at 7:00 and at 17:45. The control, looking down at the hidden body, differs.
- The clips that raised the item were made ten minutes before 5732b897, "Let light into the gritty style's shadows". The build before it gives 17.1 and 22.1 in the same scene. The clip itself reads 9; its scene is not kept, so that rest is not explained.
- The face is dark because it is turned from the sun and has only the light from below. The own forearm reads 75 to 79. How light such a face should be is the owner's.
- Blood on the own shield reads as a nearly black hole under the crosshair. The clips had blood off.
- Not tried: a real graphics card, other styles and shields, the saddle at other hours.

The marks:
- 2fc17f08 hides them at the level "off", by a value of each level in `content/render/hud.json`. `mise run check` and `mise run smoke` passed on it. By flag, on the options screen and by the key they go and come back.
- astra's review (shelf, `drive-calls/2026-12-31-own-shield/reviews/marks-off-r1.md`): one medium, the key leaves marks and bar apart for one frame; two low, tests that would pass for the wrong reason; and a simpler way to carry the value.
- 3b04bd97 mends all four; `mise run check` and `mise run smoke` passed on it, and in a traced build marks and bar agreed on every frame shown over four presses of the key. No windowless test holds the key's order. astra's check of the mends: OK (`reviews/sheet-r1.md` there, with its review of the sheet).

Blood on gear (`stain.colour` in `content/render/blood.json`), now [0.125, 0.016, 0.013]: tried [0.21, 0.018, 0.014], "a little redder" on the sheet, and [0.30, 0.025, 0.018], "much redder". On the shaded shield the stains read 6.7, 8.5 and 10.6 of 255 beside paint at 31.1.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: find the build a clip was made with before hunting the fault it shows
- [ ] backlog: blood on the own shield reads as a hole (only if the owner wants it changed)
- [ ] backlog: the selected company's sign at "off" (only if the owner wants it gone)
