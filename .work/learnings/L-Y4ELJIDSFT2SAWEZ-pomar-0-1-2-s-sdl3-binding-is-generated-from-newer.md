---
date: 2026-12-20
read_if:
  - reading SDL events or fields through pomar's sdl3 binding, or scroll and wheel input
refs:
  - client/scroll.pmr
---

# L-Y4ELJIDSFT2SAWEZ pomar 0.1.2's SDL3 binding is generated from newer SDL headers than Debian 13 ships

## Observation
The pinned pomar's `vendor/sdl3` comes from SDL 3.4.2 headers, while Debian 13 runs SDL 3.2.10; `poll` reads the wheel event's `integer_y`, a field added in 3.2.12, which lies past the 3.2.10 event, so the window's wheel count never moved. The float `y` exists in every SDL 3, and the event queue gives it.

## Why it matters
Any field SDL added after the runtime's version reads garbage silently; a trackpad's fractional scroll is lost even on 3.4 through the window's integer count.
