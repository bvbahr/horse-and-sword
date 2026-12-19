// Fine waits on Windows for core/net/pace_windows.pmr. A high-resolution waitable timer (Windows 10 1803 and later)
// wakes within about half a millisecond of when it is due. Where there is none, the system timer's period is raised
// to 1 ms once for the process, and a plain waitable timer then wakes at that period.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <timeapi.h>
#include <stdint.h>

#ifndef CREATE_WAITABLE_TIMER_HIGH_RESOLUTION
#define CREATE_WAITABLE_TIMER_HIGH_RESOLUTION 0x00000002
#endif

// A timer for the calling thread to wait on; 0 when none could be made, and the waits fall back to Sleep.
int64_t pmr_pace_open(void) {
	HANDLE timer = CreateWaitableTimerExW(NULL, NULL, CREATE_WAITABLE_TIMER_HIGH_RESOLUTION, TIMER_ALL_ACCESS);
	if (timer == NULL) {
		static volatile LONG raised = 0;
		if (InterlockedExchange(&raised, 1) == 0) timeBeginPeriod(1);
		timer = CreateWaitableTimerExW(NULL, NULL, 0, TIMER_ALL_ACCESS);
	}
	return (int64_t)(intptr_t)timer;
}

// Waits `nanos` nanoseconds, rounded up to the timer's 100 ns unit.
void pmr_pace_wait(int64_t timer, int64_t nanos) {
	if (nanos <= 0) return;
	if (timer == 0) {
		Sleep((DWORD)((nanos + 999999) / 1000000));
		return;
	}
	LARGE_INTEGER due;
	due.QuadPart = -((nanos + 99) / 100);   // negative: relative to now
	if (!SetWaitableTimer((HANDLE)(intptr_t)timer, &due, 0, NULL, NULL, FALSE)) {
		Sleep((DWORD)((nanos + 999999) / 1000000));
		return;
	}
	WaitForSingleObject((HANDLE)(intptr_t)timer, INFINITE);
}

void pmr_pace_close(int64_t timer) {
	if (timer != 0) CloseHandle((HANDLE)(intptr_t)timer);
}
