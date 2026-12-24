---
status: accepted
date: 2026-12-24
read_if:
  - you change the clock by which a client shows the battle
  - the view stands or steps on a poor link
refs:
  - client/view_clock.pmr
  - core/net/content.pmr#Session
---

# D-XWNATFBOFYAVRDB7 A client believes news far off its clock only when more of it says the same

## Context
A client smooths the arrival of its host's news into one estimate of the host's clock. After a stall of either end that estimate is seconds wrong, and smoothing brought it back over 1.5 to 5 s, in which the player saw an old battle or one that ran ahead.

## Decision
News further off than `make_up_most_ms` says that one end stood still, and is taken as it is once more of it says the same: at once when it lies ahead, after `clock_snap_ms` with nothing near when it lies behind. A client that stood itself weighs only the freshest of what waited. The view runs no further past the newest state than soldiers are carried on.

## Why
Nothing can make news early, so news ahead is true; news behind is what every delay looks like. The bound is the host's own for a stall, since a host leaves out nothing shorter. A narrower one, 250 ms, made the view stand and step on a link whose delay swings, where smoothing had run evenly; a wider one, 1000 ms, was slow to follow a host that stood for 0.7 s.

## Consequences
When news is more than about 316 ms late the view stands, and with it the player's own blow, which went on before while the soldiers around stood. Blows and guards are then stamped with a tick the player could see. After a host's stall the view lies up to 250 ms ahead and stands for about 0.3 s.
