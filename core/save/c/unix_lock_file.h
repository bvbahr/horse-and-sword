// A lock file on Unix is its user's own, and on a disk that gives every file another owner none is to be made: it would
// be refused, and left there it has the options refused from the next start on. Taking a refused one away again is no
// way out, as that goes by name, and other starts open and lock what is under that name. Included after the feature
// macros of the file that includes it.
#ifndef PMR_UNIX_LOCK_FILE_H
#define PMR_UNIX_LOCK_FILE_H

#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <unistd.h>

// Set by tests, to have every owner be another's, as on such a disk. It only refuses more.
static int pmr_unix_owners_refused = 0;

static int pmr_unix_is_anothers(uid_t owner) {
	return owner != geteuid() || pmr_unix_owners_refused;
}

// Whether a lock file made at `path`, where there is none, would be another's. Told by a file of this call's own beside
// it, under a name nobody else has, which goes again at once. Where that cannot be made or looked at, nothing is
// concluded: the making of the lock file then says what is wrong, and a read-only folder is still read.
static int pmr_unix_would_be_anothers(const char *path) {
	struct stat st;
	if (lstat(path, &st) == 0 || errno != ENOENT) return 0;
	char own[4096 + 8];
	int length = snprintf(own, sizeof own, "%s-XXXXXX", path);
	if (length < 0 || (size_t)length >= sizeof own) return 0;
	int fd = mkstemp(own);
	if (fd < 0) return 0;
	int anothers = fstat(fd, &st) == 0 && pmr_unix_is_anothers(st.st_uid);
	close(fd);
	(void)unlink(own);
	return anothers;
}

#endif
