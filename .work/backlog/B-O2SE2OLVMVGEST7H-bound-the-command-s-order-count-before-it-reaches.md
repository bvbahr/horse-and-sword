---
created: 2026-12-20
---

# B-O2SE2OLVMVGEST7H Bound the command's order count before it reaches a byte

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From s-art-merge: core/net/uplink.pmr writes the count of unacknowledged orders as a byte with no cap, and client/command.pmr keeps every unacknowledged order, so more than 255 during a long stall would panic encode. Out of reach at human speed within net.json's 5 s silence, but nothing in the code bounds it. Acks are already bounded (take_acks, at most 64).
