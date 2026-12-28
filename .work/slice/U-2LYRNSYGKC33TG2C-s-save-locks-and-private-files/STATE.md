---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Two hosts given the same `--save` cannot put each other's half-written file in place
  - The client's key and options are on the disk once they are said to be saved
  - A host's save is private to its user, as the client's key is
  - A write that failed leaves no `.partial`, and says why it failed
---

# slice/s-save-locks-and-private-files

## Purpose
Close the four remaining durability, locking, privacy, and error-reporting gaps in host battle saves and client key/options files (`B-CHUE55TFR25E3Y2Z`) so two hosts cannot clobber one `--save`, player keys survive power cuts, host saves stay private (`0600`) because they hold every seat's secret player key, and every failed write cleans up its partial file and says why it failed.

## Scope
In: Split cleanly across its independent subsystems under `Reviews end`:
1. `U-BMVMB2F4BB3NSRN5` (`task/lasting-write-durability-and-acls`, CLOSED at `0d99711`): durable, private lasting writes in `core/save/disk*` and `client/player_key.pmr#save`.
2. `U-BOLUNB4JVXKLC65S` (`task/host-and-key-sidecar-locks`): cross-platform non-blocking exclusive sidecar lock in `core/save/lock*`, `core/save/writer.pmr` / `server/main.pmr` (`SaveInUse` contention guard with `--resume <p> --save <p>` support), and `client/player_key.pmr` (removing `client/c/player_key.c`).
3. `U-MJA2NF35WMQF3ONK` (`task/options-sidecar-lock-hardening`): hardened exclusive and shared `options.json.lock` acquisition, safe in-place shared-startup tightening when writable, handle-safe Windows cleanup, and deterministic post-lock race tests in `client/choices.pmr`, `client/c/choices.c`, and `client/choices_test.pmr`.
Out: Save format (`header::VERSION`) or wire protocol (`handshake::VERSION`) version bumps, encryption at rest, or running Windows/macOS binaries on Linux.

## Context & constraints
- Must honor `D-IKDENXIJMUHXGM4Z`, `D-KLPWWUPW4RO6SENQ`, `D-Y2CTB5SOQUWWXMAL` (cornerstone), `L-3VYBH3HVTY6L5URN`, `L-YIIHWFQG5A7WSGL2`, and `L-GDSGKC43TNDNTCXZ`.
- `core/save/writer.pmr`'s worker thread has no allocator (`L-YIIHWFQG5A7WSGL2`): `disk::write_lasting` must remain strictly allocation-free on both success and failure paths.
- Preserved reference branch `save-locks-and-private-files` (`98e4faf`) holds the stopped combined attempt; remove its worktree/branch once both split children land.
- Native Windows ACL test assertions (`disk::verify_private_acl`) cross-compile and link against `advapi32` on Linux; native runtime execution on Windows will be tracked in the backlog at slice finalize.

### Origin
Promoted from backlog: B-CHUE55TFR25E3Y2Z The files a host and a client keep: two hosts on one save, keys readable by others, writes that failed

### Why
The files a host and a client keep have small faults, each harmless until the day it is not: a lost key loses the seat, and a save anyone can read holds every seat's key.

### Done-when
- Two hosts given the same `--save` cannot put each other's half-written file in place
- The client's key and options are on the disk once they are said to be saved
- A host's save is private to its user, as the client's key is
- A write that failed leaves no `.partial`, and says why it failed

### Notes
- From the reviews of U-5SPO34SGB3JLCZ5N, by way of B-2EIQNPIDNWEZCQON.
- A lock beside the save, as the client's key has, would do for the first.
- On a Mac `fsync` does not empty the drive's cache.


## Next
All three child tasks (`U-BMVMB2F4BB3NSRN5`, `U-BOLUNB4JVXKLC65S`, `U-MJA2NF35WMQF3ONK`) are merged and verified on `main`; closing `U-MJA2NF35WMQF3ONK` and finalizing/closing `U-2LYRNSYGKC33TG2C`.

## Evidence
- Criterion 1 (two hosts given the same `--save` cannot overwrite each other): delivered by `U-BOLUNB4JVXKLC65S` (`task/host-and-key-sidecar-locks`, merge `d950022`, closed `6cb3ac9`) via cross-platform non-blocking exclusive sidecar lock in `core/save/lock*`, `core/save/writer.pmr`, and `server/main.pmr` (`SaveInUse`, supporting `--resume <p> --save <p>`), independently approved by `astra` and verified by all 5 post-merge gates (`check` 585/0, `check:traps` 339/0, `net:hash`, `save:resume`, `smoke`).
- Criterion 2 (client key and options on disk once reported saved): delivered by `U-BMVMB2F4BB3NSRN5` (`task/lasting-write-durability-and-acls`, merge `102a872`, closed `0d99711`) via durable `disk::write_lasting` (`F_FULLFSYNC` on macOS, `FlushFileBuffers` on Windows, `fsync` + parent dir sync on Unix) wired into `client/player_key.pmr#save` and `core/save/writer.pmr`, plus hardened `options.json.lock` shared/exclusive locking in `U-MJA2NF35WMQF3ONK` (`task/options-sidecar-lock-hardening`, merge `9eaa0ee`).
- Criterion 3 (host save and client key private to user): delivered across `U-BMVMB2F4BB3NSRN5` (`102a872`, `0600` / Windows owner+protected single-user DACL with `FILE_PERSISTENT_ACLS` check), `U-BOLUNB4JVXKLC65S` (`d950022`, private sidecar lock ACL enforcement & pre-relock tightening), and `U-MJA2NF35WMQF3ONK` (`9eaa0ee`, hardened `options.json.lock` validation and safe in-place `Kept.at` tightening).
- Criterion 4 (failed writes leave no `.partial` and report why): delivered by `U-BMVMB2F4BB3NSRN5` (`102a872`, closed `0d99711`, allocation-free error reporting and `.partial` cleanup including Windows `FILE_ATTRIBUTE_READONLY` clearing) and handle-based `FileDispositionInfo` cleanup without `DeleteFileW` races in `U-MJA2NF35WMQF3ONK` (`9eaa0ee`).
- Final slice verification on `main` (`9eaa0ee`): `mise run check` (`check:records ok`, `core` 342/0, `client` 238/0, `server` 2/0, `dev` 3/0, `bench/*` 9/0), `mise run check:traps` (342/0), `mise run net:hash` (1t=4t agree), `mise run save:resume` (4/4 `300/300`), `mise run smoke` + `smoke-resume`, cross-OS `pomar check . --deny-warnings` (`linux`/`macos`/`windows`), and strict Linux C11/GNU11 + Windows `zig cc -ladvapi32` builds all passed.

## Harvest
- [x] learning: `L-4N2O6VUKRB6DA4DK` (from `U-BOLUNB4JVXKLC65S`) and `L-G2OFBGCC6FHH5NPY` (from `U-MJA2NF35WMQF3ONK`).
- [x] backlog: native Windows runtime verification for `disk::write_lasting`, `core/save/c/lock.c`, and `client/c/choices.c` plus macOS `F_FULLFSYNC` verification recorded on `B-2SIP66DRWMHPXGSL`.
