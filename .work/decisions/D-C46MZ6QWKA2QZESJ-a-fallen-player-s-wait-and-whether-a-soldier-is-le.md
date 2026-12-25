---
status: accepted
date: 2026-12-25
read_if:
  - you change the prompt after a fall, or what a client knows of the take-over
refs:
  - core/net/header_code.pmr#AvatarState
  - client/prompt.pmr
---

# D-C46MZ6QWKA2QZESJ A fallen player's wait, and whether a soldier is left, are the host's word in every snapshot

## Context
The client counted a fallen player's wait for a soldier by its own clock and did not know whether any soldier was left. After a rejoin it began from 0, and it promised soldiers who were not there.

## Decision
How long a fallen player still waits, and whether there is a soldier for them, are the host's word in each snapshot's header, beside what else is said of the player's own avatar. The client counts no clock of its own.

## Why
The host is the one that hands out soldiers. A count kept twice differs after a rejoin, a resumed save or a slow host, and a client cannot tell which soldiers are free. In every snapshot a lost datagram costs nothing; it is one byte more at most.

## Consequences
The prompt may say only what the header tells. A new reason why no soldier comes has to reach the client by the host's word too.
