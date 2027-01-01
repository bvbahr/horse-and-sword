---
created: 2027-01-01
---

# B-U7J7A5P3STKR547H The swap and other calls of a graphics driver may still wait without end

## Why
A card that is silent for 20 s now ends the game with a message, but only where the client asks the card first (D-N4OWCUK2CNFCYQSI). A driver that holds the swap, a buffer's mapping or a shader's compile for a dead card still leaves a still picture. Never seen with a real card: on the chip that drops frames the swap returns.

## Done-when
- A real card is seen to hang in such a call, and the game then ends with the words for it

## Notes
- A watcher on another thread could end the process, but it cannot tell a slow compile from a dead card any better than the 20 s do. Not worth building before such a hang is seen.
- The stand-in driver can hold the second swap (DEADCARD_SWAP=1); it is on the shelf, window/dead-card-trial/.
