---
date: 2026-12-27
read_if:
  - you judge a speed change by one phase or by a single run of the tick
  - a change that adds no work makes the tick a few percent slower, or a p99 jumps
refs:
  - mise-tasks/bench/gate
  - core/battle/sim.pmr#Push.from_overlaps
---

# L-LY3C7TPTHFZR75XU Performance (our design): build layout alone moves steer by up to 0.35 ms

## Observation
Between builds of the same steer code on deb19, build layout alone moved the steer phase by 0.2 to 0.35 ms on the crush.

On deb38.lan `Push.from_overlaps` alone made the crush on one thread 7 % slower or not, by where the linker had put it. It is slow where its jumps end on a 32-byte line, and the next merge moved it back.

The p99 there says nothing while others are at work: with 4 threads the slowest is waited for, and it went from 1.5 to 5 ms in the old and the new program alike.

## Why it matters
A change to another phase looks better or worse by that much for no reason of its own. Judge it by its own phase, and the whole tick only by bench:gate.

Building both sides with `-falign-functions=64` tells the change from its place, and so does counting instructions. On deb38.lan that flag alone leaves both sides equally slow, by a tenth of a crush tick; with `-mbranches-within-32B-boundaries` beside it both are as quick as in the lucky place. For a p99, run one of the two programs a second time as a control, and note beside each run what others used.
