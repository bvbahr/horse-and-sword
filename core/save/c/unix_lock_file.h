// How the lock files of the save, the player's key and the options are made and taken away on Unix. A call that makes
// one and then refuses it removes it: left behind, it would be refused at every later start, on some disks also after
// they have been set right. Included after the feature macros of the file that includes it.
#ifndef PMR_UNIX_LOCK_FILE_H
#define PMR_UNIX_LOCK_FILE_H

#include <errno.h>
#include <fcntl.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>

// Opens the lock file at `path` with `flags` or, when there is none, makes it private and opens it for both reading and
// writing, as a lock of either kind may ask on a network disk; `*made_out` says which. Returns -1 with errno set.
static int pmr_unix_open_lock_file(const char *path, int flags, int *made_out) {
	int fd = -1;
	*made_out = 0;
	// another start can make the file, or remove the one it made, between the two openings
	for (int tries = 0; tries < 8; tries++) {
		do {
			fd = open(path, flags);
		} while (fd < 0 && errno == EINTR);
		if (fd >= 0 || errno != ENOENT) return fd;
		do {
			fd = open(path, (flags & ~O_ACCMODE) | O_RDWR | O_CREAT | O_EXCL, (mode_t)0600);
		} while (fd < 0 && errno == EINTR);
		if (fd >= 0) *made_out = 1;
		if (fd >= 0 || errno != EEXIST) return fd;
	}
	return fd;
}

// Removes the file at `path` that the caller made, holds open as `fd` and refuses. It goes by its name, so the name must
// still be that file's, or what has since been put there would go. Nothing else of the game removes it, as only the call
// that made a lock file does. One who holds its lock may be using it, so it stays, also where the holder is about to
// refuse it too: two starts at the very same moment can leave one. One who has it open and gets the lock later finds a
// file without a name, which the check after locking refuses. Something outside the game that puts another file under
// the name between the last look and the removal loses that file.
static void pmr_unix_remove_made(const char *path, int fd) {
	// granted again where the caller holds it; a disk that takes no lock has no holder to leave it to
	while (flock(fd, LOCK_EX | LOCK_NB) != 0) {
		if (errno == EWOULDBLOCK) return;
		if (errno != EINTR) break;
	}
	struct stat held;
	struct stat named;
	if (fstat(fd, &held) == 0 && lstat(path, &named) == 0 && held.st_dev == named.st_dev && held.st_ino == named.st_ino) {
		(void)unlink(path);
	}
}

#endif
