---
phase: execute
parent: U-2LYRNSYGKC33TG2C
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Exclusive and shared options.json.lock acquisition in client/c/choices.c validates regular file type, owner, single link count (st_nlink == 1 / nNumberOfLinks == 1), and Windows persistent ACLs before and after locking, refusing symlinks/reparse points, FIFOs, foreign-owned files, and hard-linked files without pathname-based DeleteFileW cleanup races
  - Shared startup (Kept.at) safely tightens existing eligible permissive sidecars in place when writable while preserving the legacy read-only folder fallback (LockUnavailable restricted strictly to read-only or access-denied creation errors with confirmed absence)
  - client/choices_test.pmr verifies shared and exclusive hard-link canary rejection, deterministic post-lock hard-link race rejection, pre-write cold-start and permissive-sidecar tightening immediately after Kept.at, read-only fallback vs hard creation failure, cross-OS pomar check, strict Linux/Windows C builds, and all 4 mise gates passing
---

# task/options-sidecar-lock-hardening

## Purpose
Harden `client/choices` exclusive and shared `options.json.lock` sidecar acquisition against symlinks, FIFOs, foreign-owned files, hard-linked files, silent non-read-only lock bypass, and un-tightened permissive sidecars on shared startup, without pathname-based cleanup races on Windows.

## Scope
In:
- `client/choices.pmr`, `client/c/choices.c` (reusing `core/save/c/win_acl.h`), and `client/choices_test.pmr`:
  - Exclusive and shared `options.json.lock` open, pre- and post-lock validation (`S_ISREG`, owner, `st_nlink == 1` on Unix; `FILE_TYPE_DISK`, non-dir/non-reparse, `nNumberOfLinks == 1`, `FILE_PERSISTENT_ACLS`, owner SID on Windows), refusing symlinks/reparse points and readerless FIFOs without hanging.
  - Safe in-place tightening of existing permissive/umask-masked sidecars on BOTH exclusive writes (`Kept.put`/`keep`) AND shared startup (`Kept.at`) when writable, while preserving read-only folder fallback (`LockUnavailable` restricted strictly to read-only/access-denied creation errors with confirmed absence; read-only tightening errors on an existing read-only directory do not break `Kept.at`).
  - Handle-safe Windows cleanup (no `CloseHandle` followed by pathname `DeleteFileW` race on `CREATE_NEW` persistent-ACL failure; use handle-based `SetFileInformationByHandle(..., FileDispositionInfo, ...)` with `DELETE` access before closing, or fail closed without pathname deletion).
  - Deterministic post-lock hard-link race regression test synchronization (no 20 ms sleep race), plus shared/exclusive hard-link canary, pre-write `Kept.at` permissive-sidecar and cold-start tightening, FIFO, symlink, and read-only fallback vs hard creation failure tests.
Out: `core/save/lock*`, `core/save/writer*`, `server/main.pmr`, `client/player_key*` (owned by sibling `U-BOLUNB4JVXKLC65S`), `core/save/disk*`, Save `VERSION` (`26`), or Handshake `VERSION` (`24`).

## Context & constraints
- Split out from `U-BOLUNB4JVXKLC65S` under `Reviews end` so `client/choices*` shared-lock semantics and handle-safe Windows cleanup receive a clean design and fresh review independently of host-save and player-key locks.
- Preserved reference branch `save-and-key-sidecar-locks` (`f4133fb`) holds the prior `client/choices*` prototype for reference.


## Next
Launch coder worker after `U-BOLUNB4JVXKLC65S` (`task/host-and-key-sidecar-locks`) lands or in the next available slot to implement hardened `client/choices` shared/exclusive locks cleanly.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
