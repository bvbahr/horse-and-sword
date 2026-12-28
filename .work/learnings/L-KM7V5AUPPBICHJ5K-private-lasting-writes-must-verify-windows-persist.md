---
date: 2026-12-28
read_if:
  - you write or modify private file creation, Windows SECURITY_ATTRIBUTES DACLs, or cross-platform lasting writes
refs:
  - core/save/disk.pmr#write_lasting
  - core/save/c/win_acl.h#pmr_win_private_security
  - core/save/c/disk_windows.c#pmr_win_private_init_cb
  - core/save/c/disk_unix.c#format_partial_name
---

# L-KM7V5AUPPBICHJ5K Private lasting writes must verify Windows persistent ACL support and Unix fchmod under restrictive umask

## Observation
Passing a protected single-user DACL to Windows file creation succeeds silently without enforcing ACLs on volumes lacking `FILE_PERSISTENT_ACLS` (such as FAT32 or exFAT), omits the file owner unless `SetSecurityDescriptorOwner` is set explicitly, and fails to delete `FILE_ATTRIBUTE_READONLY` partials unless the read-only attribute is cleared before `DeleteFileW`. On Unix, `openat` creation mode bits are masked by the process `umask`, so `0600` private files can be created unreadable to the owner unless enforced afterward with `fchmod`, and growing variable-width attempt suffixes can push long basenames past `NAME_MAX` mid-session if attempt width is not fixed from attempt zero.

## Why it matters
Any future private-file or sidecar-lock helper must check `FILE_PERSISTENT_ACLS` on the opened Windows handle before writing secret or private bytes, set explicit owner + protected DACL prepared off zero-allocator worker threads, clear read-only attributes on cleanup retry, enforce exact Unix mode bits with `fchmod`, and keep partial filename lengths constant from the first attempt. This stops being relevant only if the game drops Windows/Unix direct C durability shims or stops writing private player credentials and saves to local filesystems.
