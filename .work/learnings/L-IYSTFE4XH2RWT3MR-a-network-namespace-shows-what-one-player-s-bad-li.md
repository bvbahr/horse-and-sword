---
date: 2026-12-24
read_if:
  - you test what the host or the client does when a send fails
  - you test hostile or malformed datagrams
  - you run two games against each other on one machine
refs:
  - core/net/serve.pmr
---

# L-IYSTFE4XH2RWT3MR A network namespace shows what one player's bad link does to a host, without touching the machine's network

## Observation
`unshare -Urn` gives an ordinary user a network of their own on Linux: addresses, routes, a downed link and raw sockets, with nothing of the machine's own network touched. The host's trouble with one player was shown there and nowhere else: loopback alone never refuses a send for one address and not another. Two failures nobody had listed came out within minutes, a send to source port 0, which any stranger can provoke with one datagram, and a panic in the save on a number past 2^31 (U-RIPCNWCRPJXF2LLM, 2026-12-24).

## Why it matters
What a player's bad link does to the others can be tried on one machine before a playtest finds it. It also gives a game that always hosts on UDP port 7777 that port on a machine where another program holds it, as on gpc21 (gpc21:/opt/coding/share/horse-and-sword/play-join-or-host/linux-trial/netns.sh). The runs are not kept as tests: they need the namespace, which a CI runner or another system may refuse.
