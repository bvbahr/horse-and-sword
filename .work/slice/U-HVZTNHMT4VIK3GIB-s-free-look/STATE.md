---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - The mouse turns the view without a held button, in battle
  - The player can switch between first person and third person
  - Giving orders to ground under the cursor still works in both views
---

# slice/s-free-look

## Purpose
The mouse looks freely in battle, in first and third person, so melee can later be aimed by where the player looks (M2 step 2)

## Scope
In: mouse look without a held button (the cursor captured in battle), a key to switch first and third person, ordering at the view's centre or a freed cursor, the controls card's bindings, keys and sensitivity as content.
Out: aiming melee by pitch (s-chop-thrust), the art merge (s-art-merge).

## Context & constraints
The follow camera (client/follow.pmr, D-SG57SKTC2S3BOPNM) turned on a right drag and tipped down as it zoomed out. Scripted runs (--bench, --shots) drive it from their scenarios' scripts (L-4PD26NVFJFFLTTBW), and the render gate of record stands on a path camera (D-4RELTDOUQEOXWSWY), which this slice leaves alone. Another agent changes client/served.pmr and client/main.pmr for avatar marks at the same time, so the changes there stay small.

### Origin
Promoted from backlog: B-KVL6L6OOC7KQ6LUW Free mouse look, in first person and third person

### Why
The owner wants the mouse to look freely, and both a first-person and a third-person view; melee is aimed by where the player looks, so the camera comes first.

### Done-when
- The mouse turns the view without a held button, in battle
- The player can switch between first person and third person
- Giving orders to ground under the cursor still works in both views

### Notes
From the owner's melee feel sheet (drive-calls/2026-12-20-melee-feel, telegraph-fixes): "we need to fix the camera: the mouse should be free-look and we should support first person as well as the third person perspective". Today the right drag turns the camera (s-avatar-control).


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Review of the change, then the owner's feel call on a real display: sensitivity, the orbit's pivot and start pitch, the point key, and the crosshair.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Mouse look without a button: client/controls.pmr `read` turns and tips the view by the mouse's motion while looking, and client/main.pmr `asked` captures the mouse (`sdl3::set_relative_mouse`) whenever a played run's camera follows the avatar and the point key is not held. xvfb gives no mouse motion, so this path is the owner's to try on a display; the scripted runs drive the same yaw and pitch through `turn_dps` and `pitch_dps`.
- First and third person: the switch key (content/render/controls.json `switch_view`), and a script's `switch_view` ask. Screenshots of render_gate_look under `$HAS_BUILD/U-HVZTNHMT4VIK3GIB/shots-merged/`, after main's avatar marks merged: shot-3.0s third person behind the avatar with its player mark over it, shot-5.0s first person among its own formation with neither its own body nor its own mark drawn.
- Orders in both views: render_gate_look marches its formation to the crosshair once in third person and once in first; the host acknowledged 2 of the 2 orders. The freed cursor keeps the march to the cursor (`controls::read` with `looking` false).
- `mise run check` passes; `mise run smoke` passes, with render_gate_look added to it.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: while the mouse looks, an order goes to the ground under the crosshair at the view's centre, and a held key frees the cursor to point; one aiming rule in both views, and the march to the cursor kept for picking ground off-centre
- [ ] decision: the camera behind the avatar orbits a point over its shoulder at the player's pitch, so the zoom no longer tips it down; the view's pitch is then where the player looks, which s-chop-thrust aims by
- [ ] backlog: first person sees from one eye height (follow_avatar.json `eye_above_m`), so a mounted avatar sees from a walker's eyes; the eye should come from the body the avatar rides
- [ ] learning: pomar 0.1.2: a `*mut` field of a struct passed by value reads as read-only; the parameter must be `mut` and a block's parameter `{ mut moment => }` to write through it

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 merged main's avatar marks; in first person the player's own mark is not drawn, as their own body is not
- 2026-12-20 mouse look with the cursor captured, first and third person, orders at the crosshair or the freed cursor; render_gate_look in smoke
