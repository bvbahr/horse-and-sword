---
date: 2026-12-28
read_if:
  - you lock or atomically rename files read by concurrent clients on Windows or Linux
  - you create missing sidecar files on demand in Pomar std/os
refs:
  - client/choices.pmr#Kept
  - client/c/choices.c
  - core/save/c/disk_windows.c
---

# L-3VYBH3HVTY6L5URN Pomar std/os Windows opens lack FILE_SHARE_DELETE and failed open races can return OpFailed

## Observation
Pomar 0.1.3's Windows file-open path uses `_wsopen_s` with `SH_DENYNO` (lacking `FILE_SHARE_DELETE`), and its cross-platform `os::File.open` classifies a failed open as `NotFound` via a subsequent existence check rather than atomic errno inspection, so a concurrent creator winning between those two calls surfaces `OpFailed` instead of `NotFound`.

## Why it matters
Files replaced atomically via `MoveFileExW` (`core/save/c/disk_windows.c`) while concurrent readers may exist require an external shared/exclusive lock around both reads and renames on Windows, and first-time sidecar creation must treat both `NotFound` and `OpFailed` as retryable races via atomic `create_new` rather than gating retry solely on `NotFound`. Stops being true if Pomar adopts `FILE_SHARE_DELETE` on Windows opens and maps OS errno directly without a second lookup.
