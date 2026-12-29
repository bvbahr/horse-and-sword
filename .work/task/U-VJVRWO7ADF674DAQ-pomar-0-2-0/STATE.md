---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-29
success_criteria:
  - The game builds and mise run check passes on pomar 0.2.0, and the pin and its digests name it
  - Each result the new rule found dropped is either used or dropped on purpose, and one that hid a fault is fixed
  - 'The battle plays the same: net:hash prints main''s hashes, and save:resume and smoke pass'
  - The optimised client and server hold the same code as with 0.1.3, or the frame and sim gates are run again and hold
  - GitHub's Linux and Windows runs pass on it
---

# task/pomar-0-2-0

## Purpose
Move the game to pomar 0.2.0, which refuses a call whose result is dropped without saying so. The owner pointed at the release on 2026-12-29.

## Scope
In: the pin and its digests, what the release's breaking changes ask of our code, the records and comments that name what 0.1.3 did, and whether our own split-line check is still needed.
Out: taking up what the release adds (unchecked slices, new maps, `pomar test --failed`), which is judged in the backlog, and filing reports upstream, which is the owner's (B-SW7ZGT6S6AWHW3MX).

## Context & constraints
- 0.2.0 refuses 61 lines of main at d6ec337b at first check, all results dropped without saying so; errors stop the later checks, so more may follow.
- Open branches get the new pin when main is brought into them, and with it the same errors in the code they add.
- `slice/s-fast-commits` changes the check tasks at the same time, so this task leaves them alone.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Land once the client and dev suites have passed on the merged code, then wait for GitHub's Linux and Windows runs.

## Evidence
- Builds: `1dc5ccf7` moves the pin and its digests, which match the release's. With main merged in, `pomar check --deny-warnings` is clean for Linux, Windows and macOS.
- Dropped results: of 61, 59 are dropped on purpose, and two tests that hid a refused datagram now assert that it is taken. An independent reviewer went through them and found no fault in the code; its three remarks on a comment and two records are dealt with in `1823e3d0`. The merge brought one more line of the kind, dropped on purpose as before.
- Same battle, on `8908fee0`: `net:hash` prints the hashes that main's code gives on 0.1.3, at 1 thread and at 4; `save:resume` and `smoke` pass.
- Speed: the optimised programs differ from 0.1.3's, so both gates ran on 0.2.0 and hold (`bench/results/gate.jsonl`). The same code built by both compilers takes the same time: on rob1, `render-gate-follow` measures 10.94 ms at p50 either way; on deb38, two rounds of the sim benches differ by no more than their own spread.

## Harvest
- [ ] backlog: whether `toolchain/check-line-starts.sh` can go, now that the compiler refuses the lines it looks for
- [ ] backlog: what 0.2.0 offers us: `std/hash::siphash24` for `core/net/cookie.pmr`, SHA-256 from `std/crypto` for `client/ui/font.pmr`, `pomar test --failed` and `--slowest` for the check tasks, `std/prop` for the random-bytes test, `unchecked()` slices for `core/battle/sim.pmr`
- [ ] backlog: `client/display.pmr` ignores a refused vsync setting
