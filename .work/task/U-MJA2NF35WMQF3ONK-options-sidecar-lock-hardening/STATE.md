---
phase: finalize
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
All criteria met and verified on `main` (`9eaa0ee`); finalizing and closing `U-MJA2NF35WMQF3ONK`.

## Evidence
- Commits `b07ec46`, `58d6fbc` merged `--no-ff` onto `main` at `9eaa0ee` (`client/c/choices.c`, `client/choices.pmr`, `client/choices_test.pmr`, +1356/-76).
- Independent `astra` review (`pi` / `openai-codex/gpt-6.3-astra`, medium): Round 1 raised 2 Medium (Windows `validate_lock_handle_win` completeness and `ERROR_PATH_NOT_FOUND` fallback classification) + 1 Low (exact canary SDDL comparison); all 3 resolved in `58d6fbc`; Verification Pass 1 returned `APPROVE` (0 High, 0 Medium, 0 Low).
- Post-merge verification on `9eaa0ee`:
  - `mise run check`: `check:records ok`; `core` 342/0, `client` 238/0 (13 choices tests), `server` 2/0, `dev` 3/0, `bench/trials` 2/0, `bench/runner` 3/0, `bench/save-resume` 4/0; fmt/line-starts/reuse/env-test/shellcheck clean (`73.84s`).
  - `mise run check:traps`: 342 passed, 0 failed.
  - `mise run net:hash`: `battle hash: 1 thread(s) and 4 agree`.
  - `mise run save:resume`: 4/4 scenarios 300/300 ticks bit-identical (`21.48s`).
  - `mise run smoke`: all client/server smoke scenarios + `smoke-resume` pass (`214.29s`).
  - Cross-OS `pomar check . --deny-warnings`: `linux` (296), `macos` (296), `windows` (293) all 0 warnings.
  - Strict C builds: Linux `cc -std=c11` and `-std=gnu11 -D_GNU_SOURCE -Wall -Wextra -Werror` (`0/0`); Windows `zig cc -target x86_64-windows-gnu -std=c11 -Wall -Wextra -Werror -shared core/save/c/disk_windows.c client/c/choices.c -ladvapi32` (`0/0`).

## Harvest
- [x] learning: `L-G2OFBGCC6FHH5NPY` — splitting sidecar lock acquisition into package-private pre-lock and lock phases lets post-lock TOCTOU race tests synchronize on atomics instead of sleeps while running identical production validation code.
- [x] backlog: appended native Windows runtime verification details for `client/c/choices.c` (`validate_lock_handle_win`, `FileDispositionInfo` cleanup, `ERROR_FILE_NOT_FOUND`-only fallback, `Kept.at` SDDL preservation/tightening) to `B-2SIP66DRWMHPXGSL`.
