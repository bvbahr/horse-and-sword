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
In: Split cleanly across its two independent subsystems after Round 1 + Fix Round 1 (`98e4faf`) under `Reviews end`:
1. `U-BMVMB2F4BB3NSRN5` (`task/lasting-write-durability-and-acls`): durable, private lasting writes in `core/save/disk*` (Unix single `dir_fd` + syntactic uncleaned parent for `link/..` + macOS `F_FULLFSYNC` fallback; Windows protected owner-only DACL with explicit `SetSecurityDescriptorOwner` prepared outside the writer thread; fixed-width bounded attempt naming from attempt 0; zero-alloc `WriteError` capturing exact OS error + C `discard` `cleanup_code` with Windows `FILE_ATTRIBUTE_READONLY` clearing and recovery without `EEXIST` wedging; `client/player_key.pmr#save` upgraded to `disk::write_lasting`).
2. `U-BOLUNB4JVXKLC65S` (`task/save-and-key-sidecar-locks`, runs after `U-BMVMB2F4BB3NSRN5` merges): cross-platform exclusive sidecar locks in `core/save/lock*`, `core/save/writer.pmr` (`SaveInUse` contention guard with `--resume <p> --save <p>` support), `client/player_key.pmr`, and hardened exclusive/shared locks in `client/choices.pmr`/`client/c/choices.c`, rejecting symlinks, FIFOs (`O_NONBLOCK` + `fstat`), non-regular files, foreign-owned files, and multiply hard-linked sidecars (`st_nlink != 1` / `nNumberOfLinks != 1`) before tightening permissive `0644` sidecars in place without replacing the locked inode.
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
