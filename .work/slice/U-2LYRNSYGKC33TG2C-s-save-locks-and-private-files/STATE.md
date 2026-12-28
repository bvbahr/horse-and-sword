---
phase: execute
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
<!-- Unheld parent with open children: U-BMVMB2F4BB3NSRN5 then U-BOLUNB4JVXKLC65S. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
