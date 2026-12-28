---
created: 2026-12-20
---

# B-HVTEPPRCUFVQOQ6E Report the SDL3 binding's version mismatch to pomar

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
The owner files upstream reports. Facts: pomarlang 0.1.2 `vendor/sdl3.pmr` is generated from SDL 3.4.2 and `poll` adds `wheel_integer_y(&event)` (offset 48) to `GlWindow.wheel`; on SDL 3.2.10 (Debian 13 `libsdl3-0 3.2.10+ds-1`) `SDL_MouseWheelEvent` ends at 44 bytes, so the read is outside the event; `GlWindow` offers no float wheel, so a trackpad's fractional scrolling is lost even on 3.4. Also: SDL's poll pumps the OS queue on every call, so a wheel event arriving between a client's own `peep_events` and the poll lands in the integer count. Wanted: the float `y` summed in `GlWindow`, or the bindings kept to the runtime's version. Not measured: what the poll reads past the event.
- 2026-12-25, from U-J6YUO5JNI74I3YRN: GlWindow.open takes no window flags and its private fields bar wrapping a window made another way, so a maximised window with the density flag borrows a hidden one's context; the safe layer has no usable bounds, maximise, sync or density calls; poll swallows resize and minimise events.
