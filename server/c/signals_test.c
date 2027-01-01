// POSIX test harness for server/signals_test.pmr: forks clean child processes so signal dispositions and `caught`
// never pollute the test runner, and spawns the built server binary with an explicit SIGHUP disposition regardless of
// what the outer shell inherited.
#if !defined(_WIN32) && !defined(_POSIX_C_SOURCE)
#define _POSIX_C_SOURCE 200809L
#endif
#include <stdint.h>

#ifdef _WIN32
int64_t pmr_signals_test_probe(int64_t mode) {
	(void)mode;
	return 0;
}
int64_t pmr_signals_test_spawn_server(
	const uint8_t *exe,
	const uint8_t *hosting,
	const uint8_t *save_path,
	const uint8_t *resume_path,
	const uint8_t *log_path,
	int64_t ignore_hup
) {
	(void)exe;
	(void)hosting;
	(void)save_path;
	(void)resume_path;
	(void)log_path;
	(void)ignore_hup;
	return 0;
}
int64_t pmr_signals_test_send(int64_t pid, int64_t which) {
	(void)pid;
	(void)which;
	return 0;
}
int64_t pmr_signals_test_poll(int64_t pid) {
	(void)pid;
	return 0;
}
#else
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <stddef.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

extern int64_t pmr_signals_catch(void);
extern int64_t pmr_signals_caught(void);

static int prepare_signals(int ignore_hup) {
	sigset_t set;
	if (sigemptyset(&set) != 0) return -1;
	if (sigaddset(&set, SIGHUP) != 0) return -1;
	if (sigaddset(&set, SIGINT) != 0) return -1;
	if (sigaddset(&set, SIGTERM) != 0) return -1;
	if (sigaddset(&set, SIGPIPE) != 0) return -1;
	if (sigprocmask(SIG_UNBLOCK, &set, NULL) != 0) return -1;

	struct sigaction dfl;
	memset(&dfl, 0, sizeof dfl);
	dfl.sa_handler = SIG_DFL;
	if (sigemptyset(&dfl.sa_mask) != 0) return -1;
	if (sigaction(SIGINT, &dfl, NULL) != 0) return -1;
	if (sigaction(SIGTERM, &dfl, NULL) != 0) return -1;
	// as a shell leaves it: a server that wrote to a reader that has gone would die of it
	if (sigaction(SIGPIPE, &dfl, NULL) != 0) return -1;

	struct sigaction hup = dfl;
	hup.sa_handler = ignore_hup ? SIG_IGN : SIG_DFL;
	if (sigaction(SIGHUP, &hup, NULL) != 0) return -1;
	return 0;
}

// Runs one isolated signal check in a forked child and returns 0 on success or a diagnostic code.
// mode 0: SIGHUP starts SIG_DFL -> caught() becomes 1 on SIGHUP.
// mode 1: SIGHUP starts SIG_IGN -> SIGHUP stays SIG_IGN and caught() stays 0, while SIGTERM sets caught() to 1.
// mode 2: SIGINT starts SIG_DFL -> caught() becomes 1 on SIGINT.
// mode 3: SIGTERM starts SIG_DFL -> caught() becomes 1 on SIGTERM.
int64_t pmr_signals_test_probe(int64_t mode) {
	pid_t pid = fork();
	if (pid < 0) return -1;
	if (pid == 0) {
		if (prepare_signals(mode == 1) != 0) _exit(10);
		if (pmr_signals_caught() != 0) _exit(11);
		if (pmr_signals_catch() != 0) _exit(12);
		if (pmr_signals_caught() != 0) _exit(13);
		if (mode == 0) {
			if (raise(SIGHUP) != 0) _exit(20);
			if (pmr_signals_caught() != 1) _exit(21);
		} else if (mode == 1) {
			struct sigaction after;
			if (sigaction(SIGHUP, NULL, &after) != 0) _exit(22);
			if ((after.sa_flags & SA_SIGINFO) != 0 || after.sa_handler != SIG_IGN) _exit(23);
			if (raise(SIGHUP) != 0) _exit(24);
			if (pmr_signals_caught() != 0) _exit(25);
			if (raise(SIGTERM) != 0) _exit(26);
			if (pmr_signals_caught() != 1) _exit(27);
		} else if (mode == 2) {
			if (raise(SIGINT) != 0) _exit(28);
			if (pmr_signals_caught() != 1) _exit(29);
		} else if (mode == 3) {
			if (raise(SIGTERM) != 0) _exit(30);
			if (pmr_signals_caught() != 1) _exit(31);
		} else {
			_exit(32);
		}
		_exit(0);
	}
	int status = 0;
	for (;;) {
		pid_t done = waitpid(pid, &status, 0);
		if (done == pid) break;
		if (done < 0 && errno == EINTR) continue;
		return -2;
	}
	if (WIFEXITED(status)) return WEXITSTATUS(status);
	if (WIFSIGNALED(status)) return 1000 + WTERMSIG(status);
	return -3;
}

// Spawns `exe` with explicit SIGHUP disposition (`ignore_hup` sets SIG_IGN, else SIG_DFL) and output redirected to
// `log_path`. Empty `save_path` / `resume_path` omit those flags. Returns the child pid, or -1 on fork error.
int64_t pmr_signals_test_spawn_server(
	const uint8_t *exe,
	const uint8_t *hosting,
	const uint8_t *save_path,
	const uint8_t *resume_path,
	const uint8_t *log_path,
	int64_t ignore_hup
) {
	pid_t pid = fork();
	if (pid < 0) return -1;
	if (pid == 0) {
		int log_fd = open((const char *)log_path, O_WRONLY | O_CREAT | O_TRUNC, 0600);
		if (log_fd < 0) _exit(120);
		if (dup2(log_fd, STDOUT_FILENO) < 0 || dup2(log_fd, STDERR_FILENO) < 0) _exit(121);
		if (log_fd > STDERR_FILENO) close(log_fd);
		int null_fd = open("/dev/null", O_RDONLY);
		if (null_fd >= 0) {
			(void)dup2(null_fd, STDIN_FILENO);
			if (null_fd > STDERR_FILENO) close(null_fd);
		}
		if (prepare_signals(ignore_hup != 0) != 0) _exit(122);

		char flag_port[] = "--port";
		char val_port[] = "0";
		char flag_seconds[] = "--seconds";
		char val_seconds[] = "30";
		char flag_hosting[] = "--hosting";
		char flag_save[] = "--save";
		char flag_resume[] = "--resume";
		char *argv[14];
		int argc = 0;
		argv[argc++] = (char *)(uintptr_t)exe;
		argv[argc++] = flag_port;
		argv[argc++] = val_port;
		argv[argc++] = flag_seconds;
		argv[argc++] = val_seconds;
		argv[argc++] = flag_hosting;
		argv[argc++] = (char *)(uintptr_t)hosting;
		if (save_path[0] != '\0') {
			argv[argc++] = flag_save;
			argv[argc++] = (char *)(uintptr_t)save_path;
		}
		if (resume_path[0] != '\0') {
			argv[argc++] = flag_resume;
			argv[argc++] = (char *)(uintptr_t)resume_path;
		}
		argv[argc] = NULL;
		execv((const char *)exe, argv);
		_exit(127);
	}
	return (int64_t)pid;
}

// Sends a signal to `pid`: 1 = SIGHUP, 2 = SIGTERM, 4 = SIGINT, anything else = SIGKILL. Returns 0 on success or errno.
int64_t pmr_signals_test_send(int64_t pid, int64_t which) {
	if (pid <= 0) return EINVAL;
	int sig = which == 1 ? SIGHUP : which == 2 ? SIGTERM : which == 4 ? SIGINT : SIGKILL;
	if (kill((pid_t)pid, sig) != 0) return errno ? errno : -1;
	return 0;
}

// Non-blocking poll of `pid`: -2 while still running, >= 0 exit code, 1000 + signal if signalled, -1 on error.
int64_t pmr_signals_test_poll(int64_t pid) {
	int status = 0;
	pid_t got;
	do {
		got = waitpid((pid_t)pid, &status, WNOHANG);
	} while (got < 0 && errno == EINTR);
	if (got == 0) return -2;
	if (got < 0) return -1;
	if (WIFEXITED(status)) return WEXITSTATUS(status);
	if (WIFSIGNALED(status)) return 1000 + WTERMSIG(status);
	return -3;
}
#endif
