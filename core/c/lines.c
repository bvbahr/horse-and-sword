// The queue of core/lines.pmr and the one thread that writes it. A record in the ring is four bytes, its length and its
// stream, and then the line with its newline.
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#else
#define _GNU_SOURCE
#include <errno.h>
#include <poll.h>
#include <pthread.h>
#include <signal.h>
#include <time.h>
#include <unistd.h>
#endif
#include <stdint.h>
#include <stdio.h>
#include <string.h>

// The ring has room for the whole readout of a battle's fighters, so that nobody waits for one. A record of it takes
// no more than RECORD bytes, which is also what a thread stages and what the writer holds.
#define RING (1024 * 1024)
#define RECORD (64 * 1024)

#if defined(_MSC_VER)
#define OWN_THREAD __declspec(thread)
#else
#define OWN_THREAD __thread
#endif

#ifdef _WIN32
static SRWLOCK lock = SRWLOCK_INIT;
static CONDITION_VARIABLE queued = CONDITION_VARIABLE_INIT;
static void take(void) { AcquireSRWLockExclusive(&lock); }
static void give(void) { ReleaseSRWLockExclusive(&lock); }
static void await_queued(void) { SleepConditionVariableSRW(&queued, &lock, INFINITE, 0); }
static void tell_queued(void) { WakeConditionVariable(&queued); }
static int64_t now_ms(void) { return (int64_t)GetTickCount64(); }
static void nap(void) { Sleep(1); }

// A write that fails has nobody to be told of: there is no console, or its reader is gone.
static void put(int stream, const uint8_t *bytes, size_t count) {
	HANDLE to = GetStdHandle(stream == 1 ? STD_OUTPUT_HANDLE : STD_ERROR_HANDLE);
	DWORD done = 0;
	while (count > 0 && WriteFile(to, bytes, (DWORD)count, &done, NULL) && done > 0) {
		bytes += done;
		count -= done;
	}
}
#else
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t queued = PTHREAD_COND_INITIALIZER;
static void take(void) { pthread_mutex_lock(&lock); }
static void give(void) { pthread_mutex_unlock(&lock); }
static void await_queued(void) { pthread_cond_wait(&queued, &lock); }
static void tell_queued(void) { pthread_cond_signal(&queued); }
static int64_t now_ms(void) {
	struct timespec now;
	clock_gettime(CLOCK_MONOTONIC, &now);
	return (int64_t)now.tv_sec * 1000 + now.tv_nsec / 1000000;
}
static void nap(void) {
	struct timespec millisecond = {0, 1000000};
	nanosleep(&millisecond, NULL);
}

// A write that fails has nobody to be told of: there is no console, or its reader is gone.
static void put(int stream, const uint8_t *bytes, size_t count) {
	while (count > 0) {
		ssize_t done = write(stream, bytes, count);
		if (done < 0 && errno == EINTR) continue;
		// whoever shares the stream has set it not to wait, so its room is waited for here
		if (done < 0 && errno == EAGAIN) {
			struct pollfd room = {stream, POLLOUT, 0};
			poll(&room, 1, -1);
			continue;
		}
		if (done <= 0) return;
		bytes += done;
		count -= (size_t)done;
	}
}
#endif

static uint8_t ring[RING];
static size_t first, used;
static long long left_out;   // lines not queued since their count last was
static int writing;          // the writer holds a line that it has not written
static int started;

static void copy_in(size_t at, const void *from, size_t count) {
	at %= RING;
	size_t run = count < RING - at ? count : RING - at;
	memcpy(ring + at, from, run);
	memcpy(ring, (const uint8_t *)from + run, count - run);
}

static void copy_out(size_t at, void *to, size_t count) {
	at %= RING;
	size_t run = count < RING - at ? count : RING - at;
	memcpy(to, ring + at, run);
	memcpy((uint8_t *)to + run, ring, count - run);
}

// Queues a line if there is room for the whole of it.
static int push(int stream, const uint8_t *line, size_t count) {
	uint32_t head = (uint32_t)(count + 1) << 2 | (uint32_t)stream;
	size_t size = sizeof head + count + 1;
	if (size > RING - used) return 0;
	copy_in(first + used, &head, sizeof head);
	copy_in(first + used + sizeof head, line, count);
	copy_in(first + used + sizeof head + count, "\n", 1);
	used += size;
	return 1;
}

// Queues the count of the lines left out, where `behind` more bytes fit after it. It goes with the first line that is
// queued again, or alone once all that was queued before the gap is written: one gap is told once, where it is.
static void push_left_out(size_t behind) {
	char words[80];
	if (left_out == 0) return;
	size_t length = (size_t)snprintf(words, sizeof words, "(lines left out for want of room: %lld)", left_out);
	if (sizeof(uint32_t) + length + 1 + behind > RING - used) return;
	push(2, (const uint8_t *)words, length);
	left_out = 0;
}

static void write_queued(void) {
	static uint8_t line[RECORD];
	take();
	for (;;) {
		if (used == 0) push_left_out(0);
		if (used == 0) {
			await_queued();
			continue;
		}
		uint32_t head;
		copy_out(first, &head, sizeof head);
		size_t count = head >> 2;
		copy_out(first + sizeof head, line, count);
		first = (first + sizeof head + count) % RING;
		used -= sizeof head + count;
		writing = 1;
		give();
		put((int)(head & 3), line, count);
		take();
		writing = 0;
	}
}

#ifdef _WIN32
static DWORD WINAPI writer(LPVOID unused) {
	(void)unused;
	write_queued();
	return 0;
}
static int start(void) {
	HANDLE thread = CreateThread(NULL, 0, writer, NULL, 0, NULL);
	if (thread) CloseHandle(thread);
	return thread != NULL;
}
#else
static void *writer(void *unused) {
	// a reader that has gone is to fail the write, not to end the program
	sigset_t gone;
	sigemptyset(&gone);
	sigaddset(&gone, SIGPIPE);
	pthread_sigmask(SIG_BLOCK, &gone, NULL);
	write_queued();
	return unused;
}
static int start(void) {
	pthread_t thread;
	if (pthread_create(&thread, NULL, writer, NULL) != 0) return 0;
	pthread_detach(thread);
	return 1;
}
#endif

int64_t pmr_lines_record(void) { return RECORD; }

uint8_t *pmr_lines_stage(void) {
	static OWN_THREAD uint8_t stage[RECORD];
	return stage;
}

void pmr_lines_say(int64_t stream, const uint8_t *line, int64_t count) {
	size_t size = sizeof(uint32_t) + (size_t)count + 1;
	// a line longer than a record is left out like one there is no room for, and its gap is told once with theirs
	int fits = size <= RECORD;
	take();
	if (!started) started = start();
	if (fits) push_left_out(size);
	if (!fits || left_out > 0 || !push((int)stream, line, (size_t)count)) left_out++;
	tell_queued();
	give();
}

// Waits a second at most for all that was queued to be written.
void pmr_lines_finish(void) {
	int64_t until = now_ms() + 1000;
	for (;;) {
		take();
		int pending = used > 0 || left_out > 0 || writing;
		give();
		if (!pending || now_ms() >= until) return;
		nap();
	}
}
