---
created: 2026-12-20
---

# B-UXGKQZQJBMIIQEPV Wire first real in-game UI screen with Nuklear-inspired widgets, keyboard focus, and two-side inventory hold layout

## Why
Owner review of ui-layout-spike (nuklear-widgets: wire-real-screens-first, drag-and-grid) chose building reusable controls alongside a real in-game screen first (establishing keyboard focus and modal/world input capture, following Nuklear's separation of input, behaviour, and drawing) and prioritized slot-grid, drag-and-drop, and sortable table widgets with a Bannerlord-inspired two-side inventory layout.

## Done-when
- Inventory UI uses the owner-specified two-side layout: left panel for "The Other Party's hold", center viewport for the live avatar/preview, and right panel for "Own Party's hold", with slot grids, drag-and-drop transfers, and sortable table headers.

## Notes
Origin: ui-layout-spike.ask.json (nuklear-widgets = wire-real-screens-first, drag-and-grid). Reference clones available at gpc21:/home/agent2/devel/clay and gpc21:/home/agent2/devel/Nuklear.
The first real screen, with the widgets, keyboard focus and modal input it asks for, is the options screen of t-options (2026-12-22); the inventory is what is left here.
