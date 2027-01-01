---
status: accepted
date: 2027-01-01
read_if:
  - you change what a battle hosted from the game's own screen offers
  - you change who a host seats first, or how long a code lasts
refs:
  - core/net/serve.pmr
  - client/front.pmr#hosting
  - client/main.pmr#Hosted
---

# D-TQ7TNQL45W22CXQ3 A game that hosts keeps one code while it runs, seats its own player first, and saves nothing

## Context
Two friends who meet for an evening play several battles, and the host is a player with a screen and no terminal. The server program holds one saved battle, whose code lasts as long as the save (D-QWUTR7SHZFE2VKVS).

## Decision
The game itself hosts, always asks for its code and always listens on UDP port 7777. The code is made once in a run of the game and is never written down. Until the host's own player is seated nobody else is answered. Nothing is saved.

## Why
- Friends whose game still waits come into the next battle by themselves, since the line is the same. A new start has a new line, so last month's guests are not this month's.
- A router is told once which port to pass on. Another port when this one is taken would shut friends out without a word, so the game says that it is taken.
- Friends may be asking long before the host begins, and could take every seat, which would leave the host to stop the battle for all.
- The game knows its own player by the number it asks under. That somebody asks from this computer would not do: a second window does too.
- A save needs a list, a name and a place, for a battle of some minutes.

## Consequences
- A crash of the host's game ends the battle for everybody. Who wants one that outlives the evening runs the server program.
- The screen shows the code, on the page the host opens for it. Who streams their game shows it there.
