// The signals that end a server for core/net/serve's host to save on: pomar's std cannot catch a signal, so this is the
// one place the operating system's signal API is touched. The handler only sets a flag, which the server's main thread
// looks at.
#include <signal.h>
#include <stdint.h>

static volatile sig_atomic_t caught = 0;

static void on_signal(int number) {
	(void)number;
	caught = 1;
}

// Has SIGINT and SIGTERM set the flag from now on, instead of ending the process.
void pmr_signals_catch(void) {
	signal(SIGINT, on_signal);
	signal(SIGTERM, on_signal);
}

// 1 once a signal has come, else 0.
int64_t pmr_signals_caught(void) {
	return caught;
}
