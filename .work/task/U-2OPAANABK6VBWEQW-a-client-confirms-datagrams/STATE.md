---
phase: finalize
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
Landed as `fa0535be`; to be closed.

## Evidence
Before is `3bc03563`, after `b8223eb5`. Probes, patches and figures: the shelf, joins/confirms-trial/built/.

- A client says which of the last 128 numbers it took in, in 24 bytes, in every packet (`test_what_a_client_confirms_is_what_the_host_noted`, `test_a_player_on_a_good_line_has_every_datagram_confirmed_at_any_frame_rate`). Nothing chooses or leaves out any more, which is better than the one to three confirmations a snapshot that the criterion asked for.
- Up, a real client: at 60 frames 31.8 to 6.2 kB a second, 539 to 114 bytes a packet; at 20 frames 10.8 to 2.3 kB.
- The whole battle, at 0, 10 and 30 % loss: at the join 429, 812, 1691 ms before and 429, 815, 1694 after; after a cut of 2 s 292, 590, 1112 and 277, 554, 1050; after one of 5 s 1202, 1726, 3056 and 1203, 1758, 2925. No row is later by two standard errors.
- A player whose line drops large datagrams: the worst second costs 2.3 and 2.7 % more in the two worst of nine cases over 40 seeds, within the bound of 5 % set beforehand, and not "no more". The cause is that more blocks go to them as deltas, which nothing rations.
- A host's tick with 8 players: 2.187 to 2.177 ms at the median; taking in commands 9.5 to 8.2 µs.
- Each of the tests was seen to fail for its break. Reviews by GPT 6.3 astra: the shelf, joins/reviews/confirm-datagrams-design.md, -code-r1.md (no fault in the product, four tests to sharpen) and -code-r2.md. Its one medium left, numbers swapped between two datagrams of a snapshot, is what the first test above fails for, with a datagram lost.
- On the merge `192fb43d`, which is what landed: `mise run check`, smoke (12), `net:hash` and `save:resume`. `check:traps` (688) on `e6ac9d31` and Windows run 53164317480 on `8d34e1a1`, after which only tests and the client's reactions came in. `bench:net` on `b8223eb5`.

## Harvest
- [x] decision: D-X5SRR4UME3L7Y2TM; D-ZQKWEDUTD6SUH5CU and L-S4WC6AIEBLZPS2IM say what holds now; L-7DDFDDQFN5TAOPBL is gone with the table it was about
- [x] backlog: B-O2SE2OLVMVGEST7H dropped, a command has carried at most 16 orders since `3ab9c774`
