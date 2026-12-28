---
created: 2026-12-26
---

# B-MBNJ5NUIOZLAVBGD The server says in its closing lines how long its saves held the battle

## Why
How long a save holds the battle is said only save by save, with one decimal, so a check on it has to be read out of a server's log by hand. Nothing would notice if it grew again.

## Done-when
- A server's closing lines say how long its saves held it, at the middle, at p99 and at worst, beside its tick times

## Notes
From U-PWPU2GP2WL6FD7KW, where it was 1.1 ms at p99 for 5,000 soldiers on deb19 against a bound of 2.5. The bench gate could then read it from a short run that saves every second.
