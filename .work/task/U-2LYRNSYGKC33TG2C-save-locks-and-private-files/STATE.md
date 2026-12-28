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

# task/save-locks-and-private-files

## Purpose
Close the four remaining durability, locking, privacy, and error-reporting gaps in host battle saves and client key/options files (`B-CHUE55TFR25E3Y2Z`) so two hosts cannot clobber one `--save`, player keys survive power cuts, host saves stay private (`0600`) because they hold every seat's secret player key, and every failed write cleans up its partial file and says why it failed.

## Scope
In:
1. Acquire an exclusive non-blocking sidecar lock (`${path}.lock`, `os::Mode.Private`) inside `core/save/writer.pmr` (sharing the cross-platform `flock`/`LockFileEx` helper with `client/player_key.pmr`) so two hosts given the same `--save` cannot run concurrently on one save while `--resume <p> --save <p>` still works.
2. Upgrade `client/player_key.pmr#save` from `os::write_file` to `disk::write_lasting` (`Place.apart`, `os::Mode.Private`), add macOS `F_FULLFSYNC` (with `fsync` fallback) in `core/save/disk_unix.pmr`, and verify bare relative paths (`path::dir` -> `"."`).
3. Make `core/save/disk.pmr#write_lasting` create partials with `mode: os::Mode = os::Mode.Private` (`0600`) so host saves (`writer.pmr`, `host.pmr`), player keys (`player_key.pmr`), and options (`choices.pmr`) are private to their user, including when replacing an existing `0644` file.
4. Make `core/save/disk.pmr#write_lasting` report the failing stage, path, and concrete OS reason (`errno`/`GetLastError`, allocation-free on the writer thread), preserving exact error codes across cleanup and guaranteeing no `.partial` file is left behind after any post-create failure without touching pre-existing files/symlinks on `create_new` failure.
Out: Save format (`header::VERSION`) or wire protocol (`handshake::VERSION`) version bumps, encryption at rest, or running Windows/macOS binaries on Linux.

## Context & constraints
- Must honor `D-IKDENXIJMUHXGM4Z`, `D-KLPWWUPW4RO6SENQ`, `D-Y2CTB5SOQUWWXMAL` (cornerstone), `L-3VYBH3HVTY6L5URN`, `L-YIIHWFQG5A7WSGL2`, and `L-GDSGKC43TNDNTCXZ`.
- `core/save/writer.pmr`'s worker thread has no allocator (`L-YIIHWFQG5A7WSGL2`): `disk::write_lasting` must remain strictly allocation-free on both success and failure paths.
- `task/options-and-save-durability` (`6f9e485`) already added `disk::Place.apart`, `os::File.create_new`, and `disk::discard` on failure; this task builds directly on top of it.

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
Launch coder worker in worktree `save-locks-and-private-files` (Slot 2) to implement and verify all four criteria with regression tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
