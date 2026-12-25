---
created: 2026-12-20
---

# B-ZKFYLQWY6ML4LXL5 The UDP session layer's internet-play parts: anti-flood cookie, a budget for `hear`, encryption

## Why
M1's slices build the rest of the session layer (D-UMJTEI2HUZCMKOKL). What waits is what only matters once the host listens beyond friends on a LAN, which is internet play (B-665L75EVPCBA3PMO): until then a host on a public address can be used to flood a third party, a flood of datagrams can starve the tick, and traffic and the address-change rule are open to anyone on the path.

## Done-when
- A client is seated only after returning a cookie the host checks without keeping state, and the join request is at least as long as the host's answer
- `hear` in core/net/serve.pmr stops draining datagrams at a budget, so a flood cannot starve the tick
- Whether traffic is encrypted, and whether a valid player key from a new address may still move a seat, are decided on the owner's word, and the result is built

## Notes
Deferred from M1 on the owner's word (2026-12-20, drive-calls/2026-12-20d).
The host's resilience to one player's failing sends and the ack clamp are held by udp-hardening's harvest.
- s-join (U-QTPFPC4R5OD27VSN) left this unchanged: a join still takes a seat and triggers snapshots before any cookie.
- From the review of U-RIPCNWCRPJXF2LLM (2026-12-24), all by a flood and none by a player: before the first join, datagrams the host refuses fill its scratch, which is freed only after a tick, and it panics after about 2 to 9 million of them; past 64 failing addresses the host writes a line of log for every failed datagram; a seated player who sends about 134 million events pushes the judge's count of them past what a save can hold (read, not run).
