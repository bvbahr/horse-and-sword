---
phase: finalize
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Pure-Pomar dev/fit_arms/main.pmr exposes fit-arms fit (--content, --spec, optional --out-dir, optional --write-bodies bool flag) and fit-arms check (--base-content, --fitted-content, --spec, --rig, drift tolerances) with zero custom C sources and zero custom fs/io modules
  - When --out-dir is given, fit-arms fit prepares and validates poses.json (and bodies.json when --write-bodies is set) completely in memory via emit::PreparedOutputs.prepare_fit_outputs, ensures --out-dir via os::mkdir_all, and writes fixed basenames poses.json / bodies.json atomically via core/save/disk::Place.apart and core/save/disk::write_lasting(..., os::Mode.Default), reporting both paths clearly if the second write fails
  - dev/fit_arms/cli_test.pmr covers CLI flag parsing, dry-run, --out-dir writes (with and without --write-bodies), invalid content/spec rejection with zero disk writes, failure reporting, and fit-arms check parity (all tests <= 3s each)
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar build dev/fit_arms, ./toolchain/check-line-starts.sh, reuse lint, and mise run check all pass with zero edits outside dev/fit_arms/
---

# task/fit-arms-cli

## Purpose
Wire the pure-Pomar `fit-arms` CLI (`dev/fit_arms/main.pmr`) and fast CLI tests (`dev/fit_arms/cli_test.pmr`) on top of the merged `fit-arms` solver, emitter, and drift checker (`U-P4MSIZDI7FMGO55K`, `U-WS2XRFHPKQ5AKWWZ`, `U-4BYBVNHTV26K64QS`, `U-6PNXODFDCMQSQFLQ`), reusing the repo's existing cross-platform durable atomic file writer (`core/save/disk::write_lasting`) with directory-scoped outputs instead of a bespoke C/Pomar multi-file rollback engine.

## Scope
In:
- `dev/fit_arms/main.pmr`: pure-Pomar `fit-arms` CLI (`fit` and `check` subcommands):
  - `fit-arms fit`: `--content <dir>` (default `"content"`), `--spec <file>` (required), optional `--out-dir <render-dir>` (dry-run when omitted; writes `<out-dir>/poses.json` and, when bool `--write-bodies` is passed, `<out-dir>/bodies.json`; rejects `--write-bodies` without `--out-dir`).
  - Prepares and validates output JSON texts completely in memory (`emit::PreparedOutputs.prepare_fit_outputs`) before creating directories or writing files.
  - Creates `--out-dir` if absent (`os::mkdir_all`) and writes each fixed-basename file atomically via `core/save/disk::Place.apart` + `core/save/disk::write_lasting(&mut place, bytes, os::Mode.Default)`. If `bodies.json` fails after `poses.json` succeeded, exits 1 with a clear message naming both files so the developer can restore from git.
  - `fit-arms check`: read-only drift checker (`--base-content`, `--fitted-content`, `--spec`, `--rig`, tolerances), returning exit 0 on pass, exit 1 on drift failures, exit 2 on usage/load errors.
- `dev/fit_arms/cli_test.pmr`: fast debug tests (`<= 3 s` each) exercising CLI parsing, dry-run, `--out-dir` writes with and without `--write-bodies`, invalid input rejection leaving `--out-dir` untouched, error handling when a target path is unwritable (e.g. a directory named `poses.json` or `bodies.json`), and `fit-arms check` parity against shipped content.
Out: Custom C filesystem shims (`fs*.{pmr,c}`), bespoke multi-file backup/rollback engines (`io.pmr`), editing shipped `content/render/*.json`, filming clips, edits outside `dev/fit_arms/`.

## Context & constraints
- Rescoped from `task/fit-arms-cli-and-atomic-io` after `astra` Verification Pass 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-cli-and-atomic-io-review.01MB00N7P25AY3KNMMZQP9PXYH.11.md`) stopped the 8,619-line bespoke C/Pomar multi-file rollback layer with 2 High / 2 Medium findings under `Reviews end`.
- `core/save/disk.pmr` already provides cross-platform durable atomic replacement (`openat`/`renameat`/`unlinkat`/`fsync`/`F_FULLFSYNC` on Unix, `MOVEFILE_WRITE_THROUGH` on Windows, refusing `""`/`"."`/`".."` and directory targets) and passed independent `astra` review cleanly. Because `--out-dir` fixes basenames to `poses.json` and `bodies.json` inside one folder, path aliasing and backup collisions cannot occur, and an offline developer tool running on a git checkout does not need a bespoke multi-file rollback engine.
- Prior branch `fit-arms-cli-and-atomic-io` (`fa5219f3`) is preserved read-only for CLI reference (`dev/fit_arms/main.pmr` had 0 review findings in both passes) until `task/fit-arms-cli` lands on `main`.
- Zero edits outside `dev/fit_arms/`.

## Next
Branch `fit-arms-cli` off `main`, implement pure-Pomar `dev/fit_arms/main.pmr` and `dev/fit_arms/cli_test.pmr` reusing `core/save/disk::write_lasting`, verify all gates (`pomar check` across linux/macos/windows, `pomar build dev/fit_arms`, `check-line-starts.sh`, `reuse lint`, `mise run check`, `fit-arms check` on shipped content), and send to independent `astra` review.

## Evidence
- Prior attempt `task/fit-arms-cli-and-atomic-io` (branch `fit-arms-cli-and-atomic-io`, commit `fa5219f3`, 8,619 lines across custom `fs*.{pmr,c}` and `io.pmr`): stopped under `Reviews end` after `astra` Verification Pass 1 left 2 High / 2 Medium findings in the custom C/rollback layer (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-cli-and-atomic-io-review.01MB00N7P25AY3KNMMZQP9PXYH.11.md`), while `dev/fit_arms/main.pmr` had 0 findings across both passes. Rescoped to pure-Pomar `task/fit-arms-cli` reusing `core/save/disk::write_lasting`.
- Merged --no-ff onto main (commits e4a08c8e + e9787f19, pure-Pomar dev/fit_arms/main.pmr 532 lines + cli_test.pmr 891 lines + shared syntactic join_child in check.pmr; zero files outside dev/fit_arms/, zero custom C/fs/io shims). Independent astra Verification Pass 1 (gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.fit-arms-cli-review.01MB06338VX50G8TTK09A6GQBP.10.md) returned APPROVE (0 High, 0 Medium, 0 Low; all 5 Round 1 findings resolved). Post-merge gates on main all pass: pomar check dev/fit_arms --os linux/macos/windows --deny-warnings (0 warnings), pomar fmt --check, ./toolchain/check-line-starts.sh, reuse lint, dp check, pomar build dev/fit_arms + fit-arms check (73 checks, 0 failures), mise run check (210.8s, 91 passed in dev/fit_arms).

## Harvest
- [x] decision: offline dev CLIs reuse `core/save/disk::write_lasting` with directory-scoped outputs rather than duplicating cross-platform C filesystem/rollback engines — D-O744GEXNQVGFJVQU
