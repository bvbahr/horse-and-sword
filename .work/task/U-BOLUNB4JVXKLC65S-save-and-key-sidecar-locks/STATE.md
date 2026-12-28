---
phase: execute
parent: U-2LYRNSYGKC33TG2C
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Two hosts given the same --save fail fast with SaveInUse without clobbering the save while --resume <p> --save <p> works, and client player keys share core/save/lock
  - Sidecar locks in core/save/lock and client/choices reject symlinks, FIFOs, non-regular files, foreign-owned files, and multiply hard-linked files (st_nlink != 1 / nNumberOfLinks != 1) via O_NONBLOCK/O_NOFOLLOW/fstat and Windows disk/reparse/link checks before tightening permissive 0644 sidecars in place without replacing the locked inode
  - Regression tests prove lock contention, 0644 tightening with inode preservation, readerless FIFO rejection without hanging, symlink rejection, and hard-link canary protection, with cross-OS pomar check, strict Linux/Windows C checks, and all 4 mise gates passing
---

# task/save-and-key-sidecar-locks

## Purpose
Add cross-platform non-blocking exclusive sidecar locking (`${path}.lock`) to host battle saves (`core/save/writer.pmr`), share `core/save/lock` with `client/player_key.pmr`, and harden both `core/save/lock` and `client/choices` sidecar locks against permissive permissions, FIFOs, symlinks, foreign ownership, and hard-linked files.

## Scope
In:
- `core/save/lock.pmr`, `core/save/c/lock.c` (reusing `core/save/c/win_acl.h` from Child 1): non-blocking exclusive sidecar lock (`O_NONBLOCK | O_NOFOLLOW` + `fstat` checking `S_ISREG`, `st_uid == geteuid()`, and `st_nlink == 1` on Unix; `FILE_FLAG_OPEN_REPARSE_POINT` + `FILE_TYPE_DISK`, non-directory/non-reparse, owner SID match, and `nNumberOfLinks == 1` on Windows) tightening permissive `0644` sidecars in place after locking without replacing the locked inode.
- `core/save/writer.pmr`, `core/net/serve.pmr`, `server/main.pmr`: acquire `${path}.lock` before spawning the writer thread and release after joining in `stop`, returning `SaveInUse` on contention while keeping `--resume <p> --save <p>` readable while locked.
- `client/player_key.pmr`: switch to shared `core/save/lock`.
- `client/choices.pmr` & `client/c/choices.c`: harden exclusive and shared `options.json.lock` with the same `O_NONBLOCK`/`O_NOFOLLOW`/`fstat` (`S_ISREG`, owner, `st_nlink == 1`) + Windows disk/reparse/owner/`nNumberOfLinks == 1` checks and in-place `0600` tightening while preserving legacy read-only folder fallback (`LockUnavailable`).
- Regression tests in `core/save/writer_test.pmr`, `client/player_key_test.pmr`, and `client/choices_test.pmr` covering contention, handoff, pre-existing `0644` tightening with `st_ino` preservation, readerless FIFO rejection without hanging, symlink rejection, and hard-link canary protection (verifying `canary`'s mode stays untouched!).
Out: `core/save/disk*` lasting writes (already landed first by `U-BMVMB2F4BB3NSRN5`), Save `VERSION` (stays `26`), or Handshake `VERSION` (stays `24`).

## Context & constraints
- Second child of `slice/s-save-locks-and-private-files` (`U-2LYRNSYGKC33TG2C`); waits for `U-BMVMB2F4BB3NSRN5` (`task/lasting-write-durability-and-acls`) to merge onto `main` first.
- Preserved reference branch `save-locks-and-private-files` (`98e4faf`) contains the prior lock implementation; add the `st_nlink == 1` / `nNumberOfLinks == 1` hard-link rejection and canary tests cleanly.


## Next
Branch from `main` (which includes Child 1 `U-BMVMB2F4BB3NSRN5` at `102a872`) and launch coder worker in worktree `save-and-key-sidecar-locks` (Slot 2) for sidecar locks and hard-link/FIFO/0644 hardening.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
