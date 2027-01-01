// Windows lasting file operations, owner-only protected security descriptors (with explicit TokenUser owner),
// and error text for core/save/disk_windows.pmr (accessors exported via win_acl.h for reuse).
#ifndef _WIN32_WINNT
#define _WIN32_WINNT 0x0600
#endif
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <aclapi.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "win_acl.h"

#define PATH_MOST 4096
#define PARTIAL_SUFFIX_LEN 25
#define WRITE_CHUNK (1u << 30)

typedef struct {
	SECURITY_DESCRIPTOR sd;
	PSID user_sid;
	PACL dacl;
	DWORD init_error;
	int ready;
} pmr_win_private_state;

static INIT_ONCE pmr_win_private_once = INIT_ONCE_STATIC_INIT;
static pmr_win_private_state pmr_win_private = {0};

static DWORD last_win_error_or(DWORD fallback) {
	DWORD err = GetLastError();
	return err ? err : fallback;
}

static BOOL CALLBACK pmr_win_private_init_cb(PINIT_ONCE once, PVOID param, PVOID *ctx) {
	(void)once;
	(void)param;
	(void)ctx;

	HANDLE token = NULL;
	if (!OpenProcessToken(GetCurrentProcess(), TOKEN_QUERY, &token)) {
		pmr_win_private.init_error = last_win_error_or(ERROR_ACCESS_DENIED);
		return TRUE;
	}

	DWORD needed = 0;
	GetTokenInformation(token, TokenUser, NULL, 0, &needed);
	DWORD info_err = GetLastError();
	if (needed == 0 || info_err != ERROR_INSUFFICIENT_BUFFER) {
		pmr_win_private.init_error = info_err ? info_err : ERROR_INVALID_DATA;
		CloseHandle(token);
		return TRUE;
	}

	TOKEN_USER *tu = (TOKEN_USER *)HeapAlloc(GetProcessHeap(), 0, needed);
	if (tu == NULL) {
		pmr_win_private.init_error = ERROR_NOT_ENOUGH_MEMORY;
		CloseHandle(token);
		return TRUE;
	}
	if (!GetTokenInformation(token, TokenUser, tu, needed, &needed)) {
		pmr_win_private.init_error = last_win_error_or(ERROR_ACCESS_DENIED);
		HeapFree(GetProcessHeap(), 0, tu);
		CloseHandle(token);
		return TRUE;
	}
	CloseHandle(token);

	if (tu->User.Sid == NULL || !IsValidSid(tu->User.Sid)) {
		pmr_win_private.init_error = ERROR_INVALID_SID;
		HeapFree(GetProcessHeap(), 0, tu);
		return TRUE;
	}

	DWORD sid_len = GetLengthSid(tu->User.Sid);
	PSID sid_copy = (PSID)HeapAlloc(GetProcessHeap(), 0, sid_len);
	if (sid_copy == NULL) {
		pmr_win_private.init_error = ERROR_NOT_ENOUGH_MEMORY;
		HeapFree(GetProcessHeap(), 0, tu);
		return TRUE;
	}
	if (!CopySid(sid_len, sid_copy, tu->User.Sid)) {
		pmr_win_private.init_error = last_win_error_or(ERROR_INVALID_SID);
		HeapFree(GetProcessHeap(), 0, sid_copy);
		HeapFree(GetProcessHeap(), 0, tu);
		return TRUE;
	}
	HeapFree(GetProcessHeap(), 0, tu);

	// Exact DACL size for one ACCESS_ALLOWED_ACE holding `user_sid`, rounded up to a DWORD boundary.
	DWORD acl_size = (DWORD)(sizeof(ACL) + sizeof(ACCESS_ALLOWED_ACE) - sizeof(DWORD) + sid_len);
	acl_size = (acl_size + (DWORD)(sizeof(DWORD) - 1)) & ~(DWORD)(sizeof(DWORD) - 1);
	PACL acl = (PACL)HeapAlloc(GetProcessHeap(), 0, acl_size);
	if (acl == NULL) {
		pmr_win_private.init_error = ERROR_NOT_ENOUGH_MEMORY;
		HeapFree(GetProcessHeap(), 0, sid_copy);
		return TRUE;
	}
	// Explicitly set the security descriptor owner to TokenUser so elevated tokens (whose default TokenOwner is
	// Administrators) still create files owned by TokenUser, matching the single-user DACL and owner checks.
	if (!InitializeAcl(acl, acl_size, ACL_REVISION) ||
		!AddAccessAllowedAceEx(acl, ACL_REVISION, 0, FILE_ALL_ACCESS, sid_copy) ||
		!InitializeSecurityDescriptor(&pmr_win_private.sd, SECURITY_DESCRIPTOR_REVISION) ||
		!SetSecurityDescriptorOwner(&pmr_win_private.sd, sid_copy, FALSE) ||
		!SetSecurityDescriptorDacl(&pmr_win_private.sd, TRUE, acl, FALSE) ||
		!SetSecurityDescriptorControl(&pmr_win_private.sd, SE_DACL_PROTECTED, SE_DACL_PROTECTED)) {
		pmr_win_private.init_error = last_win_error_or(ERROR_ACCESS_DENIED);
		HeapFree(GetProcessHeap(), 0, acl);
		HeapFree(GetProcessHeap(), 0, sid_copy);
		return TRUE;
	}

	pmr_win_private.user_sid = sid_copy;
	pmr_win_private.dacl = acl;
	pmr_win_private.init_error = ERROR_SUCCESS;
	pmr_win_private.ready = 1;
	return TRUE;
}

void pmr_win_private_sd_init(void) {
	InitOnceExecuteOnce(&pmr_win_private_once, pmr_win_private_init_cb, NULL, NULL);
}

static int ensure_private_ready(int64_t *err_out) {
	InitOnceExecuteOnce(&pmr_win_private_once, pmr_win_private_init_cb, NULL, NULL);
	if (!pmr_win_private.ready) {
		if (err_out != NULL) {
			*err_out = (int64_t)(pmr_win_private.init_error ? pmr_win_private.init_error : ERROR_ACCESS_DENIED);
		}
		return 0;
	}
	return 1;
}

int pmr_win_private_security(SECURITY_ATTRIBUTES *sa_out, int64_t *err_out) {
	if (!ensure_private_ready(err_out)) return 0;
	sa_out->nLength = (DWORD)sizeof(SECURITY_ATTRIBUTES);
	sa_out->lpSecurityDescriptor = &pmr_win_private.sd;
	sa_out->bInheritHandle = FALSE;
	return 1;
}

PSID pmr_win_user_sid(int64_t *err_out) {
	if (!ensure_private_ready(err_out)) return NULL;
	return pmr_win_private.user_sid;
}

PACL pmr_win_private_dacl(int64_t *err_out) {
	if (!ensure_private_ready(err_out)) return NULL;
	return pmr_win_private.dacl;
}

HANDLE pmr_win_open_lock_file(const wchar_t *path, int *made_out, int64_t *err_out) {
	SECURITY_ATTRIBUTES sa;
	if (!pmr_win_private_security(&sa, err_out)) return INVALID_HANDLE_VALUE;
	DWORD access = GENERIC_WRITE | READ_CONTROL | WRITE_DAC | FILE_READ_ATTRIBUTES;
	DWORD share = FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE;
	DWORD flags = FILE_ATTRIBUTE_NORMAL | FILE_FLAG_OPEN_REPARSE_POINT;
	DWORD code = ERROR_SUCCESS;
	// another client can make the file, or remove the one it made, between the two openings
	for (int tries = 0; tries < 8; tries++) {
		HANDLE file = CreateFileW(path, access, share, NULL, OPEN_EXISTING, flags, NULL);
		if (file != INVALID_HANDLE_VALUE) {
			*made_out = 0;
			return file;
		}
		code = GetLastError();
		if (code != ERROR_FILE_NOT_FOUND) break;
		file = CreateFileW(path, access | DELETE, share, &sa, CREATE_NEW, flags, NULL);
		if (file != INVALID_HANDLE_VALUE) {
			*made_out = 1;
			return file;
		}
		code = GetLastError();
		if (code != ERROR_FILE_EXISTS) break;
	}
	*err_out = (int64_t)code;
	return INVALID_HANDLE_VALUE;
}

void pmr_win_remove_made(HANDLE made) {
	FILE_DISPOSITION_INFO disposition = {TRUE};
	(void)SetFileInformationByHandle(made, FileDispositionInfo, &disposition, (DWORD)sizeof disposition);
}

void pmr_disk_prepare_private(void) {
	pmr_win_private_sd_init();
}

// `length` bytes of UTF-8 as a wide string ended by a nul; 0 when invalid or too long.
static int widen(const uint8_t *path, int64_t length, wchar_t *wide, int64_t *err_out) {
	if (length <= 0 || memchr(path, 0, (size_t)length) != NULL) {
		*err_out = (int64_t)ERROR_INVALID_PARAMETER;
		return 0;
	}
	if (length >= PATH_MOST) {
		*err_out = (int64_t)ERROR_FILENAME_EXCED_RANGE;
		return 0;
	}
	int made = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, (const char *)path, (int)length, wide, PATH_MOST - 1);
	if (made <= 0) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	wide[made] = 0;
	return 1;
}

// Formats `<prefix>.<16-lowercase-hex>.partial` with constant length from attempt 0 onward and widens it.
static int format_partial_wide(const uint8_t *prefix, int64_t prefix_len, int64_t attempt, wchar_t *wide, int64_t *err_out) {
	if (prefix_len <= 0 || memchr(prefix, 0, (size_t)prefix_len) != NULL) {
		*err_out = (int64_t)ERROR_INVALID_PARAMETER;
		return 0;
	}
	char suffix[32];
	int suffix_len = snprintf(suffix, sizeof suffix, ".%016" PRIx64 ".partial", (uint64_t)attempt);
	if (suffix_len != PARTIAL_SUFFIX_LEN || prefix_len + suffix_len >= PATH_MOST) {
		*err_out = (int64_t)ERROR_FILENAME_EXCED_RANGE;
		return 0;
	}
	uint8_t utf8[PATH_MOST];
	memcpy(utf8, prefix, (size_t)prefix_len);
	memcpy(utf8 + prefix_len, suffix, (size_t)suffix_len);
	return widen(utf8, prefix_len + suffix_len, wide, err_out);
}

// Exclusively creates a new partial file for `attempt` without following symlinks, applying the owner-only protected
// security descriptor whenever `(perm & 0077) == 0` (failing closed if initialization failed). Requests
// FILE_READ_ATTRIBUTES alongside GENERIC_WRITE so GetVolumeInformationByHandleW can verify persistent ACL support.
// Returns 1 on success.
int64_t pmr_disk_create_new_attempt(const uint8_t *prefix, int64_t prefix_len, int64_t attempt, int64_t perm, int64_t *handle_out, int64_t *err_out) {
	wchar_t wide[PATH_MOST];
	if (!format_partial_wide(prefix, prefix_len, attempt, wide, err_out)) return 0;
	SECURITY_ATTRIBUTES sa;
	SECURITY_ATTRIBUTES *sa_ptr = NULL;
	if ((perm & 0077) == 0) {
		if (!pmr_win_private_security(&sa, err_out)) return 0;
		sa_ptr = &sa;
	}
	DWORD attrs = ((perm & 0200) ? FILE_ATTRIBUTE_NORMAL : FILE_ATTRIBUTE_READONLY) | FILE_FLAG_OPEN_REPARSE_POINT;
	HANDLE h = CreateFileW(wide, GENERIC_WRITE | FILE_READ_ATTRIBUTES, 0, sa_ptr, CREATE_NEW, attrs, NULL);
	if (h == INVALID_HANDLE_VALUE) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	*handle_out = (int64_t)(intptr_t)h;
	return 1;
}

// Verifies that the volume hosting `handle` enforces persistent ACLs (rejecting FAT/exFAT for private writes
// before any sensitive bytes are written). Returns 1 when FILE_PERSISTENT_ACLS is set, else 0 with `*err_out`.
int64_t pmr_disk_has_persistent_acls(int64_t handle, int64_t *err_out) {
	DWORD fs_flags = 0;
	if (!GetVolumeInformationByHandleW((HANDLE)(intptr_t)handle, NULL, 0, NULL, NULL, &fs_flags, NULL, 0)) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	if ((fs_flags & FILE_PERSISTENT_ACLS) == 0) {
		*err_out = (int64_t)ERROR_NOT_SUPPORTED;
		return 0;
	}
	return 1;
}

// Writes all `length` bytes of `data` to `handle`. Returns 1 on success.
int64_t pmr_disk_write_all(int64_t handle, const uint8_t *data, int64_t length, int64_t *err_out) {
	HANDLE h = (HANDLE)(intptr_t)handle;
	int64_t done = 0;
	while (done < length) {
		int64_t remain = length - done;
		DWORD chunk = remain > (int64_t)WRITE_CHUNK ? WRITE_CHUNK : (DWORD)remain;
		DWORD wrote = 0;
		if (!WriteFile(h, data + done, chunk, &wrote, NULL)) {
			*err_out = (int64_t)GetLastError();
			return 0;
		}
		if (wrote == 0) {
			*err_out = (int64_t)ERROR_WRITE_FAULT;
			return 0;
		}
		done += (int64_t)wrote;
	}
	return 1;
}

// Flushes `handle` to lasting storage. Returns 1 on success.
int64_t pmr_disk_sync(int64_t handle, int64_t *err_out) {
	if (!FlushFileBuffers((HANDLE)(intptr_t)handle)) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	return 1;
}

// Closes `handle`. Returns 1 on success.
int64_t pmr_disk_close(int64_t handle, int64_t *err_out) {
	if (!CloseHandle((HANDLE)(intptr_t)handle)) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	return 1;
}

// Atomically renames attempt `attempt`'s partial over `destination` with MOVEFILE_WRITE_THROUGH. Returns 1 on success.
int64_t pmr_disk_rename_attempt(const uint8_t *prefix, int64_t prefix_len, int64_t attempt, const uint8_t *destination, int64_t destination_length, int64_t *err_out) {
	wchar_t wide_from[PATH_MOST];
	wchar_t wide_destination[PATH_MOST];
	if (!format_partial_wide(prefix, prefix_len, attempt, wide_from, err_out) ||
		!widen(destination, destination_length, wide_destination, err_out)) {
		return 0;
	}
	if (!MoveFileExW(wide_from, wide_destination, MOVEFILE_REPLACE_EXISTING | MOVEFILE_WRITE_THROUGH)) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	return 1;
}

// Deletes attempt `attempt`'s partial file. Treats ERROR_FILE_NOT_FOUND as success (setting `*err_out = 0`).
// If DeleteFileW fails with ERROR_ACCESS_DENIED on a regular non-reparse file carrying FILE_ATTRIBUTE_READONLY
// (such as a failed Mode.ReadOnly write), clears FILE_ATTRIBUTE_READONLY and retries DeleteFileW once.
// Captures each failing Win32 call's GetLastError() immediately and normalizes ERROR_FILE_NOT_FOUND to success.
int64_t pmr_disk_delete_attempt(const uint8_t *prefix, int64_t prefix_len, int64_t attempt, int64_t *err_out) {
	wchar_t wide[PATH_MOST];
	if (!format_partial_wide(prefix, prefix_len, attempt, wide, err_out)) return 0;
	if (DeleteFileW(wide)) {
		*err_out = 0;
		return 1;
	}
	DWORD code = GetLastError();
	if (code == ERROR_FILE_NOT_FOUND) {
		*err_out = 0;
		return 1;
	}
	if (code == ERROR_ACCESS_DENIED) {
		DWORD attrs = GetFileAttributesW(wide);
		if (attrs == INVALID_FILE_ATTRIBUTES) {
			code = GetLastError();
			if (code == ERROR_FILE_NOT_FOUND) {
				*err_out = 0;
				return 1;
			}
			*err_out = (int64_t)code;
			return 0;
		}
		if ((attrs & FILE_ATTRIBUTE_READONLY) != 0 &&
			(attrs & (FILE_ATTRIBUTE_DIRECTORY | FILE_ATTRIBUTE_REPARSE_POINT)) == 0) {
			DWORD cleared = attrs & ~(DWORD)FILE_ATTRIBUTE_READONLY;
			if (cleared == 0) cleared = FILE_ATTRIBUTE_NORMAL;
			if (!SetFileAttributesW(wide, cleared)) {
				code = GetLastError();
				if (code == ERROR_FILE_NOT_FOUND) {
					*err_out = 0;
					return 1;
				}
				*err_out = (int64_t)code;
				return 0;
			}
			if (DeleteFileW(wide)) {
				*err_out = 0;
				return 1;
			}
			code = GetLastError();
			if (code == ERROR_FILE_NOT_FOUND) {
				*err_out = 0;
				return 1;
			}
		}
	}
	*err_out = (int64_t)code;
	return 0;
}

int64_t pmr_disk_invalid_path_error(void) {
	return (int64_t)ERROR_INVALID_PARAMETER;
}

// Writes the OS message for Win32 error `code` into `buf` without heap allocation. Returns bytes written.
int64_t pmr_disk_error_text(int64_t code, uint8_t *buf, int64_t cap) {
	if (cap <= 1) return 0;
	wchar_t wide[256];
	DWORD wlen = FormatMessageW(
		FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS,
		NULL,
		(DWORD)code,
		MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),
		wide,
		(DWORD)(sizeof wide / sizeof wide[0]),
		NULL
	);
	while (wlen > 0 && (wide[wlen - 1] == L'\r' || wide[wlen - 1] == L'\n' || wide[wlen - 1] == L' ' || wide[wlen - 1] == L'\t')) {
		wlen--;
	}
	if (wlen > 0 && wide[wlen - 1] == L'.') {
		wlen--;
	}
	if (wlen > 0) {
		int utf8_len = WideCharToMultiByte(CP_UTF8, 0, wide, (int)wlen, (char *)buf, (int)(cap - 1), NULL, NULL);
		if (utf8_len > 0) {
			buf[utf8_len] = '\0';
			return (int64_t)utf8_len;
		}
	}
	int n = snprintf((char *)buf, (size_t)cap, "windows error %lld", (long long)code);
	if (n < 0) return 0;
	return n >= cap ? cap - 1 : (int64_t)n;
}

// Verifies via GetNamedSecurityInfoW / GetSecurityDescriptorControl / GetAclInformation / GetAce / EqualSid that
// `path` has SE_DACL_PROTECTED, is owned by the current TokenUser SID, and has a single non-inherited
// ACCESS_ALLOWED_ACE granting FILE_ALL_ACCESS only to that user SID. Returns 1 when verified, 0 otherwise with a
// non-zero diagnostic/Win32 code in `*err_out`.
int64_t pmr_win_verify_private_acl(const uint8_t *path, int64_t length, int64_t *err_out) {
	if (!ensure_private_ready(err_out)) return 0;
	wchar_t wide[PATH_MOST];
	if (!widen(path, length, wide, err_out)) return 0;

	PSID owner_sid = NULL;
	PACL dacl = NULL;
	PSECURITY_DESCRIPTOR sd = NULL;
	DWORD res = GetNamedSecurityInfoW(
		wide,
		SE_FILE_OBJECT,
		OWNER_SECURITY_INFORMATION | DACL_SECURITY_INFORMATION,
		&owner_sid,
		NULL,
		&dacl,
		NULL,
		&sd
	);
	if (res != ERROR_SUCCESS) {
		*err_out = (int64_t)res;
		return 0;
	}

	int ok = 0;
	SECURITY_DESCRIPTOR_CONTROL control = 0;
	DWORD revision = 0;
	if (!GetSecurityDescriptorControl(sd, &control, &revision)) {
		*err_out = (int64_t)GetLastError();
	} else if ((control & SE_DACL_PROTECTED) == 0) {
		*err_out = 1001;
	} else if (owner_sid == NULL || !IsValidSid(owner_sid) || !EqualSid(owner_sid, pmr_win_private.user_sid)) {
		*err_out = 1002;
	} else if (dacl == NULL) {
		*err_out = 1003;
	} else {
		ACL_SIZE_INFORMATION acl_info;
		if (!GetAclInformation(dacl, &acl_info, (DWORD)sizeof acl_info, AclSizeInformation)) {
			*err_out = (int64_t)GetLastError();
		} else if (acl_info.AceCount != 1) {
			*err_out = 1004;
		} else {
			LPVOID ace_ptr = NULL;
			if (!GetAce(dacl, 0, &ace_ptr)) {
				*err_out = (int64_t)GetLastError();
			} else {
				PACE_HEADER hdr = (PACE_HEADER)ace_ptr;
				ACCESS_ALLOWED_ACE *ace = (ACCESS_ALLOWED_ACE *)ace_ptr;
				if (hdr->AceType != ACCESS_ALLOWED_ACE_TYPE) {
					*err_out = 1005;
				} else if ((hdr->AceFlags & INHERITED_ACE) != 0) {
					*err_out = 1008;
				} else if (!EqualSid((PSID)&ace->SidStart, pmr_win_private.user_sid)) {
					*err_out = 1006;
				} else if (ace->Mask != FILE_ALL_ACCESS) {
					*err_out = 1007;
				} else {
					*err_out = 0;
					ok = 1;
				}
			}
		}
	}

	LocalFree(sd);
	return ok;
}
