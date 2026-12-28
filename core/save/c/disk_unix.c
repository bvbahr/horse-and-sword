// Unix lasting file operations and error text for core/save/disk_unix.pmr: uses one opened parent directory
// descriptor for create/unlink/rename/sync (preventing symlink-plus-`..` mismatch and TOCTOU), fixed-width bounded
// attempt names, exact errno preservation across cleanup, and macOS F_FULLFSYNC with fsync fallback.
#ifndef __APPLE__
#ifndef _POSIX_C_SOURCE
#define _POSIX_C_SOURCE 200809L
#endif
#endif

#include <errno.h>
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

#define PATH_MOST 4096
#define PARTIAL_SUFFIX_LEN 25

static int copy_path(const uint8_t *path, int64_t length, char *out, int64_t *err_out) {
	if (length <= 0 || memchr(path, 0, (size_t)length) != NULL) {
		*err_out = EINVAL;
		return 0;
	}
	if (length >= PATH_MOST) {
		*err_out = ENAMETOOLONG;
		return 0;
	}
	memcpy(out, path, (size_t)length);
	out[length] = '\0';
	return 1;
}

static int copy_name(const uint8_t *name, int64_t length, char *out, int64_t *err_out) {
	if (length <= 0 || memchr(name, 0, (size_t)length) != NULL || memchr(name, '/', (size_t)length) != NULL) {
		*err_out = EINVAL;
		return 0;
	}
	if (length >= PATH_MOST) {
		*err_out = ENAMETOOLONG;
		return 0;
	}
	memcpy(out, name, (size_t)length);
	out[length] = '\0';
	return 1;
}

// Formats `<prefix>.<16-lowercase-hex>.partial` with constant length from attempt 0 onward so partial basenames
// never grow mid-session past NAME_MAX.
static int format_partial_name(const uint8_t *prefix, int64_t prefix_len, int64_t attempt, char *out, int64_t *err_out) {
	if (prefix_len <= 0 || memchr(prefix, 0, (size_t)prefix_len) != NULL || memchr(prefix, '/', (size_t)prefix_len) != NULL) {
		*err_out = EINVAL;
		return 0;
	}
	char suffix[32];
	int suffix_len = snprintf(suffix, sizeof suffix, ".%016" PRIx64 ".partial", (uint64_t)attempt);
	if (suffix_len != PARTIAL_SUFFIX_LEN || prefix_len + suffix_len >= PATH_MOST) {
		*err_out = ENAMETOOLONG;
		return 0;
	}
	memcpy(out, prefix, (size_t)prefix_len);
	memcpy(out + prefix_len, suffix, (size_t)suffix_len);
	out[prefix_len + suffix_len] = '\0';
	return 1;
}

// Opens folder `path` read-only for create/unlink/rename/sync. Returns 1 on success.
int64_t pmr_disk_open_dir(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *err_out) {
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return 0;
	int fd;
	do {
		fd = open(buf, O_RDONLY | O_DIRECTORY | O_CLOEXEC);
	} while (fd < 0 && errno == EINTR);
	if (fd < 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	*handle_out = (int64_t)fd;
	return 1;
}

// Exclusively creates attempt `attempt`'s partial file inside `dir_fd` with mode `perm` (never following symlinks).
// Returns 1 on success.
int64_t pmr_disk_create_new_at(int64_t dir_fd, const uint8_t *name_prefix, int64_t name_prefix_len, int64_t attempt, int64_t perm, int64_t *handle_out, int64_t *err_out) {
	char partial_name[PATH_MOST];
	if (!format_partial_name(name_prefix, name_prefix_len, attempt, partial_name, err_out)) return 0;
	int fd;
	do {
		fd = openat((int)dir_fd, partial_name, O_WRONLY | O_CREAT | O_EXCL | O_CLOEXEC, (mode_t)(perm & 07777));
	} while (fd < 0 && errno == EINTR);
	if (fd < 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	*handle_out = (int64_t)fd;
	return 1;
}

// Enforces exact mode `perm` on an opened descriptor so a restrictive process umask cannot strip owner permissions
// from private saves or player keys. Returns 1 on success.
int64_t pmr_disk_fchmod(int64_t fd, int64_t perm, int64_t *err_out) {
	while (fchmod((int)fd, (mode_t)(perm & 07777)) != 0) {
		if (errno == EINTR) continue;
		*err_out = (int64_t)errno;
		return 0;
	}
	return 1;
}

// Writes all `length` bytes of `data` to `fd`. Returns 1 on success.
int64_t pmr_disk_write_all(int64_t fd, const uint8_t *data, int64_t length, int64_t *err_out) {
	int64_t done = 0;
	while (done < length) {
		ssize_t wrote = write((int)fd, data + done, (size_t)(length - done));
		if (wrote < 0) {
			if (errno == EINTR) continue;
			*err_out = (int64_t)errno;
			return 0;
		}
		if (wrote == 0) {
			*err_out = (int64_t)EIO;
			return 0;
		}
		done += (int64_t)wrote;
	}
	return 1;
}

// Flushes `fd` to lasting storage. On macOS, tries F_FULLFSYNC first and falls back to fsync on filesystems that do
// not support it. Returns 1 on success.
int64_t pmr_disk_sync(int64_t fd, int64_t *err_out) {
#ifdef __APPLE__
	while (fcntl((int)fd, F_FULLFSYNC) != 0) {
		int code = errno;
		if (code == EINTR) continue;
		if (code == ENOTSUP || code == EOPNOTSUPP || code == EINVAL || code == ENOTTY) {
			while (fsync((int)fd) != 0) {
				if (errno == EINTR) continue;
				*err_out = (int64_t)errno;
				return 0;
			}
			return 1;
		}
		*err_out = (int64_t)code;
		return 0;
	}
	return 1;
#else
	while (fsync((int)fd) != 0) {
		if (errno == EINTR) continue;
		*err_out = (int64_t)errno;
		return 0;
	}
	return 1;
#endif
}

// Closes `fd`. Never retries on EINTR because POSIX leaves the descriptor state unspecified (and closed on Linux).
int64_t pmr_disk_close(int64_t fd, int64_t *err_out) {
	if (close((int)fd) != 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	return 1;
}

// Atomically renames attempt `attempt`'s partial over `target_name` inside `dir_fd`. Returns 1 on success.
int64_t pmr_disk_rename_at(int64_t dir_fd, const uint8_t *name_prefix, int64_t name_prefix_len, int64_t attempt, const uint8_t *target_name, int64_t target_name_len, int64_t *err_out) {
	char partial_name[PATH_MOST];
	char dst_name[PATH_MOST];
	if (!format_partial_name(name_prefix, name_prefix_len, attempt, partial_name, err_out) ||
		!copy_name(target_name, target_name_len, dst_name, err_out)) {
		return 0;
	}
	if (renameat((int)dir_fd, partial_name, (int)dir_fd, dst_name) != 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	return 1;
}

// Removes attempt `attempt`'s partial inside `dir_fd`, retrying EINTR and treating ENOENT as already clean.
// Returns 1 on success (`*err_out = 0`), or 0 with `*err_out = errno`.
int64_t pmr_disk_unlink_at(int64_t dir_fd, const uint8_t *name_prefix, int64_t name_prefix_len, int64_t attempt, int64_t *err_out) {
	char partial_name[PATH_MOST];
	if (!format_partial_name(name_prefix, name_prefix_len, attempt, partial_name, err_out)) return 0;
	while (unlinkat((int)dir_fd, partial_name, 0) != 0) {
		int code = errno;
		if (code == EINTR) continue;
		if (code == ENOENT) {
			*err_out = 0;
			return 1;
		}
		*err_out = (int64_t)code;
		return 0;
	}
	*err_out = 0;
	return 1;
}

int64_t pmr_disk_invalid_path_error(void) {
	return (int64_t)EINVAL;
}

int64_t pmr_disk_errno_ebadf(void) {
	return (int64_t)EBADF;
}

int64_t pmr_disk_errno_eacces(void) {
	return (int64_t)EACCES;
}

// Opens an existing file read-only (used by Unix tests to induce a deterministic EBADF write failure).
int64_t pmr_disk_open_readonly(const uint8_t *path, int64_t length, int64_t *handle_out, int64_t *err_out) {
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return 0;
	int fd;
	do {
		fd = open(buf, O_RDONLY | O_CLOEXEC);
	} while (fd < 0 && errno == EINTR);
	if (fd < 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	*handle_out = (int64_t)fd;
	return 1;
}

// Sets the process umask and returns the previous mask (used by Unix tests).
int64_t pmr_disk_set_umask(int64_t mask) {
	return (int64_t)umask((mode_t)(mask & 0777));
}

// Returns the inode (`st_ino`) of `path` without following symlinks (used by Unix tests).
int64_t pmr_disk_file_inode(const uint8_t *path, int64_t length, int64_t *ino_out, int64_t *err_out) {
	char buf[PATH_MOST];
	if (!copy_path(path, length, buf, err_out)) return 0;
	struct stat st;
	if (lstat(buf, &st) != 0) {
		*err_out = (int64_t)errno;
		return 0;
	}
	*ino_out = (int64_t)st.st_ino;
	return 1;
}

// Writes the OS message for errno `code` into `buf` without heap allocation. Returns the number of bytes written.
int64_t pmr_disk_error_text(int64_t code, uint8_t *buf, int64_t cap) {
	if (cap <= 1) return 0;
	char tmp[256];
	tmp[0] = '\0';
	const char *msg = NULL;
#if defined(__GLIBC__) && (!defined(__USE_XOPEN2K) || defined(__USE_GNU))
	msg = strerror_r((int)code, tmp, sizeof tmp);
#else
	if (strerror_r((int)code, tmp, sizeof tmp) == 0) {
		msg = tmp;
	}
#endif
	if (msg == NULL || msg[0] == '\0') {
		int n = snprintf((char *)buf, (size_t)cap, "errno %lld", (long long)code);
		if (n < 0) return 0;
		return n >= cap ? cap - 1 : (int64_t)n;
	}
	size_t len = strlen(msg);
	if ((int64_t)len >= cap) len = (size_t)(cap - 1);
	memcpy(buf, msg, len);
	buf[len] = '\0';
	return (int64_t)len;
}
