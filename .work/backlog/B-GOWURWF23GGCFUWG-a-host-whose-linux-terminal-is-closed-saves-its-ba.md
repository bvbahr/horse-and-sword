---
created: 2026-12-26
---

# B-GOWURWF23GGCFUWG A host whose Linux terminal is closed saves its battle

## Why
A host saves however Windows ends it, but not when its terminal on Linux is closed: the hang-up ends the process at once, and the battle since the last regular save, up to a minute, is lost for all its players.

## Done-when
- A host whose Linux terminal is closed saves as it does on Ctrl+C

## Notes
- `server/c/signals.c` catches the interrupt and terminate signals only.
- Not measured on Windows: whether text selected in the console holds up a host that writes to it, and what a socket reports once the address it is bound to is gone, as when the wifi drops.
- That a socket which fails for ever ends the host after 5 s was shown by faults put in from outside; no check in the repo would notice it break. `bench/net/c/udp_faults.c` puts in stray failures and could put in these.
- `core/net/udp.pmr#receive` says that nothing is waiting after 64 failures too, though more may be: the host's own budget a turn could count them instead.
