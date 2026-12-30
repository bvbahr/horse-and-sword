---
date: 2026-12-30
read_if:
  - changing fight_code Down datagram limits or Seat queue sizes
refs:
  - core/net/fight.pmr#PENDING_STRIKES_MOST
  - core/net/fight_code.pmr#STRIKES_MOST
  - core/net/fight.pmr#encode_down
---

# L-BK7SLUTTTXLURGPG Keep authoritative combat queues separate from wire datagram caps

## Observation
Tightening `fight_code::STRIKES_MOST` from 64 to 52 to keep worst-case `Down` datagrams under the 1200-byte MTU budget accidentally shrank `Seat.strikes` and `fight::get` waiting-blow bounds when both queues shared the wire constant, while `encode_down` and `Down.decode` still allowed up to 255 entries.

## Why it matters
Evicting authoritative unjudged incoming blows silently drops damage, block, and victim reaction rulings before `judge_strikes` runs. Wire MTU tightening must only bound the outgoing told queue (`TOLD_MOST`) and wire codec caps fail-closed, keeping `PENDING_STRIKES_MOST` independent and chunking loopback test senders by `fight_code::STRIKES_MOST`.
