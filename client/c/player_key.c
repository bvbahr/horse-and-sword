// The lock that keeps two clients from holding one player key, for client/player_key.pmr: pomar's std/os has no file
// lock. A lock belongs to an open file and goes when the file is closed or the program ends, however it ends.
#ifdef _WIN32
#include <io.h>
#include <windows.h>
#else
#include <errno.h>
#include <sys/file.h>
#endif
#include <stdint.h>

// Takes the lock on the file open as `fd`, without waiting: 0 when it is taken, 1 when another holds it, -1 on failure.
int64_t pmr_key_lock(int64_t fd) {
#ifdef _WIN32
	HANDLE file = (HANDLE)_get_osfhandle((int)fd);
	OVERLAPPED at = {0};
	if (LockFileEx(file, LOCKFILE_EXCLUSIVE_LOCK | LOCKFILE_FAIL_IMMEDIATELY, 0, 1, 0, &at)) return 0;
	return GetLastError() == ERROR_LOCK_VIOLATION ? 1 : -1;
#else
	if (flock((int)fd, LOCK_EX | LOCK_NB) == 0) return 0;
	return errno == EWOULDBLOCK ? 1 : -1;
#endif
}
