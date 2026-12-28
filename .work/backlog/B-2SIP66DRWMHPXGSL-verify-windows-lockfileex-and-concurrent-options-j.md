---
created: 2026-12-28
---

# B-2SIP66DRWMHPXGSL Verify Windows LockFileEx and concurrent options.json read/rename behavior on a Windows runner

## Why
`task/options-and-save-durability` (`U-5SWZHBCFNRHV5BKG`) added `#ifdef _WIN32` `LockFileEx`/`UnlockFileEx` locking around `options.json` reads and renames to prevent concurrent-reader `MoveFileExW` failures, but Linux hosts cannot compile or run the Windows code path.

## Done-when
- Windows CI or a Windows host compiles `client/c/choices.c` cleanly and passes `client/choices_test.pmr` (including concurrent reader/writer lock serialization and rename over `options.json`).

## Notes
Harvested from `U-5SWZHBCFNRHV5BKG` (`B-CUMQVMB6LIMDOYZB` item 6). Static review by `astra` verified CRT handle conversion, synchronous `LockFileEx`/`UnlockFileEx` flags, byte ranges, and `MoveFileExW` flags; only runtime execution on Windows remains unverified.
