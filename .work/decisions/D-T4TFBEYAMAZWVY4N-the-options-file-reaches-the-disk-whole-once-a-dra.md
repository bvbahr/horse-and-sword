---
status: accepted
date: 2026-12-25
read_if:
  - you change when or how the client writes the player's options
  - you add a value the client could pick by itself where the player picked none
refs:
  - client/choices.pmr#keep_unwritten
  - core/save/disk.pmr#write_lasting
---

# D-T4TFBEYAMAZWVY4N The options file reaches the disk whole, once a drag ends, and names the interface's size only once picked

## Context
A client that cannot read its options file does not start (D-GRVDG3CFSUYPW372), and the file was written without waiting for the disk, at every step of a slider dragged, under one name shared by every client on the machine.

## Decision
The options file is replaced whole and is on the disk before the client goes on, as a save is, under an unfinished name of the client's own process. A drag is written once, when the button is let go; anything still unwritten is tried again as the run ends. The interface's size is in the file only once the player has picked one.

## Why
- A file cut short by a power failure would keep a player out of the game, which is dearer than the few milliseconds a write waits.
- That wait may not fall into the frames of a drag, where it would be seen, and a value the slider only passes over is nobody's choice.
- Two clients on one machine are how players will try the game, and each would have renamed the other's half-written file.
- A size that every save wrote could not be told from one the player chose, so the game could never pick a better start for a large window.

## Consequences
- A client killed in the middle of a drag loses what changed since the button went down.
- Two clients that write within the same few milliseconds can still lose one's change; the file stays whole. The lock in client/player_key.pmr is there to copy if that ever hurts.
- A crash inside a write can leave a small file that nothing reads and nothing removes.
- Saves still use one unfinished name for a path, so two hosts that save to one path are not safe from each other.
