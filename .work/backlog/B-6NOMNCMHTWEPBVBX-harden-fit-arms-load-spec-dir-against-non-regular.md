---
created: 2026-12-29
---

# B-6NOMNCMHTWEPBVBX Harden fit-arms load_spec_dir against non-regular files and polish --spec-dir error wording

## Why
In `dev/fit_arms/main.pmr#load_spec_dir`, non-regular non-directory `.json` entries such as FIFOs are accepted and passed to `os::read_text`, which can block indefinitely (flagged as a Low nit in `astra`'s review of `300de4c0`). The `--spec-dir` missing-argument CLI error wording also warrants a minor polish.

## Done-when
- `dev/fit_arms/main.pmr#load_spec_dir` rejects non-regular `.json` entries cleanly before reading, with a regression test
- Missing `--spec-dir` argument prints a clear CLI error message matching the other flags

## Notes
Harvested from `U-GL5RPCITHOR4G5A6` (`task/body-turns-content`, `300de4c0`).
