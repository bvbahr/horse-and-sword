---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - the host remembers which blocks each datagram held, and a client confirms datagrams, 1 to 3 a snapshot
  - bytes and packets up are shown before and after for a real client
  - A player has the whole battle as soon as today, at the join, after a cut, and on a line that loses up to three datagrams in ten
  - A player whose line drops large datagrams costs the host no more than today
  - Each has a test that fails without the change, and a host's tick costs no more than before
  - An independent review leaves nothing at medium or above, and mise run check and check:traps pass on the merged code
---

# task/a-client-confirms-datagrams

## Purpose
Every friend who plays spends about 32 kB a second of upload to say what arrived, on the same Wi-Fi that brings the battle, and on a weak computer some of it is still never said, which the host reads as loss. What arrived can be said in a few bytes.

## Scope
In: how a client confirms snapshots, and what the host remembers for it (`core/net/snapshot.pmr`, `core/net/uplink.pmr`). The version in `core/net/handshake.pmr` goes up.
Out: what goes into a snapshot, and when. How often a client speaks. Smaller datagrams for a line that drops large ones.

## Context & constraints
- From B-T5JI6WSLC3UPJU4J, found by the review of U-YVMVIS7AAPZB6MBU: a snapshot owes about 33 confirmations, one for each run of blocks, each said three times, so every command goes out full with 64 of them, about 480 bytes.
- D-ZQKWEDUTD6SUH5CU and L-S4WC6AIEBLZPS2IM: what is never confirmed counts as lost, so a trial goes through the client's own packets, at low frame rates too. Probes and figures of today: joins/deaf-player-trial/ on the shelf.
- D-5EHJMYBNWY2UI3IH and D-VLJP2HYTE7DP36G7 hold.
- Design by an opus subagent, code by a sonnet subagent, both at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
A sonnet coder builds the design, which GPT 6.3 astra has reviewed (shelf, joins/reviews/confirm-datagrams-design.md): nothing wrong in it, two gaps in what the trial showed of a cut, which the build has to measure. Then a review of the code, mise run check and check:traps, a Windows run, land.

## Evidence

## Harvest
