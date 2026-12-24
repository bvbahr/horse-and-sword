---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - Content whose moves can go beyond what the culling allows, or a style whose sun does not stand above the ground, is refused as it loads, or the reach is taken from the content
  - A scenario whose seats command formations of different sides is refused as it loads, and the refusal names both seats
  - All content that ships still loads
---

# task/content-the-game-cannot-show-is-refused

## Purpose
The game ships as mod packs (D-IXVTAKKSGLMVXCRF), and content that breaks a rule of the code is to fail as it loads, with a reason. Three things load without a word today and show only in play: bodies that vanish at the edge of the view, a sun under the ground, and a battle whose players stand on both sides.

## Scope
In:
- what a body's moves may reach against the room the culling leaves them (client/pose.pmr#reach_of, `MOVES_BY_M`): pose shifts, the gait, the idle motions, the wind, and what a mount adds to its rider;
- the height of the sun, or of the moon where it casts the shadow, in the styles and the atmosphere's hours;
- the sides of a scenario's seats (core/battle/content.pmr#give_commands), promoted from B-Q2I65EWLH6BJAZ5Z.

Out:
- the culling itself and what it saves; how any shipped content looks.

## Context & constraints
- The game is co-op only (D-56PH74KVVMEHJP6V). Blows between players are timed by when they land, not by when they were seen, so a battle with players on both sides runs by rules nobody made for it.
- The reach of the fallen already takes in what `corpses.json` throws them by (client/pose.pmr#flung_by).
- Taking the reach from the content is as good as refusing it, if it costs no frame time and no body is drawn needlessly.
- The branch fluid-formations, which waits for the owner, changes core/battle/content.pmr; keep the change small there.

### Origin
Promoted from backlog: B-H4EMPFGKAAPZJAX7 Nothing holds content to the reach that leaves bodies out of view unposed

### Why
A body out of view is not posed when neither it nor its shadow can show, and how far it may reach is its shape plus 3 m for its moves (`MOVES_BY_M`). No content is held to that: a limb may shift by 2 m an axis, a corpse be thrown 10 m and a bob rise 1 m, and it loads without a word. A sun at or under the horizon would sweep the shadow the wrong way. Today's content uses 2.5 mm of the 3 m and its lowest sun stands at 0.28, so nothing shows; a mod could make bodies vanish at the edge of the view.

### Done-when
- Content whose moves can go beyond what the culling allows, or a style whose sun does not stand above the ground, is refused as it loads, or the reach is taken from the content

### Notes
TODO


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
