---
created: 2026-12-26
---

# B-GM4VY3ALD3TVIRNT A game that does not start tells the player why

## Why
A player whose game does not start is told nothing by a double click, and in a terminal only the program's own words: `OpenFailed(reason = "Could not create GL context: GLXBadFBConfig")` for a graphics driver too old, `JoinUnanswered(waited_s = 5.0, …)` for a host that is not there, `SocketFailed(op = "open", …)` for a port in use. A friend cannot tell what to do, and the owner is asked.

## Done-when
- A start that fails says in a sentence what is wrong and what to try, in a window of the system's own when there is no terminal
- The same for a join nobody answers, a host of another version and a port already taken

## Notes
- From the review of U-RIJTR3U3S4TTBSZX. SDL shows a plain message box without a window or OpenGL of ours, on Windows too.
- The programs' `--help` calls them client and server, while the zip calls them horse-and-sword and horse-and-sword-server.
- The packed SDL 3.2.10 ends in a crash on X11 when libXi cannot be loaded; every common desktop has it.
