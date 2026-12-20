---
created: 2026-12-20
---

# B-FEDH75FWXUILKC3R Sort UDP socket errors into a dropped datagram and a dead socket

## Why
TODO: the need or problem, and who has it.

## Done-when
- a send that fails for one player is counted and that player dropped, while the host keeps serving the rest
- a datagram the shim cut is dropped, never decoded

## Notes
One player's failing sends must never end the host, nor stop it serving the others (udp-hardening's review B3, held before by the owner's session item). The socket shim should drop a datagram it cut rather than pass it on. Found in U-XQ27E345DQWXPVL2.
