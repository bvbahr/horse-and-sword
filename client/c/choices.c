// The lock that keeps concurrent clients from racing over options.json, for client/choices.pmr: pomar's std/os has no
// file lock. A lock belongs to an open file and goes when the file is unlocked or closed, or the program ends, however
// it ends.
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <io.h>
#include <windows.h>
#else
#include <errno.h>
#include <sys/file.h>
#endif
#include <stdint.h>

// Takes a shared (`exclusive == 0`) or exclusive (`exclusive != 0`) lock on the file open as `fd`, waiting until it is
// granted: 0 when taken, -1 on failure.
int64_t pmr_choices_lock(int64_t fd, int64_t exclusive) {
#ifdef _WIN32
	HANDLE file = (HANDLE)_get_osfhandle((int)fd);
	if (file == INVALID_HANDLE_VALUE) return -1;
	OVERLAPPED at = {0};
	DWORD flags = exclusive ? LOCKFILE_EXCLUSIVE_LOCK : 0;
	return LockFileEx(file, flags, 0, 1, 0, &at) ? 0 : -1;
#else
	int op = exclusive ? LOCK_EX : LOCK_SH;
	while (flock((int)fd, op) != 0) {
		if (errno != EINTR) return -1;
	}
	return 0;
#endif
}

// Releases the lock held on `fd`: 0 when released, -1 on failure.
int64_t pmr_choices_unlock(int64_t fd) {
#ifdef _WIN32
	HANDLE file = (HANDLE)_get_osfhandle((int)fd);
	if (file == INVALID_HANDLE_VALUE) return -1;
	OVERLAPPED at = {0};
	return UnlockFileEx(file, 0, 1, 0, &at) ? 0 : -1;
#else
	while (flock((int)fd, LOCK_UN) != 0) {
		if (errno != EINTR) return -1;
	}
	return 0;
#endif
}
