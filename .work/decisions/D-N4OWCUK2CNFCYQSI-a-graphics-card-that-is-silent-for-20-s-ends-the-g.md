---
status: accepted
date: 2027-01-01
read_if:
  - you wait for the graphics card, or add a call that may wait for it
  - you change how the game ends after a failure of the card
refs:
  - client/render.pmr#await_card
  - client/stage.pmr#card_lost
  - client/failure_windows.pmr
  - client/failure_unix.pmr
---

# D-N4OWCUK2CNFCYQSI A graphics card that is silent for 20 s ends the game, which then leaves without the driver

## Context
An old chip drops a frame and never says so. The client read the time of that frame, the driver's read waited without end, and the player saw a still picture and no word. Any later call to such a driver may wait too: a swap, the end of the context, the driver's own handlers as the process exits.

## Decision
The client waits for the card in one place, asks it and sleeps between, and takes it for dead after 20 s. The run ends there and then: the log is written, a host of the program's own is told to stop, the player reads the words for a card that cannot draw the game, and the process ends without a further call to the driver.

## Why
- 20 s, because a first run that compiles its shaders was seen to take 11 s and a weak chip a second or two for a frame, while an operating system resets a hung card well before. A wait that is too short ends a battle that would have gone on; one that is too long costs a player some seconds once.
- Only time in which the game itself ran counts, so a machine that slept or a process that was held is not taken for a dead card.
- A fence alone is not trusted, since the chip that was seen counts the work as done and never writes its time. So both are asked.
- The host stops first, because friends would otherwise play on in a battle whose host sits before a message box and cannot see it.
- Nothing is tried again. A card that has lost a frame has lost what was on it, and bringing all of it back would be a second way to start the client, for a case that needs a new driver anyway.

## Consequences
- A frame that truly takes over 20 s ends the game.
- What waits inside the driver where the game does not ask first, a swap above all, is not bounded.
