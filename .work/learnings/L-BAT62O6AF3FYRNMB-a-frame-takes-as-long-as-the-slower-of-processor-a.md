---
date: 2026-12-24
read_if:
  - judging or comparing frame times
  - building or running the render gate
  - running a scripted battle on two machines or two builds
refs:
  - client/render.pmr#draw
  - client/bench.pmr#report
---

# L-BAT62O6AF3FYRNMB A frame takes as long as the slower of processor and card, and its percentiles weigh the moments a build draws most

## Observation
The review of the split render gate (2026-12-24, client 07042bd) read the client's code and the gate's logs:

- The card draws one frame while the processor makes the next, up to four deep, so a frame takes as long as the slower of the two and not as long as both. In five runs of the crush on gpc21 the median frame was 15.1 to 25.3 ms, the processor's parts together 14.6 to 24.0 and the card's 4.6 to 7.3. On rob1.lan, where the card is the slower, the frame equals the card's time and the processor's 12.9 ms are not in it.
- `cpu submit` holds the wait for the card: it reads the time query of four frames before and blocks until it is there. The choice of lights, the events and the swap are in the frame but in no printed part.
- The percentiles run over frames, so a machine or a build that is quick in the quiet moments draws more of those and weighs them more. In render_gate_follow on deb15.lan one build drew about 820 frames and a faster one 2,700 of the same scene.
- In render_gate_follow the player's figure falls and the camera looks at empty grass for 23 of 59 seconds, so its median speaks of grass. The cheaper frame of 2026-12-24 took 9.6 to 3.9 ms there by the median of the frames, 13.4 to 6.7 with each second alike, and 17.9 to 10.2 in the seconds with the army in view.
- The scripted battle of render_gate_crush ends in one of two ways, by the frame rate, as the player's figure sends its input once a frame: side 1 wins at tick 1847 or side 0 at tick 1841.

## Why it matters
Adding the processor's and the card's times fails a game that holds its frame rate. The medians of two builds, or of two machines, speak of the same thing only when each second of the scene weighs alike, or when both draw the same recorded states. Two runs are of the same battle only if it ended alike.
