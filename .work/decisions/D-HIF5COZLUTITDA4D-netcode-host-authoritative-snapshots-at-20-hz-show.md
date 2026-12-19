---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are changing the battle netcode, its rate or interpolation, or what the sim may call from the C library
  - you weigh lockstep of orders against snapshots
refs:
  - core/net/snapshot.pmr
  - content/net/net.json
---

# D-HIF5COZLUTITDA4D Netcode: host-authoritative snapshots at 20 Hz, shown 66 ms behind

## Context
The owner's choice on the review sheet of 2026-12-19c (answer `netcode-model`, choice `snapshots-66ms`) after s-net measured snapshots and lockstep of orders for 8 players over a 100 ms round trip, 20 ms jitter and 1 % loss. The options passed over were snapshots at 30 Hz and lockstep of orders.

## Decision
Battles are host-authoritative: the host sends clients delta snapshots at 20 Hz, clients draw them 66 ms behind, and the own avatar is predicted locally. The shipped values are in content/net/net.json.

## Why
- It meets the 250 ms order budget: p99 233 ms over five seeds, none of 540 orders late. At the 100 ms the spike started with, snapshots missed it (p99 267 ms), because an order's delay is the sum of its stages and interpolation is the one stage that can be cut at no bandwidth cost.
- It fits the 3 Mbit/s a player with room: 0.94 Mbit/s mean, 1.68 at the worst second of five seeds. Raising the rate to 30 Hz also met the budget but costs 2.43 at the worst second and half again the host's work, for margin nobody asked for.
- It needs no bit-identical floats across machines. The Windows run showed what that costs: the sim could not use the C library's transcendentals.
- A joining or desynced client needs a full state sent anyway, which is what the snapshot codec already is.
- Lockstep's win is bandwidth (0.03 Mbit/s a player) and a host that spends almost nothing per tick. It also meets the budget, by 9 ms at p99 and 5 ms at worst against snapshots' 17 and 7, but it makes every client run the whole sim and treats a client that computes differently as a desync, not a wrong picture.

## Consequences
- The margin is thin where the link is worse: at 200 ms round trip both models are over the budget, and 66 ms leaves less room to ride out a late or lost snapshot before the client extrapolates.
- Lockstep would be the choice if the bandwidth budget fell to about 1 Mbit/s or battles grew far past 5000 agents; that would need the sim's float discipline (see the learning on C library trig) and the full-state transfer.
- The snapshot encoder and its wire limits are the contract between host and client; content that cannot fit a datagram is refused at load.
- Host sessions with loopback for single player (D-Y2CTB5SOQUWWXMAL) are unchanged.
