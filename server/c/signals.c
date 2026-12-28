// What asks a server to end, for core/net/serve's host to save on: pomar's std cannot catch a signal, so this is the one
// place the operating system's own API for it is touched. Whoever is told only sets a flag, which the server's main thread
// looks at.
#if !defined(_WIN32) && !defined(_POSIX_C_SOURCE)
#define _POSIX_C_SOURCE 200809L
#endif
#include <stdint.h>

#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

static volatile LONG caught = 0;

// Windows ends the process as soon as it is answered that the console may close or the session end, and by itself some
// seconds after it asked. So the one it asked never answers: the process is gone once the main thread has saved.
static void end_unanswered(void) {
	InterlockedExchange(&caught, 1);
	Sleep(INFINITE);
}

// Called on a thread of its own for each event.
static BOOL WINAPI on_console(DWORD event) {
	if (event == CTRL_C_EVENT || event == CTRL_BREAK_EVENT) InterlockedExchange(&caught, 1);
	else end_unanswered();
	return TRUE;
}

static LRESULT CALLBACK on_message(HWND window, UINT message, WPARAM ends, LPARAM what) {
	if (message == WM_ENDSESSION && ends) end_unanswered();
	// taskkill asks a program to end by closing its windows. This one stays, for a session that ends meanwhile.
	if (message == WM_CLOSE) {
		InterlockedExchange(&caught, 1);
		return 0;
	}
	return DefWindowProcW(window, message, ends, what);
}

struct opening { HANDLE done; DWORD error; };

// A program that has loaded user32, as pomar's runtime does, is told of a log off or a shutdown through its windows and not
// its console. This one is never shown, and takes messages on a thread of its own, since it does not answer the last.
static DWORD WINAPI watch_session(void *argument) {
	struct opening *opening = argument;
	WNDCLASSW class = { .lpfnWndProc = on_message, .hInstance = GetModuleHandleW(NULL), .lpszClassName = L"session watch" };
	HWND window = RegisterClassW(&class) ? CreateWindowExW(0, class.lpszClassName, L"", WS_OVERLAPPED, 0, 0, 0, 0, NULL, NULL, class.hInstance, NULL) : NULL;
	opening->error = window ? 0 : GetLastError();
	SetEvent(opening->done);
	MSG message;
	while (window && GetMessageW(&message, NULL, 0, 0) > 0) DispatchMessageW(&message);
	return 0;
}

int64_t pmr_signals_catch(void) {
	if (!SetConsoleCtrlHandler(on_console, TRUE)) return GetLastError();
	struct opening opening = { CreateEventW(NULL, TRUE, FALSE, NULL), 0 };
	if (!opening.done) return GetLastError();
	HANDLE watch = CreateThread(NULL, 0, watch_session, &opening, 0, NULL);
	if (watch) {
		WaitForSingleObject(opening.done, INFINITE);
		CloseHandle(watch);
	} else {
		opening.error = GetLastError();
	}
	CloseHandle(opening.done);
	return opening.error;
}
#else
#include <errno.h>
#include <signal.h>
#include <stdatomic.h>
#include <stddef.h>
#include <string.h>

_Static_assert(ATOMIC_INT_LOCK_FREE == 2, "signal flag must be lock-free");

static _Atomic int caught = 0;

static void on_signal(int number) {
	(void)number;
	atomic_store_explicit(&caught, 1, memory_order_relaxed);
}

static int install(int number, const struct sigaction *action, int keep_ignored) {
	if (keep_ignored) {
		struct sigaction previous;
		if (sigaction(number, NULL, &previous) != 0) return errno ? errno : -1;
		if ((previous.sa_flags & SA_SIGINFO) == 0 && previous.sa_handler == SIG_IGN) return 0;
	}
	if (sigaction(number, action, NULL) != 0) return errno ? errno : -1;
	return 0;
}

// Has what asks the process to end set the flag from now on, instead of ending it: 0, or the system's number for why
// not all of it will. A SIGHUP that was already ignored (as under nohup) stays ignored.
int64_t pmr_signals_catch(void) {
	struct sigaction action;
	memset(&action, 0, sizeof action);
	action.sa_handler = on_signal;
	action.sa_flags = SA_RESTART;
	if (sigemptyset(&action.sa_mask) != 0) return errno ? errno : -1;
	int first = 0;
	int err = install(SIGINT, &action, 0);
	if (err != 0 && first == 0) first = err;
	err = install(SIGTERM, &action, 0);
	if (err != 0 && first == 0) first = err;
	err = install(SIGHUP, &action, 1);
	if (err != 0 && first == 0) first = err;
	return first;
}
#endif

// 1 once the server was asked to end, else 0.
int64_t pmr_signals_caught(void) {
#ifdef _WIN32
	return InterlockedCompareExchange(&caught, 0, 0) != 0 ? 1 : 0;
#else
	return atomic_load_explicit(&caught, memory_order_relaxed) != 0 ? 1 : 0;
#endif
}
