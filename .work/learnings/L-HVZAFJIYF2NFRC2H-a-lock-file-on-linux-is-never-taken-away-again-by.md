---
date: 2027-01-01
read_if:
  - a call on Linux makes a file that others open by its name, and may have to refuse it
  - you need a disk that gives every file another owner, without being root
refs:
  - core/save/c/unix_lock_file.h#pmr_unix_would_be_anothers
---

# L-HVZAFJIYF2NFRC2H A lock file on Linux is never taken away again by its name; whose it would be is found out on a file of one's own

## Observation
On Linux a lock lies on the file, and removal goes by the name. Another start may have opened a lock file and lock it after it has lost its name, while a third makes a new one, and two then hold the lock. A second look before the removal only makes the gap smaller. What a disk does with a file's owner can be told from any file made in the same folder, so the call makes one under a name of its own, which nobody else opens.

A disk that gives every file another owner can be had without root: a small FUSE filesystem in Python, mounted with `fusermount3`. It is in gpc21:/opt/coding/share/horse-and-sword/lock-files/fixed-owner-trial/ with the trial that played the game on it.

## Why it matters
On such a disk (an NFS export that squashes its users, some FAT mounts) the game refused the lock file it had just made and left it, and no longer started once an option had been changed. To remove what the call itself had made looked right, passed every test, and could have let two hosts write one save.
