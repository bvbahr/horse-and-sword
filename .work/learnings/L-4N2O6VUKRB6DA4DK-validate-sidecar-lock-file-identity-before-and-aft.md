---
date: 2026-12-28
read_if:
  - implementing or changing sidecar file locks, permission tightening, or flock/LockFileEx acquisition
refs:
  - core/save/c/lock.c#pmr_file_open_lock
  - core/save/lock.pmr#Lock
---

# L-4N2O6VUKRB6DA4DK Validate sidecar lock file identity before and after locking before tightening permissions

## Observation
Opening a sidecar lock path with symlink protection alone (`O_NOFOLLOW` on Unix or `FILE_FLAG_OPEN_REPARSE_POINT` on Windows) does not defeat a readerless FIFO (which blocks `open` without `O_NONBLOCK`) or a pre-existing or concurrently created hard link pointing at another user-owned file. Because permission tightening runs in place on the open handle without unlinking the locked inode, validating file type, owner, and single link count (`st_nlink == 1` on Unix, `nNumberOfLinks == 1` on Windows) both before and after acquiring the lock is required so a race cannot cause the locker to rewrite permissions on an unrelated target.

## Why it matters
Any future sidecar lock or in-place permission tightening on Unix or Windows must check regular/disk file type, owner identity, and single link count before and after lock acquisition (and open Unix sidecars non-blocking) before altering permissions. This remains true as long as sidecar lock files live in directories where another local process can pre-create special files or hard links alongside the guarded data file.
