---
status: accepted
date: 2027-01-01
read_if:
  - you change when the host sends a block of the battle again, or how a client confirms what it holds
  - a player who hears little costs the host too much, or gets the battle too late
refs:
  - core/net/snapshot.pmr#rationed
---

# D-ZQKWEDUTD6SUH5CU What a player's line carries is judged over the whole battle, and what keeps going in vain is rationed

## Context
A player whose line drops every large datagram still confirms the small ones, and each such confirmation let the host send all the rest whole again: 4.6 Mbit each second where the content allows 3.0, taken from the upload of the friends who do play.

## Decision
The host judges a player's line by all it sends them again, not block by block. Once the battle has gone whole again three times over in vain, what is still unheard is rationed to one battle in 1.5 s, the longest unsent first. Each block that does arrive makes up for four that did not. Nobody is dropped for it, and nothing changes on the wire.

## Why
A line that loses a third at random and one that drops what is large look alike in a few tries of one block, and the first must not pay for the second: loss on Wi-Fi is common, such a line is rare. Over the whole battle they are far apart.

Smaller datagrams would bring such a player into the battle, at the price of a second rule on the wire for a case nobody has met yet. Waiting longer between tries of a block was turned down, as it delays a player with ordinary loss.

## Consequences
- The numbers fit the shipped battle of some 5,000. Rounds are counted and not bytes, so a far larger battle costs such a player more.
- A delta is not rationed: for about two seconds after a standing battle sets off such a player costs more, 2.4 Mbit in the worst second found. The better such a player's confirmations get through, the more blocks go to them as deltas.
- What is never confirmed counts as lost, so a client has to be able to say of everything it took in that it did (D-X5SRR4UME3L7Y2TM).
- A player whose way there and back takes more than about two seconds can come to be rationed, as their confirmations come too late to be of use.
