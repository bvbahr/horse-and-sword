---
created: 2026-12-24
---

# B-BBHSTYPLLDDYCRV3 A player heard but out of reach keeps the seat, and one failed send ends a client

## Why
A player whose machine the host hears but cannot send to keeps the seat for as long as their client talks: their soldiers stand under a player who sees nothing, and the AI does not take them. The host says it once and counts it, so whoever runs the host can see it.

The client is the other half: any one send that fails ends it, so a cable pulled for a second costs that player their session, though the host would have them back.

## Done-when
- A player the host has not been able to send to for as long as a seat may be silent loses the seat to the AI, and gets it back when sends go through again
- A client goes on through a send that fails for a moment, and says so when the host stays out of reach

## Notes
From U-RIPCNWCRPJXF2LLM. core/net/udp.pmr already tells an address out of reach from a dead socket. The client's part touches client/served.pmr, which the branch spectate-gate-races is changing: start after it is merged.
- The scripts that made the bad links and the hostile datagrams, run under unshare -Urn, are kept in gpc21:/scratch/agent1/horse-and-sword/scratch/bad-link until this is done.
