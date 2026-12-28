---
created: 2026-12-28
---

# B-WLJOD52JNQ43VIC2 Sideways-slash pose follow-ups: transition jerks, bare-sword hilt stop, fork stops, and shaft-left test tightening

## Why
Leftovers gathered while delivering U-P7F76QUE26HVGLCS (task/sideways-slashes):
- Tighten test_a_shaft_held_to_guard_the_left_stands_upright_with_its_point_up in client/pose_test.pmr to assert at least one qualifying head block per body and check shaft X at y = 1.20 m; explore midpoint or shortest-arc limb blending if both_hands needs both <= 33 cm/f glide speed and 0 cm mid-glide trunk clearance.
- Bare-sword forehand stop catches near the hilt; first-person view hides most of the level slash path.
- Levy fork is seen stopping 119/125 forehands (down from 124), spear overarm after right guard reaches 38.5 cm/frame (up from 36.4), and stopped-slash follow-up transitions show brief jerks (chop within 6 frames of a rider-stopped backhand grazes own head by 4 cm; second backhand after a stopped one steps 26 cm in one frame).
- Tight 0.6 m spacing overlaps side guards and strokes by 13-16 cm (addressed later with cramped attack selection in s-contact-hits).

## Done-when
- Each retained pose polish item is either fixed with regression bounds in client/pose_test.pmr or explicitly retired after s-body-turns and s-contact-hits land.

## Notes
TODO
