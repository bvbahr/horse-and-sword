---
status: accepted
date: 2026-12-31
read_if:
  - you change the C compiler or its flags
  - a hot loop is slower on a Skylake processor than its work explains
refs:
  - toolchain/env.sh
  - core/battle/sim.pmr#Push.from_overlaps
---

# D-LESMAODBS5RTEZ4F Linux builds do not use clang's flag that keeps jumps off 32-byte lines

## Context
Processors of Intel's Skylake family run a loop up to a tenth slower when its jumps end on a 32-byte line, which is the linker's luck. clang has a flag, `-mbranches-within-32B-boundaries`, that keeps jumps off those lines. deb38.lan, deb19.lan and rob1.lan are all of that family; gpc21 is not.

## Decision
Linux builds do not use the flag.

## Why
It was to be taken if it made the crush quicker and no bench on any host more than 1 % slower at the median. On deb38.lan it wins a tenth: the crush goes from 3.38 to 3.03 ms a tick and co-op from 1.33 to 1.19. On gpc21, which has nothing to win, co-op becomes about 4 % slower, in nine rounds of ten; the crush there shows no difference that stands out from the noise. The client on rob1.lan is the same within 1 %. Processors made since do not have the fault, and on deb38.lan the crush is at half the gate without the flag.

`-falign-functions=64` beside it changes nothing that counts.

## Consequences
A tick on our Skylake hosts still moves by up to a tenth with the linker's luck (L-LY3C7TPTHFZR75XU): compare speeds there on builds with both flags, given through `CC`, and take the gate's figures as the dearer end of what players see. Why co-op slows on gpc21 is not known; whoever finds out, or needs the tenth on old processors, can look at this again. The flag and its test are in `01ffee18`, taken back by `6c2eeee7`.
