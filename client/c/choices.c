// The lock that keeps concurrent clients from racing over options.json, for client/choices.pmr: pomar's std/os has no
// file lock. Validates file type, ownership, and single-link count both before and after acquiring the lock, refuses
// symlinks/reparse points and FIFOs without hanging, tightens pre-existing permissive or umask-masked sidecars in
// place without replacing the locked inode/handle, and preserves the legacy read-only folder fallback when no sidecar
// exists yet.
#ifdef _WIN32
#include "../../core/save/c/win_acl.h"
#include <aclapi.h>
#include <sddl.h>
#include <string.h>

#define PATH_MOST 4096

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

static int validate_disk_regular_handle(HANDLE file, int64_t *err_out) {
	DWORD ftype = GetFileType(file);
	if (ftype != FILE_TYPE_DISK) {
		DWORD code = (ftype == FILE_TYPE_UNKNOWN) ? GetLastError() : ERROR_INVALID_PARAMETER;
		*err_out = (int64_t)(code ? code : ERROR_INVALID_PARAMETER);
		return 0;
	}
	BY_HANDLE_FILE_INFORMATION info;
	if (!GetFileInformationByHandle(file, &info)) {
		DWORD code = GetLastError();
		*err_out = (int64_t)(code ? code : ERROR_INVALID_PARAMETER);
		return 0;
	}
	if ((info.dwFileAttributes & (FILE_ATTRIBUTE_DIRECTORY | FILE_ATTRIBUTE_REPARSE_POINT)) != 0) {
		*err_out = (int64_t)ERROR_ACCESS_DENIED;
		return 0;
	}
	if (info.nNumberOfLinks != 1) {
		*err_out = (int64_t)ERROR_ACCESS_DENIED;
		return 0;
	}
	return 1;
}

static int verify_persistent_acls(HANDLE file, int64_t *err_out) {
	DWORD fs_flags = 0;
	if (!GetVolumeInformationByHandleW(file, NULL, 0, NULL, NULL, &fs_flags, NULL, 0)) {
		DWORD code = GetLastError();
		*err_out = (int64_t)(code ? code : ERROR_NOT_SUPPORTED);
		return 0;
	}
	if ((fs_flags & FILE_PERSISTENT_ACLS) == 0) {
		*err_out = (int64_t)ERROR_NOT_SUPPORTED;
		return 0;
	}
	return 1;
}

static int verify_owner_sid(HANDLE file, int64_t *err_out) {
	PSID expected_sid = pmr_win_user_sid(err_out);
	if (expected_sid == NULL) return 0;
	PSID owner_sid = NULL;
	PSECURITY_DESCRIPTOR file_sd = NULL;
	DWORD sec_err = GetSecurityInfo(
		file,
		SE_FILE_OBJECT,
		OWNER_SECURITY_INFORMATION,
		&owner_sid,
		NULL,
		NULL,
		NULL,
		&file_sd
	);
	if (sec_err != ERROR_SUCCESS) {
		*err_out = (int64_t)sec_err;
		return 0;
	}
	BOOL same_owner = (owner_sid != NULL && IsValidSid(owner_sid) && EqualSid(owner_sid, expected_sid));
	LocalFree(file_sd);
	if (!same_owner) {
		*err_out = (int64_t)ERROR_ACCESS_DENIED;
		return 0;
	}
	return 1;
}

static int validate_lock_handle_win(HANDLE file, int64_t *err_out) {
	return validate_disk_regular_handle(file, err_out) &&
		verify_persistent_acls(file, err_out) &&
		verify_owner_sid(file, err_out);
}

int64_t pmr_choices_win_missing_fallback_kind(int64_t create_err, int64_t exists_after, int64_t attr_err, int64_t *err_out);

// Checks whether `file` already carries SE_DACL_PROTECTED and a single non-inherited ACCESS_ALLOWED_ACE granting
// FILE_ALL_ACCESS exclusively to the current TokenUser SID, so shared startup skips redundant DACL rewrites.
static int check_private_dacl_win(HANDLE file, int *is_private_out, int64_t *err_out) {
	PSID expected_sid = pmr_win_user_sid(err_out);
	if (expected_sid == NULL) return 0;
	PACL dacl = NULL;
	PSECURITY_DESCRIPTOR sd = NULL;
	DWORD sec_err = GetSecurityInfo(
		file,
		SE_FILE_OBJECT,
		DACL_SECURITY_INFORMATION,
		NULL,
		NULL,
		&dacl,
		NULL,
		&sd
	);
	if (sec_err != ERROR_SUCCESS) {
		*err_out = (int64_t)sec_err;
		return 0;
	}

	int ok = 1;
	int is_private = 0;
	SECURITY_DESCRIPTOR_CONTROL control = 0;
	DWORD revision = 0;
	if (!GetSecurityDescriptorControl(sd, &control, &revision)) {
		DWORD code = GetLastError();
		*err_out = (int64_t)(code ? code : ERROR_INVALID_DATA);
		ok = 0;
	} else if ((control & SE_DACL_PROTECTED) != 0 && dacl != NULL) {
		ACL_SIZE_INFORMATION acl_info;
		if (!GetAclInformation(dacl, &acl_info, (DWORD)sizeof acl_info, AclSizeInformation)) {
			DWORD code = GetLastError();
			*err_out = (int64_t)(code ? code : ERROR_INVALID_DATA);
			ok = 0;
		} else if (acl_info.AceCount == 1) {
			LPVOID ace_ptr = NULL;
			if (!GetAce(dacl, 0, &ace_ptr)) {
				DWORD code = GetLastError();
				*err_out = (int64_t)(code ? code : ERROR_INVALID_DATA);
				ok = 0;
			} else {
				PACE_HEADER hdr = (PACE_HEADER)ace_ptr;
				ACCESS_ALLOWED_ACE *ace = (ACCESS_ALLOWED_ACE *)ace_ptr;
				if (hdr->AceType == ACCESS_ALLOWED_ACE_TYPE &&
					(hdr->AceFlags & INHERITED_ACE) == 0 &&
					EqualSid((PSID)&ace->SidStart, expected_sid) &&
					ace->Mask == FILE_ALL_ACCESS) {
					is_private = 1;
				}
			}
		}
	}

	LocalFree(sd);
	if (ok) {
		*is_private_out = is_private;
	}
	return ok;
}

static void unlock_and_close_win(HANDLE file) {
	OVERLAPPED un;
	memset(&un, 0, sizeof un);
	UnlockFileEx(file, 0, 1, 0, &un);
	CloseHandle(file);
}

// Opens an existing regular, single-link, owner-matched disk file on a persistent-ACL volume without following
// reparse points. Requests WRITE_DAC first so shared startup can tighten permissive sidecars in place, falling back
// to read-only access on ERROR_ACCESS_DENIED / ERROR_WRITE_PROTECT so read-only folders still load.
// Returns 1 on success (`*handle_out` and `*have_write_dac_out` set), 0 if absent, or -1 on hard error (`*err_out`).
static int open_existing_shared_win(const wchar_t *wide, HANDLE *handle_out, int *have_write_dac_out, int64_t *err_out) {
	int have_write_dac = 1;
	HANDLE file = CreateFileW(
		wide,
		GENERIC_READ | READ_CONTROL | WRITE_DAC | FILE_READ_ATTRIBUTES,
		FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
		NULL,
		OPEN_EXISTING,
		FILE_ATTRIBUTE_NORMAL | FILE_FLAG_OPEN_REPARSE_POINT,
		NULL
	);
	if (file == INVALID_HANDLE_VALUE) {
		DWORD code = GetLastError();
		if (code == ERROR_ACCESS_DENIED || code == ERROR_WRITE_PROTECT) {
			have_write_dac = 0;
			file = CreateFileW(
				wide,
				GENERIC_READ | READ_CONTROL | FILE_READ_ATTRIBUTES,
				FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
				NULL,
				OPEN_EXISTING,
				FILE_ATTRIBUTE_NORMAL | FILE_FLAG_OPEN_REPARSE_POINT,
				NULL
			);
			if (file == INVALID_HANDLE_VALUE) {
				code = GetLastError();
				*err_out = (int64_t)code;
				if (code == ERROR_FILE_NOT_FOUND) {
					return 0;
				}
				return -1;
			}
		} else {
			*err_out = (int64_t)code;
			if (code == ERROR_FILE_NOT_FOUND) {
				return 0;
			}
			return -1;
		}
	}
	if (!validate_lock_handle_win(file, err_out)) {
		CloseHandle(file);
		return -1;
	}
	*handle_out = file;
	*have_write_dac_out = have_write_dac;
	return 1;
}

static int64_t choices_open_shared_handle(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *can_tighten_out, int64_t *err_out) {
	wchar_t wide[PATH_MOST];
	if (!widen(path, length, wide, err_out)) return -1;

	HANDLE file = INVALID_HANDLE_VALUE;
	int have_write_dac = 0;
	int opened = open_existing_shared_win(wide, &file, &have_write_dac, err_out);
	if (opened < 0) return -1;
	if (opened == 0) {
		SECURITY_ATTRIBUTES sa;
		if (!pmr_win_private_security(&sa, err_out)) return -1;
		HANDLE created = CreateFileW(
			wide,
			GENERIC_WRITE | DELETE | READ_CONTROL | FILE_READ_ATTRIBUTES,
			FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
			&sa,
			CREATE_NEW,
			FILE_ATTRIBUTE_NORMAL | FILE_FLAG_OPEN_REPARSE_POINT,
			NULL
		);
		if (created != INVALID_HANDLE_VALUE) {
			if (!validate_lock_handle_win(created, err_out)) {
				pmr_win_remove_made(created);
				CloseHandle(created);
				return -1;
			}
			CloseHandle(created);
		} else {
			DWORD create_err = GetLastError();
			int64_t exists_after = 0;
			int64_t attr_err = 0;
			if (create_err == ERROR_ACCESS_DENIED || create_err == ERROR_WRITE_PROTECT) {
				DWORD attrs = GetFileAttributesW(wide);
				if (attrs != INVALID_FILE_ATTRIBUTES) {
					exists_after = 1;
				} else {
					attr_err = (int64_t)GetLastError();
				}
			}
			int64_t kind = pmr_choices_win_missing_fallback_kind((int64_t)create_err, exists_after, attr_err, err_out);
			if (kind != 0) {
				return kind;
			}
		}
		if (open_existing_shared_win(wide, &file, &have_write_dac, err_out) <= 0) {
			return -1;
		}
	}

	*handle_out = (int64_t)(intptr_t)file;
	*can_tighten_out = (int64_t)have_write_dac;
	return 0;
}

static int64_t choices_lock_shared_handle(int64_t handle, int64_t can_tighten, int64_t *err_out) {
	HANDLE file = (HANDLE)(intptr_t)handle;
	OVERLAPPED at;
	memset(&at, 0, sizeof at);
	if (!LockFileEx(file, 0, 0, 1, 0, &at)) {
		DWORD code = GetLastError();
		CloseHandle(file);
		*err_out = (int64_t)code;
		return -2;
	}
	if (!validate_lock_handle_win(file, err_out)) {
		unlock_and_close_win(file);
		return -1;
	}
	if (can_tighten) {
		int already_private = 0;
		if (!check_private_dacl_win(file, &already_private, err_out)) {
			DWORD qerr = (DWORD)*err_out;
			if (qerr != ERROR_ACCESS_DENIED && qerr != ERROR_WRITE_PROTECT) {
				unlock_and_close_win(file);
				return -3;
			}
			*err_out = 0;
		} else if (!already_private) {
			PACL dacl = pmr_win_private_dacl(err_out);
			if (dacl == NULL) {
				unlock_and_close_win(file);
				return -3;
			}
			DWORD dacl_err = SetSecurityInfo(
				file,
				SE_FILE_OBJECT,
				DACL_SECURITY_INFORMATION | PROTECTED_DACL_SECURITY_INFORMATION,
				NULL,
				NULL,
				dacl,
				NULL
			);
			if (dacl_err != ERROR_SUCCESS && dacl_err != ERROR_ACCESS_DENIED && dacl_err != ERROR_WRITE_PROTECT) {
				unlock_and_close_win(file);
				*err_out = (int64_t)dacl_err;
				return -3;
			}
		}
	}
	return 0;
}
#else
#ifndef __APPLE__
#ifndef _POSIX_C_SOURCE
#define _POSIX_C_SOURCE 200809L
#endif
#ifndef _DEFAULT_SOURCE
#define _DEFAULT_SOURCE
#endif
#endif
#include <errno.h>
#include <fcntl.h>
#include <stdint.h>
#include <string.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>

#include "../../core/save/c/unix_lock_file.h"

#define PATH_MOST 4096

// What the opening tells the locking, besides the descriptor: whether this call made the file.
#define OPENED_FOUND 1
#define OPENED_MADE  2

// Set by tests, to have every owner be another's, as on a disk that gives each file one owner. It only refuses more.
static int owners_refused = 0;

static int copy_path(const uint8_t *path, int64_t length, char *out, int64_t *err_out) {
	if (length <= 0 || memchr(path, 0, (size_t)length) != NULL) {
		*err_out = (int64_t)EINVAL;
		return 0;
	}
	if (length >= PATH_MOST) {
		*err_out = (int64_t)ENAMETOOLONG;
		return 0;
	}
	memcpy(out, path, (size_t)length);
	out[length] = '\0';
	return 1;
}

static int validate_unix_sidecar(int fd, struct stat *st_out, int64_t *err_out) {
	if (fstat(fd, st_out) != 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	if (!S_ISREG(st_out->st_mode)) {
		*err_out = (int64_t)(S_ISDIR(st_out->st_mode) ? EISDIR : EINVAL);
		return 0;
	}
	if (st_out->st_uid != geteuid() || owners_refused) {
		*err_out = (int64_t)EACCES;
		return 0;
	}
	if (st_out->st_nlink != 1) {
		*err_out = (int64_t)EMLINK;
		return 0;
	}
	return 1;
}

static void unlock_and_close_unix(int fd) {
	while (flock(fd, LOCK_UN) != 0) {
		if (errno != EINTR) break;
	}
	close(fd);
}

static int64_t choices_open_shared_handle(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *opened_out, int64_t *err_out) {
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return -1;
	int made = 0;
	int fd = pmr_unix_open_lock_file(buf, O_RDONLY | O_CLOEXEC | O_NOFOLLOW | O_NONBLOCK, &made);
	if (fd < 0) {
		int code = errno;
		struct stat there;
		// none is there and none can be made: the read-only folder of an options file from before there were lock files
		if ((code == EACCES || code == EROFS || code == EPERM) && lstat(buf, &there) != 0 && errno == ENOENT) {
			return 1;
		}
		*err_out = (int64_t)code;
		return -1;
	}
	if (made) {
		// another client opens it for reading, which the umask may have taken from the mode it was made with
		while (fchmod(fd, (mode_t)0600) != 0) {
			int code = errno;
			if (code == EINTR) continue;
			pmr_unix_remove_made(buf, fd);
			close(fd);
			*err_out = (int64_t)code;
			return -3;
		}
	}
	struct stat st;
	if (!validate_unix_sidecar(fd, &st, err_out)) {
		if (made) pmr_unix_remove_made(buf, fd);
		close(fd);
		return -1;
	}
	*handle_out = (int64_t)fd;
	*opened_out = made ? OPENED_MADE : OPENED_FOUND;
	return 0;
}

static int64_t choices_lock_shared_handle(const uint8_t *path, int64_t length, int64_t handle, int64_t opened, int64_t *err_out) {
	int fd = (int)handle;
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) {
		close(fd);
		return -1;
	}
	int made = opened == OPENED_MADE;
	while (flock(fd, LOCK_SH) != 0) {
		int code = errno;
		if (code == EINTR) continue;
		if (made) pmr_unix_remove_made(buf, fd);
		close(fd);
		*err_out = (int64_t)code;
		return -2;
	}
	struct stat st;
	if (!validate_unix_sidecar(fd, &st, err_out)) {
		if (made) pmr_unix_remove_made(buf, fd);
		unlock_and_close_unix(fd);
		return -1;
	}
	if ((st.st_mode & 07777) != 0600) {
		while (fchmod(fd, (mode_t)0600) != 0) {
			int code = errno;
			if (code == EINTR) continue;
			if (code == EROFS || code == EACCES || code == EPERM) break;
			if (made) pmr_unix_remove_made(buf, fd);
			unlock_and_close_unix(fd);
			*err_out = (int64_t)code;
			return -3;
		}
	}
	return 0;
}
#endif

// Opens `path` (creating private if absent, refusing symlinks/reparse points, non-regular files such as FIFOs,
// foreign-owned files, and multiply hard-linked files), acquires a blocking exclusive lock, re-validates after lock
// against link/ownership races, and tightens any pre-existing permissive or umask-masked sidecar in place without
// replacing the locked inode/handle. A sidecar its call made and then refuses is removed.
// Returns 0 when locked (`*handle_out` set), -1 on open/validation failure, -2 on lock failure, or -3 on tightening
// failure (`*err_out` set).
int64_t pmr_choices_open_exclusive(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *err_out) {
#ifdef _WIN32
	wchar_t wide[PATH_MOST];
	if (!widen(path, length, wide, err_out)) return -1;

	int made = 0;
	HANDLE file = pmr_win_open_lock_file(wide, &made, err_out);
	if (file == INVALID_HANDLE_VALUE) return -1;

	if (!validate_lock_handle_win(file, err_out)) {
		if (made) pmr_win_remove_made(file);
		CloseHandle(file);
		return -1;
	}

	OVERLAPPED at;
	memset(&at, 0, sizeof at);
	if (!LockFileEx(file, LOCKFILE_EXCLUSIVE_LOCK, 0, 1, 0, &at)) {
		DWORD code = GetLastError();
		CloseHandle(file);
		*err_out = (int64_t)code;
		return -2;
	}

	if (!validate_lock_handle_win(file, err_out)) {
		if (made) pmr_win_remove_made(file);
		unlock_and_close_win(file);
		return -1;
	}

	if (!made) {
		PACL dacl = pmr_win_private_dacl(err_out);
		if (dacl == NULL) {
			unlock_and_close_win(file);
			return -3;
		}
		DWORD dacl_err = SetSecurityInfo(
			file,
			SE_FILE_OBJECT,
			DACL_SECURITY_INFORMATION | PROTECTED_DACL_SECURITY_INFORMATION,
			NULL,
			NULL,
			dacl,
			NULL
		);
		if (dacl_err != ERROR_SUCCESS) {
			unlock_and_close_win(file);
			*err_out = (int64_t)dacl_err;
			return -3;
		}
	}

	*handle_out = (int64_t)(intptr_t)file;
	return 0;
#else
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return -1;
	int made = 0;
	int fd = pmr_unix_open_lock_file(buf, O_WRONLY | O_APPEND | O_CLOEXEC | O_NOFOLLOW | O_NONBLOCK, &made);
	if (fd < 0) {
		*err_out = (int64_t)errno;
		return -1;
	}
	struct stat st;
	if (!validate_unix_sidecar(fd, &st, err_out)) {
		if (made) pmr_unix_remove_made(buf, fd);
		close(fd);
		return -1;
	}
	while (flock(fd, LOCK_EX) != 0) {
		int code = errno;
		if (code == EINTR) continue;
		if (made) pmr_unix_remove_made(buf, fd);
		close(fd);
		*err_out = (int64_t)code;
		return -2;
	}
	if (!validate_unix_sidecar(fd, &st, err_out)) {
		if (made) pmr_unix_remove_made(buf, fd);
		unlock_and_close_unix(fd);
		return -1;
	}
	if ((st.st_mode & 07777) != 0600) {
		while (fchmod(fd, (mode_t)0600) != 0) {
			int code = errno;
			if (code == EINTR) continue;
			if (made) pmr_unix_remove_made(buf, fd);
			unlock_and_close_unix(fd);
			*err_out = (int64_t)code;
			return -3;
		}
	}
	*handle_out = (int64_t)fd;
	return 0;
#endif
}

// Phase 2 of shared lock acquisition (for deterministic post-lock race tests): takes ownership of a handle from
// `pmr_choices_open_shared_prepared`, acquires the blocking shared lock, re-validates, and tightens in place. `opened`
// is what phase 1 told of the handle, and `path` the one it opened.
int64_t pmr_choices_finish_shared_lock(const uint8_t *path, int64_t length, int64_t handle, int64_t opened, int64_t *err_out) {
#ifdef _WIN32
	// Windows goes by the handle and has no use for the name
	(void)path;
	(void)length;
	return choices_lock_shared_handle(handle, opened, err_out);
#else
	return choices_lock_shared_handle(path, length, handle, opened, err_out);
#endif
}

// Opens `path` for a blocking shared lock (creating a private `0600` / protected-ACL sidecar when absent and writable,
// refusing symlinks/reparse points, non-regular files such as FIFOs, foreign-owned files, and multiply hard-linked
// files both before and after acquiring the lock, and safely tightening permissive existing sidecars in place when
// writable without breaking read-only folders). On Unix a refusal removes the sidecar its call made.
// Returns 0 when locked (`*handle_out` set), 1 when no sidecar exists and creation is denied by read-only/access
// permissions (legacy read-only folder fallback), -1 on open/validation failure, -2 on lock failure, or -3 on
// permission enforcement failure (`*err_out` set).
int64_t pmr_choices_open_shared(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *err_out) {
	int64_t handle = -1;
	int64_t opened = 0;
	int64_t status = choices_open_shared_handle(path, length, &handle, &opened, err_out);
	if (status != 0) return status;
	status = pmr_choices_finish_shared_lock(path, length, handle, opened, err_out);
	if (status != 0) return status;
	*handle_out = handle;
	return 0;
}

// Phase 1 of shared lock acquisition (for deterministic post-lock race tests): opens/creates and runs pre-lock
// validation without acquiring the shared lock yet.
int64_t pmr_choices_open_shared_prepared(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *opened_out, int64_t *err_out) {
	return choices_open_shared_handle(path, length, handle_out, opened_out, err_out);
}

// Releases the lock held on `handle` and closes it.
void pmr_choices_unlock_close(int64_t handle) {
#ifdef _WIN32
	unlock_and_close_win((HANDLE)(intptr_t)handle);
#else
	unlock_and_close_unix((int)handle);
#endif
}

// Has every later check of a lock file's owner refuse it (used by Unix tests; no-op on Windows).
void pmr_choices_refuse_owners(void) {
#ifndef _WIN32
	owners_refused = 1;
#endif
}

// Expected OS error code reported when post-lock validation rejects a multiply hard-linked sidecar (test helper).
int64_t pmr_choices_errno_emlink(void) {
#ifdef _WIN32
	return (int64_t)ERROR_ACCESS_DENIED;
#else
	return (int64_t)EMLINK;
#endif
}

enum {
	PMR_WIN_ERR_FILE_NOT_FOUND = 2,
	PMR_WIN_ERR_PATH_NOT_FOUND = 3,
	PMR_WIN_ERR_ACCESS_DENIED  = 5,
	PMR_WIN_ERR_WRITE_PROTECT  = 19,
	PMR_WIN_ERR_FILE_EXISTS    = 80
};

#ifdef _WIN32
_Static_assert(PMR_WIN_ERR_FILE_NOT_FOUND == ERROR_FILE_NOT_FOUND, "ERROR_FILE_NOT_FOUND mismatch");
_Static_assert(PMR_WIN_ERR_PATH_NOT_FOUND == ERROR_PATH_NOT_FOUND, "ERROR_PATH_NOT_FOUND mismatch");
_Static_assert(PMR_WIN_ERR_ACCESS_DENIED  == ERROR_ACCESS_DENIED,  "ERROR_ACCESS_DENIED mismatch");
_Static_assert(PMR_WIN_ERR_WRITE_PROTECT  == ERROR_WRITE_PROTECT,  "ERROR_WRITE_PROTECT mismatch");
_Static_assert(PMR_WIN_ERR_FILE_EXISTS    == ERROR_FILE_EXISTS,    "ERROR_FILE_EXISTS mismatch");
#endif

// Classifies a failed Windows CREATE_NEW sidecar creation so only read-only/access-denied creation with confirmed
// file absence in an existing parent (ERROR_FILE_NOT_FOUND, never ERROR_PATH_NOT_FOUND) qualifies for unlocked
// fallback. Returns 1 for LockUnavailable fallback, 0 to reopen via open_existing_shared_win, or -1 to fail closed
// with `*err_out` set.
int64_t pmr_choices_win_missing_fallback_kind(int64_t create_err, int64_t exists_after, int64_t attr_err, int64_t *err_out) {
	if (create_err == PMR_WIN_ERR_FILE_EXISTS) {
		*err_out = 0;
		return 0;
	}
	if (create_err == PMR_WIN_ERR_ACCESS_DENIED || create_err == PMR_WIN_ERR_WRITE_PROTECT) {
		if (exists_after) {
			*err_out = 0;
			return 0;
		}
		if (attr_err == PMR_WIN_ERR_FILE_NOT_FOUND) {
			*err_out = 0;
			return 1;
		}
		*err_out = attr_err != 0 ? attr_err : create_err;
		return -1;
	}
	*err_out = create_err;
	return -1;
}

// Reads the exact owner + DACL SDDL string for `path` into `buf` (UTF-8, up to `cap` bytes), returning byte length
// (>= 0) on success or -1 on inspection failure with `*err_out` set (no-op returning 0 on Unix; test helper).
int64_t pmr_choices_win_security_sddl(const uint8_t *path, int64_t length, uint8_t *buf, int64_t cap, int64_t *err_out) {
#ifdef _WIN32
	if (buf == NULL || cap <= 1) {
		*err_out = (int64_t)ERROR_INSUFFICIENT_BUFFER;
		return -1;
	}
	wchar_t wide[PATH_MOST];
	if (!widen(path, length, wide, err_out)) return -1;

	PSECURITY_DESCRIPTOR sd = NULL;
	DWORD sec_err = GetNamedSecurityInfoW(
		wide,
		SE_FILE_OBJECT,
		OWNER_SECURITY_INFORMATION | DACL_SECURITY_INFORMATION,
		NULL,
		NULL,
		NULL,
		NULL,
		&sd
	);
	if (sec_err != ERROR_SUCCESS) {
		*err_out = (int64_t)sec_err;
		return -1;
	}

	LPWSTR sddl_wide = NULL;
	ULONG sddl_chars = 0;
	if (!ConvertSecurityDescriptorToStringSecurityDescriptorW(
			sd,
			SDDL_REVISION_1,
			OWNER_SECURITY_INFORMATION | DACL_SECURITY_INFORMATION,
			&sddl_wide,
			&sddl_chars)) {
		DWORD code = GetLastError();
		LocalFree(sd);
		*err_out = (int64_t)(code ? code : ERROR_INVALID_DATA);
		return -1;
	}
	LocalFree(sd);
	(void)sddl_chars;

	if (sddl_wide == NULL) {
		*err_out = (int64_t)ERROR_INVALID_DATA;
		return -1;
	}
	int out_cap = cap > 65536 ? 65536 : (int)cap;
	int utf8_len = WideCharToMultiByte(CP_UTF8, 0, sddl_wide, -1, (char *)buf, out_cap, NULL, NULL);
	DWORD conv_err = (utf8_len <= 0) ? GetLastError() : ERROR_SUCCESS;
	LocalFree(sddl_wide);
	if (utf8_len <= 0) {
		*err_out = (int64_t)(conv_err ? conv_err : ERROR_INSUFFICIENT_BUFFER);
		return -1;
	}
	*err_out = 0;
	return (int64_t)(utf8_len - 1);
#else
	(void)path;
	(void)length;
	(void)buf;
	(void)cap;
	*err_out = 0;
	return 0;
#endif
}
