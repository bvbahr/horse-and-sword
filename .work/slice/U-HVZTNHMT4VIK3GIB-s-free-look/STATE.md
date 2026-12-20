---
phase: finalize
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
Waits on the owner's word on the shoulder and far views (drive-calls/2026-12-20k-spectate, http://10.11.1.21:8766/_/s/nxxkzopqcs). Then harvest and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Mouse look without a button: client/controls.pmr `read` turns and tips the view by the mouse's motion while looking, and client/main.pmr `asked` captures the mouse (`sdl3::set_relative_mouse`) whenever a played run's camera follows the avatar and the point key is not held. xvfb gives no mouse motion, so this path is the owner's to try on a display; the scripted runs drive the same yaw and pitch through `turn_dps` and `pitch_dps`.
- First and third person: the switch key (content/render/controls.json `switch_view`), and a script's `switch_view` ask. Screenshots of render_gate_look under `$HAS_BUILD/U-HVZTNHMT4VIK3GIB/shots-merged/`, after main's avatar marks merged: shot-3.0s third person behind the avatar with its player mark over it, shot-5.0s first person among its own formation with neither its own body nor its own mark drawn.
- The far zoom is still the command view (D-4V36OLH2HLC3LFL4): toward the far end the point turned about rises and the view tips down by the zoom's tilt (follow_avatar.json `above_m`, `tilt_deg`), added to the player's own pitch, which alone is the gaze given back for aiming. The rise and tilt come in late in the zoom, so the start view stays over the shoulder (shot-3.0s). The player's pitch is held where the tilt added to it stays within the pitch's range, so the view's clamp never swallows mouse motion and the gaze is what is seen. The defaults put the eye about 85 m up looking 57° down at the start pitch, as the old far view. Shots under `$HAS_BUILD/U-HVZTNHMT4VIK3GIB/shots-review/`: shot-11.0s at the far end with the formation and its new flag in view, shot-9.0s halfway out still behind the shoulder.
- Orders in both views and from the far view: render_gate_look marches its formation to the crosshair in third person, in first, and at the far end; the host acknowledged 3 of the 3 orders. A scripted run now fails (`OrdersLost`) when an order it asked for was not given; orders still in flight at its end do not count, as smoke's short runs can end before the host's acknowledgement. The freed cursor keeps the march to the cursor (`controls::read` with `looking` false).
- The frame the cursor is captured or freed in does not look, as its motion was made under the other (`controls::read` `switched`).
- In first person the plate over the player's own soldier in a selected formation is not drawn either. The avatar's own fight marks stay: they stand 2.3–3.75 m up over a 1.62 m eye, above the view's top edge at level, so they do not clutter (shots-merged/shot-5.0s shows only the march flag near the eye); that they are out of sight in first person is the backlog item below.
- The follow camera's scripted runs (render_gate_follow, ai_battle, render_gate_command, render_gate_look) now see from another place and draw the crosshair, so their shots and frame figures are not comparable with records made before this slice; the gate of record stands on a path camera and is unchanged.
- `mise run check` passes; `mise run smoke` passes, with render_gate_look added to it.
- Merged 4e0809e after an Opus review, one fix round and a verification. check (32 tests), smoke, net:hash and save:resume pass on merged main (gpc21:/scratch/agent2/horse-and-sword/U-HVZTNHMT4VIK3GIB/merged-checks.log). Real-mouse feel (criterion 1) needs the owner on a real display.
- Owner's feel call (drive-calls/2026-12-20j-free-look): ticked shoulder and far-view (asked what to change); two-finger trackpad scrolling does not zoom; the freed cursor should start at the crosshair; the dead player should choose a soldier or a free camera (WASD, Space up, C down), which became s-spectate.
- Fix round, trackpad: the window layer's poll (vendor/sdl3 `poll`, in the pinned compiler's library) reads a wheel event's `integer_y`, which SDL added in 3.2.12: the bindings are generated from the 3.4.2 headers, while this host runs SDL 3.2.10 (dpkg `libsdl3-0 3.2.10+ds-1`; its `SDL_MouseWheelEvent` ends at `mouse_y`, byte 44, and the binding reads byte 48), so the poll reads past the event. That, not whole-step rounding alone, is why nothing zoomed here; the owner's laptop may differ in SDL version, and the float `y` is right on every version. client/scroll.pmr takes the wheel events from the queue before each poll and sums their float `wheel_y`; client/stage.pmr hands the sum to the feed as `Moment.scrolled`, and `controls::read` zooms by it. client/scroll_test.pmr pushes four quarter steps and a notch through SDL's queue and reads two steps; `pomar test client` is part of check:static. A mouse notch is 1.0, so its zoom per step is unchanged. Real trackpad feel is the owner's to try.
- Fix round, cursor: when the point key frees the cursor, `controls::centre_cursor` warps it to the window's centre, the crosshair, in the frame the capture is released (client/main.pmr `asked`). xvfb cannot show it; the owner's to try on a display.
- Owner on drive-calls/2026-12-20k-spectate: views 'fine-now' (both views fine with the trackpad zoom working); the first feel sheet's only other asks were trackpad zoom and the cursor at the crosshair, both merged.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: while the mouse looks, an order goes to the ground under the crosshair at the view's centre, and a held key frees the cursor to point; one aiming rule in both views, and the march to the cursor kept for picking ground off-centre
- [x] decision: the camera behind the avatar orbits a point over its shoulder at the player's pitch, plus a tilt that, with the point's rise, comes in late in the zoom (as the square of the share of distance run out), so the views close in stay over the shoulder and the far end looks down on the formations; the gaze s-chop-thrust aims by is the player's pitch without the tilt
- [x] backlog: first person sees from one eye height (follow_avatar.json `eye_above_m`), so a mounted avatar sees from a walker's eyes; the eye should come from the body the avatar rides
- [x] backlog: in first person the avatar's own blow, guard and struck marks stand over its head, out of sight; first-person melee needs its own telegraph in view
- [x] learning: the pinned pomar's sdl3 binding comes from SDL 3.4.2 headers but the host's runtime is 3.2.10, so fields added later (`wheel_integer_y`, 3.2.12) read past the event and `GlWindow.wheel` never counts; read the float `wheel_y` from the event queue before the window's poll, as every version has it. Not measured: what the poll actually reads past the event.
- [x] backlog: report upstream to pomar (the owner files it): facts for the report: pomarlang 0.1.2 `vendor/sdl3.pmr` is generated from SDL 3.4.2 and `poll` adds `wheel_integer_y(&event)` (offset 48) to `GlWindow.wheel`; on SDL 3.2.10 (Debian 13 `libsdl3-0 3.2.10+ds-1`) `SDL_MouseWheelEvent` ends at 44 bytes, so the read is outside the event; `GlWindow` offers no float wheel, so a trackpad's fractional scrolling is lost even on 3.4. Wanted: the float `y` summed in `GlWindow`, or the bindings kept to the runtime's version
- [x] learning: pomar 0.1.2: a `*mut` field of a struct passed by value reads as read-only; the parameter must be `mut` and a block's parameter `{ mut moment => }` to write through it

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 merged main's avatar marks; in first person the player's own mark is not drawn, as their own body is not
- 2026-12-20 mouse look with the cursor captured, first and third person, orders at the crosshair or the freed cursor; render_gate_look in smoke
- 2026-12-20 review fixes: far zoom tips down again, no look on the capture frame, own plate hidden in first person, scripted runs fail on lost orders, Gaze in camera and Chase built from its Follow
- 2026-12-20 the far zoom's rise and tilt come in late, the player's pitch is held so the tilted view never clamps, and only orders not given fail a scripted run
- 2026-12-20 fix round: trackpad scrolling zooms by the wheel events' fractions, a freed cursor starts at the crosshair
- 2026-12-20 phase execute → finalize
