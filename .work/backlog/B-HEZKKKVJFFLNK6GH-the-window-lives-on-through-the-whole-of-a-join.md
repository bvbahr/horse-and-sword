---
created: 2026-12-26
---

# B-HEZKKKVJFFLNK6GH The window lives on through the whole of a join

## Why
A player who joins by a host's name sees an empty field and a line while the name is looked up. Once it is found the join itself runs before the next frame is drawn, so a host that does not answer holds the window still for up to 5 s, and the system may offer to end the game.

## Done-when
- No frame waits on the join, from the first one drawn to the first snapshot
- The line names the host that is looked up, so that a misspelt name shows itself

## Notes
- `client/served.pmr#ask` is the join, `client/seek.pmr` the lookup, whose empty field and line the join could go on with.
- With the options open during the wait the panel says "The battle goes on.", and its edge covers half of the line below it, which names Escape as the key that closes the game while Escape then closes the panel. The line about a silent host is covered the same way.
- What a failed join says is B-GM4VY3ALD3TVIRNT.
