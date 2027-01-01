// The pump of client/pump_windows.pmr. While a player holds the title bar or an edge, or has the window menu open, Windows
// runs a message loop of its own inside the call that handed it the press, and that call returns only when they let go. So
// messages are pumped on a fiber: a timer that such a loop runs hands the thread back to the game in the midst of it, and
// the next pump goes on where it left off. The loops for the title bar's buttons, and for the right button held on it, run no
// timer, so those still stop the game.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdbool.h>

// SDL's own, declared here since no Windows build of the game has SDL's headers
#define MESSAGE_LOOP "SDL_WINDOWS_ENABLE_MESSAGELOOP"
#define HINT_OVERRIDE 2
extern __declspec(dllimport) void SDL_PumpEvents(void);
extern __declspec(dllimport) void SDL_ResetKeyboard(void);
extern __declspec(dllimport) bool SDL_SetHintWithPriority(const char *name, const char *value, int priority);
extern __declspec(dllimport) void SDL_SetWindowsMessageHook(bool (*hook)(void *, MSG *), void *userdata);

static enum { UNTRIED, ON_A_FIBER, PLAIN } way = UNTRIED;
static void    *game;
static void    *pump;
static UINT_PTR timer;
static bool     held;

// Whether SDL's pump takes messages. At a lesser priority a variable of the environment would win over it.
static bool take_messages(bool take) {
	return SDL_SetHintWithPriority(MESSAGE_LOOP, take ? "1" : "0", HINT_OVERRIDE);
}

static void CALLBACK hand_back(HWND window, UINT message, UINT_PTR id, DWORD now) {
	// a message box of the game's own runs it too, on the game's fiber
	if (GetCurrentFiber() == pump) {
		held = true;
		SwitchToFiber(game);
	}
}

// SDL's loop drops the timer, so only a loop of Windows' own ever runs it.
static bool not_the_timer(void *unused, MSG *message) {
	return message->message != WM_TIMER || message->hwnd || message->wParam != timer;
}

static void CALLBACK pump_on(void *unused) {
	for (;;) {
		held = false;
		SDL_PumpEvents();
		// held still for the turn it ends in, as what was pressed with it is told in that one
		if (held) {
			// a menu keeps the keys let go in it to itself, and SDL would have them down for good
			SDL_ResetKeyboard();
		}
		SwitchToFiber(game);
	}
}

// All of it or none: with a part of it the window would get no messages, or a hold would never be left.
static bool install(void) {
	game = ConvertThreadToFiberEx(NULL, FIBER_FLAG_FLOAT_SWITCH);
	pump = game ? CreateFiberEx(0, 0, FIBER_FLAG_FLOAT_SWITCH, pump_on, NULL) : NULL;
	if (pump && take_messages(false)) {
		timer = SetTimer(NULL, 0, USER_TIMER_MINIMUM, hand_back);
	}
	if (timer) {
		SDL_SetWindowsMessageHook(not_the_timer, NULL);
		return true;
	}
	take_messages(true);
	if (pump) {
		DeleteFiber(pump);
	}
	if (game) {
		ConvertFiberToThread();
	}
	return false;
}

// Pumps the window's messages.
void pmr_pump_run(void) {
	if (way == UNTRIED) {
		way = install() ? ON_A_FIBER : PLAIN;
	}
	if (way == PLAIN) {
		SDL_PumpEvents();
		return;
	}
	// off again for the game's own turn: a poll there would take the messages the loop of Windows waits for
	take_messages(true);
	SwitchToFiber(pump);
	take_messages(false);
}

// Whether Windows held the window at the last pump, or let it go in it.
bool pmr_pump_held(void) {
	return held;
}
