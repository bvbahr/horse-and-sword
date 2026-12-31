---
created: 2026-12-31
---

# B-AOJRXZKHPYX5OO5V Keep the battle's hot loops quick wherever the linker puts them

## Why
A hot loop of the battle runs 7 % slower or not by where the linker happens to put it, so any change can cost 0.25 ms a tick on deb38.lan for no reason of its own.

## Done-when
- Release builds for x86-64 use clang's `-mbranches-within-32B-boundaries`, or a measurement says why not.
- The battle, the client and a second processor were measured with and without it.

## Notes
In 4 to 5 runs each on deb38.lan the flag was quicker than even the lucky place: crush with 1 thread 3.03 ms a tick against 3.12, with 4 threads 1.19 against 1.29, co-op 1.71 against 1.79, for 1.8 % more code. It is one flag in `default_cc` of `toolchain/env.sh`; clang refuses it for other processors. Every release build changes with it.
- On main 7fece2bd (deb38.lan, 1 thread, medians of 5): with -falign-functions=64 and this flag the crush goes from 3.37 to 3.04 ms a tick and co-op from 1.32 to 1.20, the digests the same; -falign-functions=64 alone makes every build equally slow (2.23 against 2.01 ms with both, on 60b21c75), so this flag is the one that wins. Whether it needs the other beside it was not tried on today's main.
