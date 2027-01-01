// Non-blocking exclusive sidecar file lock for core/save/lock.pmr: pomar's std/os has no file lock. A lock belongs to
// an open file handle and goes when the handle is unlocked and closed, or the process ends, however it ends.
#ifdef _WIN32
#include "win_acl.h"
#include <aclapi.h>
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

static int validate_single_link_disk_handle(HANDLE file, int64_t *err_out) {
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

static void unlock_and_close_win(HANDLE file) {
	OVERLAPPED un;
	memset(&un, 0, sizeof un);
	UnlockFileEx(file, 0, 1, 0, &un);
	CloseHandle(file);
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

#include "unix_lock_file.h"

#define PATH_MOST 4096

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
		*err_out = (int64_t)EINVAL;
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
#endif

// Opens `path` (created private if absent, refusing symlinks/reparse points, non-regular files such as FIFOs,
// foreign-owned files, and multiply hard-linked files), takes an exclusive non-blocking lock on it, re-validates
// the locked descriptor against link/ownership races, and tightens any pre-existing permissive or umask-masked
// sidecar in place without replacing the locked inode/handle. A sidecar its call made and then refuses is removed.
// Returns 0 when locked (setting `*handle_out`), 1 when another holder owns the lock, -1 on open/validation failure,
// -2 on lock failure, or -3 on permission/ACL tightening failure (setting `*err_out` on negative returns).
int64_t pmr_file_open_lock(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *err_out) {
#ifdef _WIN32
	wchar_t wide[PATH_MOST];
	if (!widen(path, length, wide, err_out)) return -1;

	int made = 0;
	HANDLE file = pmr_win_open_lock_file(wide, &made, err_out);
	if (file == INVALID_HANDLE_VALUE) return -1;

	if (!validate_single_link_disk_handle(file, err_out) || !verify_persistent_acls(file, err_out)) {
		if (made) pmr_win_remove_made(file);
		CloseHandle(file);
		return -1;
	}
	if (!made && !verify_owner_sid(file, err_out)) {
		CloseHandle(file);
		return -1;
	}

	OVERLAPPED at;
	memset(&at, 0, sizeof at);
	if (!LockFileEx(file, LOCKFILE_EXCLUSIVE_LOCK | LOCKFILE_FAIL_IMMEDIATELY, 0, 1, 0, &at)) {
		DWORD code = GetLastError();
		CloseHandle(file);
		if (code == ERROR_LOCK_VIOLATION) return 1;
		*err_out = (int64_t)code;
		return -2;
	}

	if (!validate_single_link_disk_handle(file, err_out) || !verify_owner_sid(file, err_out)) {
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
	while (flock(fd, LOCK_EX | LOCK_NB) != 0) {
		int code = errno;
		if (code == EINTR) continue;
		int held = code == EWOULDBLOCK || code == EAGAIN;
		if (made && !held) pmr_unix_remove_made(buf, fd);
		close(fd);
		if (held) return 1;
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
			if (errno == EINTR) continue;
			int code = errno;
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

// Releases the lock held on `handle` and closes it.
void pmr_file_unlock_close(int64_t handle) {
#ifdef _WIN32
	unlock_and_close_win((HANDLE)(intptr_t)handle);
#else
	unlock_and_close_unix((int)handle);
#endif
}

// Creates a Unix FIFO at `path` with mode `perm` (used by Unix tests). Returns 1 on success.
int64_t pmr_lock_make_fifo(const uint8_t *path, int64_t length, int64_t perm, int64_t *err_out) {
#ifdef _WIN32
	(void)path;
	(void)length;
	(void)perm;
	*err_out = (int64_t)ERROR_NOT_SUPPORTED;
	return 0;
#else
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return 0;
	if (mkfifo(buf, (mode_t)(perm & 0777)) != 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	return 1;
#endif
}

// Creates a hard link `link_path` to `existing` (used by hard-link canary tests). Returns 1 on success.
int64_t pmr_lock_hard_link(const uint8_t *existing, int64_t existing_len, const uint8_t *link_path, int64_t link_len, int64_t *err_out) {
#ifdef _WIN32
	wchar_t wide_existing[PATH_MOST];
	wchar_t wide_link[PATH_MOST];
	if (!widen(existing, existing_len, wide_existing, err_out) ||
		!widen(link_path, link_len, wide_link, err_out)) {
		return 0;
	}
	if (!CreateHardLinkW(wide_link, wide_existing, NULL)) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	return 1;
#else
	char existing_buf[PATH_MOST];
	char link_buf[PATH_MOST];
	if (!copy_path(existing, existing_len, existing_buf, err_out) ||
		!copy_path(link_path, link_len, link_buf, err_out)) {
		return 0;
	}
	if (link(existing_buf, link_buf) != 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	return 1;
#endif
}

// Creates an empty file at `path` that is its user's own and takes its other rights from the folder, as one the game did
// not make would be (used by tests). On Windows an elevated program's files are the Administrators' unless it names
// their owner. Returns 1 on success.
int64_t pmr_lock_make_own_file(const uint8_t *path, int64_t length, int64_t *err_out) {
#ifdef _WIN32
	wchar_t wide[PATH_MOST];
	if (!widen(path, length, wide, err_out)) return 0;
	PSID user = pmr_win_user_sid(err_out);
	if (user == NULL) return 0;
	SECURITY_DESCRIPTOR sd;
	if (!InitializeSecurityDescriptor(&sd, SECURITY_DESCRIPTOR_REVISION) ||
		!SetSecurityDescriptorOwner(&sd, user, FALSE)) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	SECURITY_ATTRIBUTES sa = {(DWORD)sizeof sa, &sd, FALSE};
	HANDLE file = CreateFileW(wide, GENERIC_WRITE, 0, &sa, CREATE_NEW, FILE_ATTRIBUTE_NORMAL, NULL);
	if (file == INVALID_HANDLE_VALUE) {
		*err_out = (int64_t)GetLastError();
		return 0;
	}
	CloseHandle(file);
	return 1;
#else
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return 0;
	int fd = open(buf, O_WRONLY | O_CREAT | O_EXCL | O_CLOEXEC, (mode_t)0644);
	if (fd < 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	close(fd);
	return 1;
#endif
}

// Has every later check of a lock file's owner refuse it (used by Unix tests; no-op on Windows).
void pmr_lock_refuse_owners(void) {
#ifndef _WIN32
	owners_refused = 1;
#endif
}

// Sets the Unix process umask and returns the previous mask (used by Unix tests).
int64_t pmr_lock_set_umask(int64_t mask) {
#ifdef _WIN32
	(void)mask;
	return 0;
#else
	return (int64_t)umask((mode_t)(mask & 0777));
#endif
}
