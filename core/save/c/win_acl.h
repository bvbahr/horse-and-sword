// Shared Windows owner-only security descriptor accessors, implemented in disk_windows.c so lasting writes
// and future Windows callers share one process-wide InitOnceExecuteOnce cache.
#ifndef PMR_SAVE_WIN_ACL_H
#define PMR_SAVE_WIN_ACL_H

#ifdef _WIN32
#ifndef _WIN32_WINNT
#define _WIN32_WINNT 0x0600
#endif
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdint.h>

// Initializes the process-wide owner-only protected SECURITY_DESCRIPTOR (idempotent via InitOnceExecuteOnce).
// Called outside zero-allocation threads (for example in Place.apart before Writer.start spawns its thread).
void pmr_win_private_sd_init(void);

// Fills `*sa_out` with the pre-initialized owner-only protected SECURITY_ATTRIBUTES (explicit TokenUser owner
// and SE_DACL_PROTECTED single-ACE DACL). Returns 1 on success, or 0 failing closed with `*err_out` set.
int pmr_win_private_security(SECURITY_ATTRIBUTES *sa_out, int64_t *err_out);

// Returns the cached process TokenUser SID, or NULL with `*err_out` set if initialization failed.
PSID pmr_win_user_sid(int64_t *err_out);

// Returns the cached owner-only protected DACL (single FILE_ALL_ACCESS ACE for TokenUser), or NULL with
// `*err_out` set if initialization failed.
PACL pmr_win_private_dacl(int64_t *err_out);

// Verifies via GetNamedSecurityInfoW that `path` has SE_DACL_PROTECTED, OWNER_SECURITY_INFORMATION matching the
// current TokenUser SID, and a single non-inherited ACCESS_ALLOWED_ACE granting FILE_ALL_ACCESS only to TokenUser.
// Returns 1 when verified, or 0 with a non-zero diagnostic/Win32 code in `*err_out`.
int64_t pmr_win_verify_private_acl(const uint8_t *path, int64_t length, int64_t *err_out);

#endif
#endif
