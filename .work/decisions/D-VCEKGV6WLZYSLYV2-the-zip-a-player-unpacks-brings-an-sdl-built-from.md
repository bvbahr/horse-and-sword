---
status: accepted
date: 2026-12-26
read_if:
  - you change what the packed game holds or how SDL is built for it
  - you pack the game for another system
refs:
  - mise-tasks/pack
  - toolchain/player-readme.txt
---

# D-VCEKGV6WLZYSLYV2 The zip a player unpacks brings an SDL built from its own source, and needs nothing else but the C library

## Context
A friend should unpack one zip and play. The programs link SDL3 as a system library, which few desktops have. Debian's build of it does not load unless every display and sound library it can use is there, sndio and libdecor among them, which Fedora for one does not bring.

## Decision
The zip brings SDL built from its own source, which opens a display or sound library only where the player's system has it. Beside it the programs may need nothing but the C library, and the pack fails if they do. It also fails if SDL was built without a way to a window or to sound, or if a licence text it owes is not found.

## Why
- What is missing on a player's machine shows as a game that does not start, and the one who can mend it is far away. What is missing on ours can stop the pack.
- A distribution builds for itself, where the package manager brings the rest. A zip has no package manager.

## Consequences
- SDL's version stands in one more place (L-PYKJ4F7LKGPFOMAQ), and the pack refuses to run where it differs from the one the client is compiled against.
- The oldest system the zip starts on is set by the C library of the machine that packs it.
- A Linux host needs SDL's build headers to pack, which `toolchain/apt-packages.txt` names.
