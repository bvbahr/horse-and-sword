---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - One snapshot's blocks share datagrams up to wire.datagram_bytes whatever their baselines or gaps between them, and a lost datagram still costs only the blocks it carried
  - Datagrams per snapshot at p50 in a coop battle of 5,000 fall from 34 to a handful, and bytes on the wire do not rise, shown by the host's report before and after
  - bench:net stays within its order and bandwidth budgets with 1 % loss, and the host's encode time stays within its budget
  - A damaged or foreign datagram is still refused and leaves the history as it was
---

# task/t-pack-snapshots

## Purpose
A snapshot goes to each client as 34 datagrams of about 80 bytes at p50, up to 40, because blocks with different baselines cannot share one. On Wi-Fi each datagram costs airtime, and the owner's client got its snapshots up to 172 ms apart. Fill datagrams to their budget instead.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Before is 05f6e06, after is this unit's commit. All on gpc21, which is not a reference host and was shared with other
work, so the host times are indications.

- Shared datagrams, a loss costing only its own blocks, a damaged one refused whole: core/net/snapshot_test.pmr
  (`test_blocks_of_any_baseline_share_datagrams_each_costing_only_its_own`), with the damaged, foreign and random-bytes
  tests beside it. `mise run check` passes.
- The host's own report, an optimised host and client over loopback for 2,290 ticks (the clash is at tick 1698),
  three runs each:

  | host seat 0, per snapshot | before | after |
  |---|---|---|
  | datagrams p50 / p99 / worst | 33-34 / 35 / 40 | 1 / 4-5 / 16 |
  | payload bytes p50 / p99 / worst | 1059-1111 / 3959-4463 / 19062 | 647-727 / 3839-5087 / 18709 |
  | wire bytes p50 / p99 / worst | 2199-2239 / 4975-5503 / 20422 | 681-761 / 4239-5247 / 19253 |
  | encode p50 / p99 ms | 0.29-0.47 / 0.68-1.26 | 0.31-0.48 / 0.76-2.48 |

  The after run with p99 2.48 ms ran at a load average above 20; the other two gave 0.81 and 0.76.
- `mise run bench:net`, 8 players, 1 % loss, before to after: mean 0.721 to 0.503 Mbit/s, worst second 1.003 to 0.798
  (budget 3), header share 34.7 to 4.1 %, orders p99 223 to 244 ms with 0 to 1 of 108 late, so the bench now prints
  OVER for them. Five players: 0.553 to 0.358 Mbit/s, order p99 234 to 257 ms.
- **Not met as written: the order budget.** `--seeds 5` pooled, 540 orders: p99 246 to 251 ms (budget 250), late 2 to 6.
  The same with loss 0: 243 to 247; with jitter 0: 231 to 231; with neither: 230 to 230. The simulated link draws each
  datagram's jitter and loss on its own, so a formation sent in many datagrams showed with the earliest of them.
- `mise run bench:net -- --model melee --scenario melee --seeds 5` is unchanged but for tenths of a millisecond.
- `mise run smoke`, `net:hash` (0x657a9f6485ec381b at tick 1200, 1 and 4 threads) and `save:resume` pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: L-P7EOVJCQ5HU5TVP5 is out of date; replace it: blocks share datagrams whatever their baselines, headers
  are about 4 % of the bytes, and what a lost datagram costs is now up to 1,200 bytes of blocks.
- [ ] learning: the simulated link's per-datagram jitter and loss favour a model that sends many datagrams in order
  delay (core/net/link.pmr), which a Wi-Fi burst does not bear out.
- [ ] backlog: B-5I4LN2D23MH7D6K4 weighs more now that datagrams are normally full (no MTU-safe ceiling yet).
