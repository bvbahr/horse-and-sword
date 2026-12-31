---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent2's lead
created: 2026-12-29
success_criteria:
  - A watcher tells a hit from a stopped blow and from a miss by the bodies alone, in first and third person
  - The owner has said that the flashes may go
  - A big battle still holds its frame limits (D-BL4EQ7G7ZG3F3M3I)
---

# slice/s-body-reactions

## Purpose
Make every melee hit and stopped blow read directly from the fighters' bodies in first and third person (with gore off as well as on) so the owner can retire the placeholder result flashes before M2's playtest while holding 5,000-agent frame and net budgets.

## Scope
In: Hybrid reaction signal transport (6-bit sticky-latched snapshot `react` + low-latency `fight::Down` `Verdict.victim` / packed `Struck.aim` / PvP `Struck`), client `served`/`observer` edge-triggering and deduplication, standalone moddable `content/render/reactions.json`, post-layer upper-body/head/shield/weapon kinematics in `client/pose.pmr` (covering all 24 humanoid bodies, mounted `trunk_yaw`, bearer banner damping, `stand_again` death continuity, 1P near-plane clearance, and `reach_of` culling proof), filmed 1P/3P (gore OFF & ON) owner review clips including optional 1P hit camera-kick comparison, and owner-gated retirement of the approved result flash surface(s).
Out: Combat sound (deferred after M2 playtest per owner answer `react-first: bodies-first`), gameplay/verdict rule changes, or `poses.json` / `dev/fit_arms` / `forms.pmr` schema churn.

## Context & constraints
- Design & measurement report: `/scratch/agent1/horse-and-sword/scratch/s-body-reactions-plan/REPORT.md`.
- Cornerstone `D-IXVTAKKSGLMVXCRF`: content holds values (`content/render/reactions.json`), code holds mechanisms.
- `D-XA3RHNWSWGJBM7UD`: third person tells a blow by the bodies alone; the signs at the crosshair in first person stay until there is sound (the owner, drive-calls/2026-12-30-hits-on-bodies).
- `D-PVTOV3P2MKUUD6FJ`: gore can be toggled off, so body reactions alone must distinguish Hit vs Blocked vs Miss with gore OFF.
- `D-FGZVB444O5T66XOK`, `L-WVA6SLHCGAFXVGKN`, `D-2SOAG5C5F64A75TA`, `D-HOOPSH2WKQNBULBC`, `D-D3CZHTVLYVZBNKB2`, `D-T35VGH4NM46SFMPL`, `L-5REH3S6WUC66HPSC`, `D-BL4EQ7G7ZG3F3M3I`.

### Origin
Promoted from backlog: B-VIBGCA6F5CZFJUB4 Bodies react to a hit and to a stopped blow

### Why
A man who is struck does not flinch, a shield that stops a blow does not give, and there is no sound, so a blow's result reads only from small flashes over the player's head. The flashes are to go once bodies and sound carry it, and nothing was planned that does.

### Done-when
- A watcher tells a hit from a stopped blow and from a miss by the bodies alone, in first and third person
- The owner has said that the flashes may go
- A big battle still holds its frame limits (D-BL4EQ7G7ZG3F3M3I)

### Notes
- Whether it comes before M2's playtest is the owner's to say: a question for the next sheet.
- Best after the slashes, the turning body and the step back are on main, since all pose the same bodies.
- Asked on drive-calls/2026-12-26g-spear-and-blow, question react-first.
- Owner answered bodies-first (2026-12-27, drive-calls/2026-12-26g-spear-and-blow, react-first): bodies react to hits and stopped blows before M2 playtest; sound later. Comes after slashes, turning body, and step back.


## Next
All steps are on main. Left is the owner's word on whether a hit in a press is clear enough without the marks, now that the camera starts nearer; it goes on the next sheet. Then this closes.
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- The owner on drive-calls/2026-12-30-hits-on-bodies (2026-12-31): `bodies-read: keep`; the marks over the soldier in third person go and the camera comes nearer (`closer-camera`); the signs at the crosshair in first person stay until there is sound (`until-sound`).
- Frame gate with all of it in (`fc5dccdb`), p50 / p99 in ms against 16.67 / 33.30: render-tiered 3.40 / 7.65, render-gate-follow 8.44 / 16.10, render-gate-crush 9.48 / 20.79.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
