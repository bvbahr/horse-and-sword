---
status: accepted
date: 2026-12-26
read_if:
  - you change what the packed game holds on Windows, or what its programs are linked against
refs:
  - toolchain/pack-windows.sh#check_programs
  - .github/scripts/play-packed.ps1
---

# D-OZVOCD3MYQ47P4CY The Windows zip brings SDL as its own project builds it, and is held to what Windows itself brings

## Context
The only Windows we have is a runner with a compiler on it. A program that starts there may lack a library on a friend's machine, and no run of ours would show it. The Linux zip builds SDL itself because no build of it loads everywhere (D-VCEKGV6WLZYSLYV2).

## Decision
The Windows zip brings SDL as SDL's own project builds it, which is also what the game is linked against. What a packed file asks of the system is read from the file and held against a short list of what Windows itself brings, and the pack fails on anything else. The zip is then unpacked in a folder with a space and foreign letters in its name, and played from by the line the server prints, typed as a player types it.

## Why
- SDL's own build is the one its project tries on many Windows machines; one of ours would be tried on one.
- Reading the files says what a start on the runner cannot: which libraries were there only because of the compiler.
- What a player types is part of what we ship. Command Prompt was found not to take the server's line, so the player text sends them to PowerShell.

## Consequences
- A library Windows brings that the game newly needs has to be added to the list by hand.
- The programs are not signed. Windows warns of them, and with Smart App Control on does not start them at all.
