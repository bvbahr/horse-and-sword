---
phase: finalize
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
Finalize and close `U-BOLUNB4JVXKLC65S`, push `main`, remove worktree/branch, and launch sibling `U-MJA2NF35WMQF3ONK` (`task/options-sidecar-lock-hardening`) on updated `main`.

## Evidence
- Commits `0e568b5` and `fa3b7f6` merged `--no-ff` onto `main` at `d950022` (strictly 8 files: `core/save/lock.pmr`, `core/save/c/lock.c`, `core/save/writer.pmr`, `core/save/writer_test.pmr`, `server/main.pmr`, `client/player_key.pmr`, `client/player_key_test.pmr`, deleted `client/c/player_key.c`; zero `client/choices*` or `.work/` edits).
- Independent `astra` Round 1 review (`horse-and-sword.host-and-key-sidecar-locks-review.01MAXVAY0W26EVX57FVWS7V4QD.7.md`): `APPROVE` (0 High, 0 Medium, 2 Low test-hardening nits recorded on `B-2SIP66DRWMHPXGSL`).
- Strict Linux C (`cc -std=c11` & `-std=gnu11 -D_GNU_SOURCE`, `-Wall -Wextra -Werror`) and Windows cross-compile/link (`zig cc -target x86_64-windows-gnu -std=c11 -Wall -Wextra -Werror -shared core/save/c/disk_windows.c core/save/c/lock.c -ladvapi32`): 0 warnings/errors; cross-OS `pomar check . --deny-warnings` passed on `linux`, `macos`, and `windows`.
- Post-merge gates on `main` (`d950022`): `mise run check` (`check:records ok`, `core 339`, `client 234`, `dev 3`, `bench/trials 2`, `bench/runner 3`, `bench/save-resume 4` — 585 passed, 0 failed), `mise run check:traps` (`339 passed, 0 failed`), `mise run net:hash` (1t = 4t agree), `mise run save:resume` (4/4 scenarios `300 of 300 ticks` identical), `mise run smoke` (`smoke-resume` passed).

## Harvest
- [x] learning: sidecar lock files must validate file type, owner, and single link count before and after lock acquisition (and open Unix sidecars non-blocking) before tightening permissions in place → `L-4N2O6VUKRB6DA4DK`
- [x] backlog: append native Windows runtime verification for `core/save/c/lock.c` and the 2 Low `astra` test-hardening nits (`core/save/writer_test.pmr:154,264`) to `B-2SIP66DRWMHPXGSL`
