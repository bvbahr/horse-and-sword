---
created: 2026-12-19
---

# B-U63P6EYI5IWTOJGY Spread the campaign daily tick over frames or off the frame thread

## Why
The campaign's daily tick costs more than one frame's 2 ms budget when it lands on a single frame, so the map would stutter once a day.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From U-YXL6UXBTDOJOZX52: the tick costs 2.5 to 3.1 ms on its frame, over the 2 ms frame budget (the frame that runs it takes 2.2 ms p50); the day's rules land on one frame unless the host spreads them.
