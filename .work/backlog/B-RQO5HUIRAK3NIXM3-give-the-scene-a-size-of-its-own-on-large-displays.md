---
created: 2026-12-25
---

# B-RQO5HUIRAK3NIXM3 Give the scene a size of its own on large displays, and judge its lines there

## Why
A played window now fills the display, and a 4K one takes four times the pixels. On gpc21 (RTX 3080 Ti, load 14 to 19) the card's time for render-gate-crush was 7.29 ms at the median and 14.61 at p99 at 3840x2160, against 4.40 and 7.98 at 1920x1080: almost no room under 16.7 ms on a card stronger than most players'. The ink's outline is one pixel thick, and grain and hatching go by the pixel, so all three look finer there than in the pictures the owner judged.

## Done-when
- A player on a 4K display with a middling card keeps 60 fps in the thick of the battle
- The owner has judged ink, grain and hatching at 4K

## Notes
From U-J6YUO5JNI74I3YRN. The scene's targets have a size of their own since then, apart from the frame's and the interface's, so a scale for the scene alone is a small step (client/render.pmr#fit). A minimised client goes on drawing at full speed, which is as easily spared.
