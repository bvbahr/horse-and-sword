---
status: accepted
importance: structural
date: 2026-12-30
read_if:
  - you change how a player proves to a host on the internet that they were asked
  - you send anything private between players, or think of encrypting the traffic
refs:
  - core/net/cookie.pmr
  - core/net/seating.pmr#sit
  - core/net/handshake.pmr
---

# D-LJ5O5VU4TKOGTEES Play over the internet is signed under the host's code, and not encrypted

## Context
On a home network a player's key in the clear was accepted among friends, and what to do on the internet was left open (D-UMJTEI2HUZCMKOKL). There a stranger who finds the address can take every seat, and who can read the traffic can take a player's seat or give orders in their name. The owner chose on 2026-12-28 (drive-calls/2026-12-26h-with-friends, join-code: `code`), between a code, a code with encryption, and nothing.

## Decision
A host opened to the internet makes up a code and prints it in the line its friends paste. Whoever does not have it gets no seat, and nothing they send or alter on the way is taken. The traffic itself stays readable.

## Why
- What can be read on the way is moves, blows and orders, and nothing private is among them.
- Encryption would bring the first outside library of its kind into the game and add some 30 bytes to every datagram, and mistakes in it do not show by themselves.
- The friends paste a line anyway, so the code asks nothing more of them, and encryption can come later behind the same line.

## Consequences
- A code short enough to say aloud would not do: it is the key itself and can be guessed at home (B-YFIEEEHJJUOFNF53 says what else the signing has to hold).
- Chat, names or anything else private must not be sent between players over the internet before this is looked at again.
