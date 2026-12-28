---
phase: execute
parent: U-2LYRNSYGKC33TG2C
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Two hosts given the same --save fail fast with SaveInUse without clobbering the save while --resume <p> --save <p> works, and client player keys share core/save/lock
  - core/save/lock rejects symlinks, FIFOs, non-regular files, foreign-owned files, and multiply hard-linked files (st_nlink != 1 / nNumberOfLinks != 1) via O_NONBLOCK/O_NOFOLLOW/fstat and Windows disk/reparse/link/persistent-ACL/owner checks before tightening permissive 0644 or umask-masked sidecars in place without replacing the locked inode
  - Regression tests in core/save/writer_test.pmr and client/player_key_test.pmr prove lock contention, 0644 tightening with inode preservation, restrictive umask creation, readerless FIFO rejection without hanging, symlink rejection, and hard-link canary protection, with cross-OS pomar check, strict Linux/Windows C checks, and all 4 mise gates passing
---

# task/host-and-key-sidecar-locks

## Purpose
Add cross-platform non-blocking exclusive sidecar locking (`${path}.lock`) to host battle saves (`core/save/writer.pmr` / `server/main.pmr`) and share `core/save/lock` with `client/player_key.pmr`, rejecting symlinks, FIFOs, non-regular files, foreign-owned files, and hard-linked files before tightening permissive sidecars in place.

## Scope
In:
- `core/save/lock.pmr`, `core/save/c/lock.c` (reusing `core/save/c/win_acl.h` from Child 1): non-blocking exclusive sidecar lock (`O_NONBLOCK | O_NOFOLLOW` + pre/post-lock `fstat` checking `S_ISREG`, `st_uid == geteuid()`, and `st_nlink == 1` on Unix; `FILE_FLAG_OPEN_REPARSE_POINT` + `FILE_TYPE_DISK`, non-directory/non-reparse, `FILE_PERSISTENT_ACLS`, owner SID match, and pre/post-lock `nNumberOfLinks == 1` on Windows) tightening permissive `0644` / umask-masked sidecars in place after locking without replacing the locked inode.
- `core/save/writer.pmr`, `server/main.pmr`: acquire `${path}.lock` before spawning the zero-allocator writer thread and release after joining in `stop`, returning `SaveInUse` on contention while keeping `--resume <p> --save <p>` readable while locked.
- `client/player_key.pmr`: switch to shared `core/save/lock` and delete obsolete `client/c/player_key.c`.
- Regression tests in `core/save/writer_test.pmr` and `client/player_key_test.pmr` covering contention, handoff, pre-existing `0644` tightening with `st_ino` preservation, restrictive `umask`, readerless FIFO rejection without hanging, symlink rejection, hard-link canary protection, and Windows non-private pre-relock ACL verification.
Out: `client/choices*` options sidecar lock hardening (split into sibling `U-MJA2NF35WMQF3ONK`), `core/save/disk*` lasting writes (already landed in `U-BMVMB2F4BB3NSRN5`), Save `VERSION` (`26`), or Handshake `VERSION` (`24`).

## Context & constraints
- Narrowed from `task/save-and-key-sidecar-locks` under `Reviews end` after `astra` Verification Pass 1 passed all host-save and player-key lock code with 0 findings while flagging `client/choices*` shared-lock findings (now tracked separately in `U-MJA2NF35WMQF3ONK`).
- Preserved reference branch `save-and-key-sidecar-locks` (`f4133fb`) holds commits `eeb1864`, `89fbd01`, and the `client/player_key_test.pmr` Windows fixture hunk.


## Next
Branch `host-and-key-sidecar-locks` from `main` and launch Slot 2 coder worker to extract strictly the host-save and player-key sidecar lock changes, verify all checks/gates, and send for fresh `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
