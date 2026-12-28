---
phase: execute
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - OS-split dev/fit_arms/fs*.{pmr,c} and dev/fit_arms/io.pmr enforce regular-file-only preflight (rejecting directories, FIFOs, sockets, devices), fail-closed symlink/cycle and Windows verbatim symlink target handling, filesystem-backed exclusive reservation for absent-destination OS normalization/case-folding equivalence, destination reservation against all partial/backup filenames, and synced atomic two-file replace with rollback
  - dev/fit_arms/main.pmr exposes the pure-Pomar fit-arms CLI (fit/check) wired to emit, check, and io, with fast debug tests (<= 3s each) covering hard links, Windows path aliases, backup-vs-destination collision, FIFO/special-file rejection, symlink cycles, and two-file preflight/rollback
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), strict C11 compile on Linux + zig cc Windows/macOS, pomar build dev/fit_arms, ./toolchain/check-line-starts.sh, reuse lint, and mise run check all pass with zero edits outside dev/fit_arms/
---

# task/fit-arms-cli-and-atomic-io

## Purpose
Add the cross-platform OS-safe atomic multi-file commit layer (`fs*.{pmr,c}`, `io.pmr`) and thin `fit-arms` CLI (`main.pmr`) on top of `task/fit-arms-emit-and-check` (`U-4BYBVNHTV26K64QS`), cleanly resolving destination aliasing, special-file safety, Windows verbatim symlink targets, and backup-filename reservation.

## Scope
In:
- OS-split filesystem helpers (`dev/fit_arms/fs.pmr`, `dev/fit_arms/fs_{unix,windows}.pmr`, `dev/fit_arms/c/fs_{unix,windows}.c`): regular-file vs directory vs symlink vs special-file classification (`lstat_kind` / `stat_kind` rejecting FIFOs, Unix sockets, device nodes), file identity (`stat_id` / `same_file_id`), atomic replace (`rename` / `MoveFileExW`), and test hard-link helpers.
- `dev/fit_arms/io.pmr`: fail-closed component-wise path canonicalization (rejecting cycles, `ENOTDIR`-before-`..`, and unsupported Windows verbatim symlink targets), filesystem-backed exclusive reservation for initially absent destinations (catching OS-native normalization/case-folding on Linux casefold, macOS NFC/NFD, and Windows NTFS), reservation of every requested destination against all partial and backup filenames, regular-file-only preflight before creating directories or reading backups, and synced two-file atomic replace with rollback.
- `dev/fit_arms/main.pmr`: pure-Pomar `fit-arms` CLI (`fit` and `check`) wired to `emit`, `check`, and `io`.
- `dev/fit_arms/io_cli_test.pmr`: fast debug tests (`<= 3 s` each) covering hard links, Windows path aliases, backup-vs-destination collision, FIFO/special-file rejection, symlink cycles, and two-file preflight/rollback.
Out: Pure emitter/checker (`U-4BYBVNHTV26K64QS`), foundation/solver (`U-P4MSIZDI7FMGO55K`, `U-WS2XRFHPKQ5AKWWZ`), editing shipped `content/render/*.json`, filming clips.

## Context & constraints
- Split cleanly from `fit-arms-cli-and-checker` (`d09785d5`) after `astra` Verification Pass 1 surfaced 4 findings strictly in the OS filesystem/commit layer (H1 backup-vs-destination alias, H2 FIFO/special-file destroy/block, M1 Windows verbatim symlink target semantics lost on expansion, M2 missing-file alias check missing OS-native normalization/case-folding).
- Waits for `U-4BYBVNHTV26K64QS` (`task/fit-arms-emit-and-check`) to merge onto `main`.
- Zero edits outside `dev/fit_arms/`.

## Next
Waiting for sibling `U-4BYBVNHTV26K64QS` (`task/fit-arms-emit-and-check`) to merge onto `main`, then branch `fit-arms-cli-and-atomic-io` off `main`, implement `fs*.{pmr,c}`, `io.pmr`, `main.pmr`, and `io_cli_test.pmr` addressing all 4 filesystem/commit invariants (H1, H2, M1, M2) cleanly from `d09785d5`, verify all gates including strict C11 Linux + `zig cc` Windows/macOS, and send to `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
