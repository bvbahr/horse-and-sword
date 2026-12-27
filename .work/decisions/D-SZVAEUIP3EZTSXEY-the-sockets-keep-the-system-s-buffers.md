---
status: accepted
date: 2026-12-24
read_if:
  - you want room for more datagrams on the client or the host
  - datagrams are lost while a client or a host is busy
refs:
  - core/net/udp.pmr
---

# D-SZVAEUIP3EZTSXEY The sockets keep the system's buffers

## Context
Larger socket buffers, set from net.json, were meant to keep what arrives while a client or a host is busy.

## Decision
The sockets keep the system's buffers, and net.json has no setting for them.

## Why
A buffer that fills keeps the oldest news and loses the newest, and a client that was away wants the newest: the host sends it the whole state as it comes back, so a larger buffer only gives it more old battle to work through. The host loses nothing it needs either, since a command repeats what has not been acknowledged. The system also caps what may be asked for: 8 MiB was granted as twice the default on the machine we develop on, and more needs rights a player does not have.

## Consequences
In a clash the default holds about a second of snapshots. A host that stood still for 5 s with 8 players had lost none of what it needed to go on. One flooded with tens of thousands of datagrams a second loses about a tenth of its players' words, which their next ones repeat.
