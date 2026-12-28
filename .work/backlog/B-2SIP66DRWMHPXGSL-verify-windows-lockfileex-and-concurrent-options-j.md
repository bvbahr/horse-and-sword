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
- Also verify task/lasting-write-durability-and-acls (U-BMVMB2F4BB3NSRN5, merge 102a872) on a native Windows runner (verify_private_acl owner+protected single-user DACL, FAT/exFAT FILE_PERSISTENT_ACLS refusal before writing bytes, FILE_ATTRIBUTE_READONLY partial cleanup) and macOS F_FULLFSYNC once macOS CI exists; cross-compile/link with zig cc -target x86_64-windows-gnu -ladvapi32 passed on Linux.
- Also verify task/host-and-key-sidecar-locks (U-BOLUNB4JVXKLC65S, merge d950022) on a native Windows runner (core/save/c/lock.c LockFileEx contention, nNumberOfLinks == 1, FILE_PERSISTENT_ACLS, and pre-relock non-private ACL tightening); cross-compile/link with zig cc -target x86_64-windows-gnu -ladvapi32 passed on Linux. Low test-hardening follow-ups from astra review of core/save/writer_test.pmr: assert the first save still holds 'first host' immediately after SaveInUse at line 154, and seed the Windows writer fixture with os::Mode.Default asserting verify_private_acl != 0 before acquisition at line 264.
- Also measure on a native Windows host (from task/host-sighup-and-udp-receive-budget U-VK7TW5CX2L56CF6Y, merge 9bfd1a1): (a) whether selecting text in a Windows console stalls a host writing stdout/stderr during shutdown, and (b) what Winsock reports on a bound UDP socket when its local interface address disappears (e.g., Wi-Fi drop).
- Also verify task/options-sidecar-lock-hardening (U-MJA2NF35WMQF3ONK, merge 9eaa0ee) on a native Windows runner (client/c/choices.c validate_lock_handle_win before/after LockFileEx, FileDispositionInfo handle-based cleanup without DeleteFileW, ERROR_FILE_NOT_FOUND-only fallback vs ERROR_PATH_NOT_FOUND fail-closed, and Kept.at SDDL preservation/tightening); cross-compile/link with zig cc -target x86_64-windows-gnu -ladvapi32 passed on Linux.
