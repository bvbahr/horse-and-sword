---
phase: finalize
parent: U-2LYRNSYGKC33TG2C
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - disk::write_lasting creates private files (0600 on Unix; protected single-user DACL with explicit SetSecurityDescriptorOwner prepared outside the writer thread on Windows) and replaces permissive files with private inodes
  - Unix lasting writes preserve uncleaned syntactic parents (link/..) and anchor openat, unlinkat, renameat, and F_FULLFSYNC (with fsync fallback) on one opened dir_fd, verified by bidirectional symlink-plus-dotdot tests
  - disk::write_lasting uses fixed-width bounded partial attempt naming from the first write, captures exact OS errors and separate C discard cleanup_code (retrying EINTR on Unix and clearing FILE_ATTRIBUTE_READONLY before DeleteFileW on Windows) without writer-thread allocation, and recovers cleanly after an undeletable partial without EEXIST wedging
  - client/player_key.pmr#save uses disk::write_lasting, cross-OS pomar check and strict Linux/Windows C builds (-ladvapi32) pass, and mise run check, check:traps, net:hash, and save:resume pass
---

# task/lasting-write-durability-and-acls

## Purpose
Harden `core/save/disk*` lasting file writes (and upgrade `client/player_key.pmr#save` to use them) so saves, player keys, and options are written privately (`0600` on Unix, protected owner-only DACL with explicit owner on Windows), synced reliably across macOS `F_FULLFSYNC` and symlink-plus-`..` paths, and report exact OS and cleanup failures without heap allocation or unbounded partial filename growth.

## Scope
In:
- `core/save/disk.pmr`, `core/save/disk_unix.pmr`, `core/save/disk_windows.pmr`, `core/save/c/disk_unix.c`, `core/save/c/disk_windows.c`, `core/save/c/win_acl.h`, `core/save/disk_test.pmr`:
  - Private (`os::Mode.Private`, `0o600`) default lasting writes replacing permissive targets with private inodes.
  - Windows `InitOnceExecuteOnce` owner-only protected DACL (`SE_DACL_PROTECTED` + single `TokenUser` `FILE_ALL_ACCESS` ACE) **with explicit `SetSecurityDescriptorOwner(&sd, user_sid, FALSE)`** prepared outside the writer thread (via `Place.apart`), failing closed on init error; `#library("advapi32", only = windows)`; Windows-only `verify_private_acl` assertions (checking protected DACL, single user ACE, AND owner match).
  - Syntactic uncleaned parent/base split preserving `..` (`link/../battle.save` -> `link/..` + `battle.save`), single Unix `dir_fd` (`openat`, `unlinkat`, `renameat`, `F_FULLFSYNC` with `fsync` fallback) + bidirectional symlink-plus-`..` regression test.
  - Fixed-width bounded partial attempt naming from attempt 0 (e.g. fixed 8-hex/16-hex attempt component so partial basename length NEVER grows mid-session past `NAME_MAX`!) while advancing per attempt so an undeletable partial never wedges `Place`/`Writer` with `EEXIST`.
  - Zero-alloc `WriteError` capturing exact OS error + separate C `discard` `cleanup_code` (Unix `unlinkat` retrying `EINTR`; Windows clearing `FILE_ATTRIBUTE_READONLY` before `DeleteFileW` so `Mode.ReadOnly` partials also clean up cleanly!), with cleanup failure + recovery regression tests.
- Caller updates only where signatures change (`core/save/writer.pmr`, `core/save/writer_test.pmr`, `core/save/battle.pmr`, `core/save/host.pmr`, `core/save/host_test.pmr`, `client/choices.pmr`, `client/player_key.pmr#save` upgraded to `disk::write_lasting`, `client/player_key_test.pmr`).
Out: Sidecar `.lock` files (`core/save/lock*`, `Writer` host locking, `client/choices` lock rewrite — owned by Child 2 `U-BOLUNB4JVXKLC65S`), Save `VERSION` (stays `26`), or Handshake `VERSION` (stays `24`).

## Context & constraints
- First child of `slice/s-save-locks-and-private-files` (`U-2LYRNSYGKC33TG2C`).
- Preserved reference branch `save-locks-and-private-files` (`98e4faf`) contains the prior disk implementation; extract ONLY the `disk` + `player_key#save` + caller-compat pieces cleanly and resolve the 2 `disk` Mediums (`SetSecurityDescriptorOwner` + fixed-width bounded attempt naming) and 1 Low (Windows `FILE_ATTRIBUTE_READONLY` partial cleanup).
- `core/save/writer.pmr`'s worker thread (`work`) has zero heap allocator (`L-YIIHWFQG5A7WSGL2`).


## Next

## Evidence
- **Commits (merged `--no-ff` onto `main` at `102a872`)**: `5e34793` (`core/save/disk*` private ACLs, `dir_fd` sync, fixed-width 16-hex partial attempt naming, zero-alloc `WriteError`), `d8223ed` (`client/player_key.pmr#save` upgraded to `disk::write_lasting`), and Fix Round 1 `845f235` (Windows `FILE_PERSISTENT_ACLS` check before writing bytes, Unix `fchmod` under restrictive `umask`, immediate `GetLastError()`/`ERROR_FILE_NOT_FOUND` capture in Windows partial discard, distinct `EBADF`/`EACCES` error test).
- **Independent review (`astra`, `openai-codex/gpt-6.3-astra`)**: Verification Pass 1 (`pane %39`) returned **`APPROVE` (0 High, 0 Medium, 0 Low)** after confirming all 4 Round 1 findings fixed cleanly.
- **Cross-OS static & C compilation (`845f235`)**: `pomar check . --deny-warnings` for `linux`, `macos`, `windows`; strict Linux C (`-std=c11 -Wall -Wextra -Werror`) and Windows cross-compile/link (`zig cc -target x86_64-windows-gnu -std=c11 -Wall -Wextra -Werror -shared core/save/c/disk_windows.c <2nd-TU-consumer> -ladvapi32`).
- **Post-merge 5-gate verification on `main` (`102a872`)**:
  - `mise run check` (`94.43s`): `check:records ok (1 root)`, `pomar check`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, **578 passed, 0 failed** (`337` core, `229` client, `3 + 2 + 3 + 4`).
  - `mise run check:traps`: **337 passed, 0 failed**.
  - `mise run net:hash` (`18.26s`): `battle hash: 1 thread(s) and 4 agree` (`tick 3600`: hash `0x9794cfeb499a165c`, ai `0x9b34fba64ea0ecc`).
  - `mise run save:resume` (`23.15s`): all 4 runs matched uninterrupted digests for `300 of 300 ticks` (`5075536`, `5075536`, `1127946`, `3288500` bytes).
  - `mise run smoke` (`275.15s`): `smoke-resume: the saved battle went on, and its player got their seat back by their key`.

## Harvest
- [x] learning: `L-KM7V5AUPPBICHJ5K` — Windows `FILE_PERSISTENT_ACLS` / explicit owner DACL / `FILE_ATTRIBUTE_READONLY` cleanup, Unix `fchmod` under restrictive `umask`, and fixed-width partial attempt naming.
- [x] backlog: updated `B-2SIP66DRWMHPXGSL` with native Windows runner (`verify_private_acl`, FAT `FILE_PERSISTENT_ACLS`, `FILE_ATTRIBUTE_READONLY`) and macOS `F_FULLFSYNC` runtime verification follow-up.
