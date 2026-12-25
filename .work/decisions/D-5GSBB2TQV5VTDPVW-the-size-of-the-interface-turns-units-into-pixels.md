---
status: accepted
importance: structural
date: 2026-12-24
read_if:
  - you draw, measure or place anything of the interface, or read the pointer over it
  - you add a row or a text to the options screen
refs:
  - client/ui/layout.pmr#on_pixels
  - client/ui/layout.pmr#ui_point
  - client/ui/font.pmr#bake
  - client/ui/options.pmr#held_size
---

# D-5GSBB2TQV5VTDPVW The size of the interface turns units into pixels in three places, and a window is offered only the sizes that hold the options screen

## Context
On a 1440p or 4K screen the interface was as many pixels large as on a small one, too small to read from a chair. The owner asked for a size the player sets, and had already approved how everything looks at the size it has.

## Decision
Layout, text sizes and content go on in units of their own, and a unit becomes pixels in three places only: where shapes and letters are drawn, where the letters are baked, and where the pointer is read. The letters are baked again at each size. A window is offered only the sizes at which the whole options screen fits, and none where that is today's size alone.

## Why
- A screen, a widget or a HUD never has to know of the size, so none can forget it.
- Letters stretched from one bake are blurred; a bake at the size asked keeps them crisp, and costs one slow frame when the player lets go of the slider.
- A player who makes the interface larger than the window could no longer reach the slider to undo it. That the options screen must fit is the simplest rule that rules this out.
- At today's size the few letter sizes in between are still drawn from the nearest baked one, although a bake of their own would be sharper: that is the look the owner approved.

## Consequences
- A row or a longer text on the options screen can take the largest size away from a window: 1920x1080 holds 150 % now and held 175 % with shorter texts.
- Nothing that is drawn may round to pixels by itself, or it lies between pixels at other sizes.
- The controls card is a bitmap drawn in whole steps, so it does not grow at 1920x1080.
