// The pipe that server/console_linux_test.pmr hands a server for its console, which the test fills, drains or leaves.
#define _GNU_SOURCE   // for pipe2 and a pipe's size
#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

// A pipe of one page, neither end of which outlives an exec: 0, or -1.
int64_t pmr_console_test_pipe(int64_t *read_end, int64_t *write_end) {
	int ends[2];
	if (pipe2(ends, O_CLOEXEC) != 0) return -1;
	if (fcntl(ends[1], F_SETPIPE_SZ, 4096) < 0) {
		close(ends[0]);
		close(ends[1]);
		return -1;
	}
	*read_end = ends[0];
	*write_end = ends[1];
	return 0;
}

// Fills the pipe to its brim with 'x', through a description of its own, so that the server's end stays one that waits.
// Returns the bytes put in, or -1.
int64_t pmr_console_test_fill(int64_t read_end) {
	char path[64];
	snprintf(path, sizeof path, "/proc/self/fd/%d", (int)read_end);
	int end = open(path, O_WRONLY | O_NONBLOCK);
	if (end < 0) return -1;
	char filler[4096];
	memset(filler, 'x', sizeof filler);
	int64_t filled = 0;
	size_t chunk = sizeof filler;
	int full = 0;
	while (!full) {
		ssize_t put = write(end, filler, chunk);
		if (put > 0) filled += put;
		else if (put < 0 && errno == EAGAIN && chunk > 1) chunk = 1;
		else if (put < 0 && errno == EAGAIN) full = 1;
		else break;
	}
	close(end);
	return full ? filled : -1;
}

// What there is on the pipe, waited for no longer than `wait_ms`: how many bytes, 0 if none came, -1 at its end.
int64_t pmr_console_test_read(int64_t read_end, uint8_t *into, int64_t capacity, int64_t wait_ms) {
	struct pollfd ready = { .fd = (int)read_end, .events = POLLIN };
	if (poll(&ready, 1, (int)wait_ms) <= 0) return 0;
	ssize_t got = read((int)read_end, into, (size_t)capacity);
	return got > 0 ? got : -1;
}

void pmr_console_test_close(int64_t end) {
	close((int)end);
}
