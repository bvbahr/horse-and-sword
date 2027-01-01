// Stands the standard streams on pipes that core/lines_linux_test.pmr holds, so that the test says when they are read.
#define _GNU_SOURCE   // for a pipe's size
#include <fcntl.h>
#include <poll.h>
#include <signal.h>
#include <stdint.h>
#include <unistd.h>

static int kept[3], reading[3];

// Each stream on a pipe of its own of one page, or both on one when `together`.
void pmr_lines_test_stand(int64_t together) {
	signal(SIGPIPE, SIG_DFL);
	for (int stream = 1; stream <= 2; stream++) kept[stream] = dup(stream);
	for (int stream = 1; stream <= 2; stream++) {
		int ends[2];
		if (stream == 2 && together) {
			dup2(1, 2);
			reading[2] = -1;
		} else if (pipe(ends) == 0) {
			fcntl(ends[1], F_SETPIPE_SZ, 4096);
			dup2(ends[1], stream);
			close(ends[1]);
			reading[stream] = ends[0];
		}
	}
}

// What there is on the pipe of `stream`, waited for no longer than `wait_ms`: how many bytes.
int64_t pmr_lines_test_read(int64_t stream, uint8_t *into, int64_t capacity, int64_t wait_ms) {
	struct pollfd end = {reading[stream], POLLIN, 0};
	if (poll(&end, 1, (int)wait_ms) <= 0) return 0;
	ssize_t got = read(reading[stream], into, (size_t)capacity);
	return got > 0 ? got : 0;
}

void pmr_lines_test_leave(int64_t stream) {
	close(reading[stream]);
	reading[stream] = -1;
}

void pmr_lines_test_shut(int64_t stream) { close((int)stream); }

// A write to `stream` then says there is no room, where it would wait for some.
void pmr_lines_test_no_wait(int64_t stream) { fcntl((int)stream, F_SETFL, fcntl((int)stream, F_GETFL) | O_NONBLOCK); }

void pmr_lines_test_restore(void) {
	for (int stream = 1; stream <= 2; stream++) {
		dup2(kept[stream], stream);
		close(kept[stream]);
		if (reading[stream] >= 0) close(reading[stream]);
	}
}
