---
date: 2026-12-19
read_if:
  - passing blocks as callbacks; frame loops that can fail; own values held across a block
refs:
  - client/main.pmr#show_battle
---

# L-NVI7BF6VVCABPI4V A return inside a #block argument leaves the function the block is written in

## Observation
A frame loop can take its feed as a block and still fail its caller, but the caller may hold no own value across the block; that is why the hosted run is split into show_battle, watch and follow.

The function that takes the block is not guarded so. If it holds an own value while it runs the block, and the block returns, whatever stands after the block in it is skipped, the use of that value too: a file stays open, a lock held. The compiler (pomar 0.2.0) says nothing. A small program of its own shows it, with the block run directly and through a second such function.

## Why it matters
Language semantics to know before designing callback-heavy code. A function that takes a block should borrow what must be closed and leave the closing to its caller. Where the program goes on after a failure, as from a battle back to the start screen, a skipped end no longer shows at once, since the process does not clean up behind it: threads and sockets pile up. There the block keeps its error and ends as usual, and the error is given once the call has returned.
