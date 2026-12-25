---
date: 2026-12-24
read_if:
  - choosing a machine for the render gate
  - running a benchmark on rob1.lan
  - measuring whether a change makes the client slower
refs:
  - content/bench/hosts.json
---

# L-LMYAORUVHO3EOSPP rob1.lan measures the client's processor work and shows whether a change draws slower, but cannot judge a whole frame

## Observation
On 2026-12-24 the client of 07042bd ran the render gate's scenes on rob1.lan (Core i7-6820HQ, a mobile Radeon, Venus XTX, that Mesa calls VERDE, load under 0.7), 5,000 soldiers, tiered detail, the game's usual style. Milliseconds, median / p99; gpc21's column is the span of five runs of the same client on 2026-12-23, busy as always.

| Scene | Size | Graphics card, rob1 | Graphics card, gpc21 | Feed + pose, rob1 |
|---|---|---|---|---|
| crush | 1920x1080 | 68.7 / 170.4 and 68.9 / 170.9 | 4.6 to 7.3 / 9.9 to 18.6 | 4.7 + 7.7 / 7.5 + 15.0 |
| crush | 1280x720 | 45.5 / 113.5 | | 4.3 + 7.3 / 6.3 + 14.6 |
| crush | 960x540 | 35.3 / 92.5 | | 4.0 + 7.4 / 5.9 + 15.1 |
| crush | 640x360 | 25.7 / 78.1 | | 3.9 + 7.0 / 5.8 + 14.9 |
| crush | 320x180 | 19.1 / 69.5 | | 3.7 + 6.9 / 5.5 + 14.5 |
| follow | 1920x1080 | 40.6 / 130.3 | 1.7 to 3.5 / 7.4 to 15.1 | 4.4 + 5.6 / 8.4 + 14.8 |
| melee | 1920x1080 | 72.4 / 74.7 | 2.2 to 7.2 / 3.6 to 9.5 | 1.0 + 2.5 / 1.3 + 2.8 |
| gore | 1920x1080 | 36.4 / 40.5 | 1.0 to 1.8 / 1.1 to 4.9 | 0.1 + 1.0 / 0.1 + 1.1 |
| bench | 1920x1080 | 35.1 / 53.9 | 1.2 to 4.2 / 4.2 to 7.6 | 0.5 + 1.8 / 0.7 + 3.9 |

The client of 3121780, with the cheaper frame, two runs a scene on the same day: feed + pose + upload 3.7 + 7.6 + 0.4 / 5.0 + 13.2 + 1.7 in the crush and 3.5 + 1.6 + 0.0 / 5.2 + 7.1 + 0.8 in the follow scene. What the processor does while it submits is not in these figures.

Two runs of the crush lie within 0.4 % of each other. Near bodies draw in the usual style, where deb15.lan's driver waits for ever. Gore and bench were cut off after 100 s.

## Why it matters
Even at 320x180 rob1 does not draw the crush within 16.67 ms, so it cannot judge a whole frame. It can judge the processor's part, which hardly depends on the picture's size, and it shows in one run whether a change draws slower. The graphics card's part belongs to gpc21, whose load never brought it over the limit.

rob1 is the measuring machine of another project: hold `flock /home/agent1/scratch/mork/rob1.lock` for each run, on its own, and build nothing there; copy the client and its content over.
