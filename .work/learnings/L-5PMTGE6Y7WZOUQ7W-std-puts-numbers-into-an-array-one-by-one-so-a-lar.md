---
date: 2026-12-26
read_if:
  - code puts many numbers into bytes between two ticks
  - you look for why a save, a snapshot or a replay is slow to make
refs:
  - core/bytes.pmr#put_as_held
---

# L-5PMTGE6Y7WZOUQ7W std puts numbers into an array one by one, so a large column is copied whole

## Observation
pomar's `std` puts numbers into a growing array one element at a time, with a check on each, and so does `Array.extend`: about 1.5 ns a byte on deb19. For the 3.5 MB of a large battle's save that was 5.5 ms on the host's thread; copied column by column the same bytes take 1.1 ms (2026-12-25).

## Why it matters
The first guesses for a slow save were new memory and the disk, and both were wrong. Code that puts whole columns between two ticks is better off copying them whole; code that puts a few numbers has nothing to gain.
