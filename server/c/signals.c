// What asks a server to end, for core/net/serve's host to save on: pomar's std cannot catch a signal, so this is the one
// place the operating system's own API for it is touched. Whoever is told only sets a flag, which the server's main thread
// looks at.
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
#include <signal.h>

static volatile sig_atomic_t caught = 0;

static void on_signal(int number) {
	(void)number;
	caught = 1;
}

// Has what asks the process to end set the flag from now on, instead of ending it: 0, or the system's number for why
// not all of it will.
int64_t pmr_signals_catch(void) {
	signal(SIGINT, on_signal);
	signal(SIGTERM, on_signal);
	return 0;
}
#endif

// 1 once the server was asked to end, else 0.
int64_t pmr_signals_caught(void) {
	return caught;
}
