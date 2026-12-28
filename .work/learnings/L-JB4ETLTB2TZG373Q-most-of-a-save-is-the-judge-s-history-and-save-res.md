---
date: 2026-12-26
read_if:
  - you change how many ticks of history the judge keeps or a save holds
refs:
  - core/net/rewind.pmr#put
---

# L-JB4ETLTB2TZG373Q Most of a save is the judge's history, and save:resume cannot tell whether it is long enough

## Observation
Of a large battle's save of 3.5 MB, 3 MB are the judge's history of the last 37 ticks. By reading the judge about 17 ticks should do. With a save cut to 17 every tick after the resume was the uninterrupted run's, but a save made 6 ticks later was not, the same again at 30 and 300. With one cut to 4, surely too few, every tick was the same as well.

## Why it matters
`save:resume` does not tell a history that is long enough from one that is too short, so a shorter one cannot be shown right by it alone. It would also part from the uninterrupted run's bytes just after a resume. The whole history stays because its cost is met, not because all of it is known to be needed.
