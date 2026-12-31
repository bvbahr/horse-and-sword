---
date: 2026-12-26
read_if:
  - you time the graphics card, or have the game go by its time
refs:
  - client/scene_size.pmr#judge
---

# L-BM6U7JG3HRE555LW A card that saves power hides its room, so its time means little below a full load

## Observation
A graphics card that saves power lowers its clock until it is almost busy. The time it takes for a frame then says how slowly it runs, not how much room it has: the same scene took 7 ms at one load of the processor and twice that at another, and an even load had the card rest at half its clock with frames just under late.

A count of late stretches in a row is blind in the same place: late frames that come sparsely never fill it, and yet the player sees them all.

## Why it matters
A time of the card is worth comparing only near its full load or at a clock that is known. A rule that goes by it has to try, and to add up what is late, rather than wait for a clear sign. Two runs on one card disturb each other in the same way, so look who else is on it before and during a run that is timed. On gpc21, whose processor is always loaded, a frame at 1920x1080 leaves the card waiting: medians of one scene lay up to 45 % apart between rounds, either way. At 3840x2160 with the clock written down beside each run, the same comparison came out alike three times.
