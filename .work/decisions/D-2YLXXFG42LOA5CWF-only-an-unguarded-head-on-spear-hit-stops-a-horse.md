---
status: accepted
date: 2026-12-27
read_if:
  - you change spear-vs-horse stopping, shield blocking against spears, or cavalry charges
refs:
  - core/battle/melee.pmr#stops_horse
---

# D-2YLXXFG42LOA5CWF Only an unguarded head-on spear hit stops a horse

## Context
A spear, fork, or lance thrust meeting a horse or rider head-on takes all their speed and rears the horse. It was open whether a thrust stopped by the rider's shield should halt the horse too.

## Decision
Only a head-on thrust that hits stops the horse; a thrust stopped by the rider's guard does not halt the horse.

## Why
A rider who successfully blocks the incoming spear with their shield has turned the blow aside and should keep their momentum. Confirmed by the owner on drive-calls/2026-12-26c-slashes (stopped-thrust: no) and drive-calls/2026-12-26g-spear-and-blow (horse-stop: good).

## Consequences
Shield guards remain valuable to charging riders against spears, while an unguarded head-on hit stops the mount dead.
