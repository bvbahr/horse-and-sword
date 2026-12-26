---
created: 2026-12-26
---

# B-CHUE55TFR25E3Y2Z The files a host and a client keep: two hosts on one save, keys readable by others, writes that failed

## Why
The files a host and a client keep have small faults, each harmless until the day it is not: a lost key loses the seat, and a save anyone can read holds every seat's key.

## Done-when
- Two hosts given the same `--save` cannot put each other's half-written file in place
- The client's key and options are on the disk once they are said to be saved
- A host's save is private to its user, as the client's key is
- A write that failed leaves no `.partial`, and says why it failed

## Notes
- From the reviews of U-5SPO34SGB3JLCZ5N, by way of B-2EIQNPIDNWEZCQON.
- A lock beside the save, as the client's key has, would do for the first.
- On a Mac `fsync` does not empty the drive's cache.
