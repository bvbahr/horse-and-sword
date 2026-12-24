---
created: 2026-12-24
---

# B-2EIQNPIDNWEZCQON Making a large battle's save holds the host for most of a tick

## Why
Once a minute a large battle stands still while its save is made: turning the battle into bytes takes a median of 8.5 to 24 ms and up to 110 ms on a busy host, most of a tick or several of them, for every player at once. Putting the bytes on the disk no longer adds to it (U-5SPO34SGB3JLCZ5N).

## Done-when
- A periodic save of the largest battle never holds the host's thread for more than a part of a tick agreed before measuring

## Notes
What the reviews of U-5SPO34SGB3JLCZ5N left, each small:
- Two hosts given the same `--save` share one `.partial`, and one could rename the other's half-written file into place: a lock beside it, as the client's key has.
- The client's key and options are written without being synced, and losing the key loses the seat.
- The save holds the seats' keys and is readable by everyone on the machine, where the client's key file is private.
- A write that failed leaves its `.partial`, and says only which file, not that the disk is full or the folder closed.
- On a Mac `fsync` does not empty the drive's cache.
