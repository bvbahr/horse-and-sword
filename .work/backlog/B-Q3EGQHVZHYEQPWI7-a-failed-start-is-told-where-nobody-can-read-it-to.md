---
created: 2026-12-31
---

# B-Q3EGQHVZHYEQPWI7 A failed start is told where nobody can read it today: a server's double click, a bare Wayland desktop

## Why
A start that fails says why, but in two cases nobody can read it. A server started by a double click on Windows closes its console before its words are read. A Wayland desktop with neither zenity nor Xwayland shows no box, so a game started from its icon there just does not come up. And where a game file is damaged, the words for the helper do not name the file.

## Done-when
- The words of a server that was started by a double click and cannot start stay until they are read
- A game that cannot start on such a Wayland desktop shows its words, or leaves them where the player text says to look
- A game file that is no JSON is named

## Notes
- Found in U-5PVN43U2HC7HESMF. The console window of the game itself is B-2FNZ2PLRVUS2VZDR.
