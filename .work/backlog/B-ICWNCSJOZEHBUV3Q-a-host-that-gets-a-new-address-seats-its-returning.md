---
created: 2026-12-24
---

# B-ICWNCSJOZEHBUV3Q A host that gets a new address seats its returning players anew

## Why
The file that keeps a player's key is named after the host's address, also when the player joined by its name. When the router gives the host another address, the client finds no key and asks for a new seat, while the old one stays held until the host gives it up. Found in U-QVQR6QIRX6PYUEVP.

## Done-when
- A player who left a host and joins it again by its name takes the seat they had, although the host's address changed

## Notes
- client/player_key.pmr#locate names the file from the peer; `--key-file` is the way round it today.
