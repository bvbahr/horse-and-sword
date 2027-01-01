---
status: accepted
date: 2026-12-24
read_if:
  - you change when a host's ticks are due
  - you change when a silent player loses their seat
refs:
  - core/net/beat.pmr
  - core/net/serve.pmr#play
  - core/net/seating.pmr#stood
---

# D-VEGHZUKPX6ACK7Q5 A host that stood still goes on from where it stood

## Context
A host that stood still for some seconds played every tick it had missed at 12 to 20 times the battle's speed, with the keys its player held as they came back, and took its players' seats for the silence it could not have heard broken.

## Decision
What a host missed for no longer than `make_up_most_ms` it makes up. Held longer, it has the battle go on from where it stood, only the players' avatars from where their own inputs took them meanwhile (D-AGRXALHK7P2ESDDY), and that time counts neither for the battle, nor as any player's silence, nor against the seat kept for one who is gone. It says so, and how much it left out.

## Why
The clients' clocks are set by the host's ticks, so a save or a busy tick has to be made up or every such hitch would show. A stall is another thing: whoever plays on that machine was away too, and those who joined it saw nothing meanwhile, so ticks played all at once run the battle past everyone.

## Consequences
The battle's time falls behind the clock on the wall by what was left out, and nothing may work out a tick from the time since the battle began. The seats have their time back before the host reads what waited at its socket, or somebody new could take a seat that was still kept; the ticks are put off only after it, or a stall while it reads would throw away what its players did meanwhile.
