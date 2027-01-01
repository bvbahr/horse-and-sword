// What the keepers of private files share on Windows, implemented in disk_windows.c so that all of them share one
// process-wide InitOnceExecuteOnce cache of the owner-only security descriptor.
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

// Opens the lock file at `path` for a caller that locks it, making it private when it is not there; `*made_out` says
// which. A file made here is held with DELETE from its making on, so that no program that opens it meanwhile can keep
// the caller from removing it; one that was there is asked for no more than a lock needs, which more files grant.
// Returns INVALID_HANDLE_VALUE with `*err_out` set.
HANDLE pmr_win_open_lock_file(const wchar_t *path, int *made_out, int64_t *err_out);

// For a file the caller made, holds with DELETE and then refuses: left behind, it would be refused again at every later
// start. It goes by its handle, once the last one closes, because by its name it could take a file another client has
// since put there. The caller still closes `made`.
void pmr_win_remove_made(HANDLE made);

#endif
#endif
