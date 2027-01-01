---
created: 2027-01-01
---

# B-A34IETQ5UANS3YLP The view stays where it is while another window lies in front of the game

## Why
While the game has the mouse caught and another window is brought in front of it, the game still counts the mouse as caught. A mouse that then passes over the part of the game's window that shows turns the view: 11.7 degrees in one frame on Windows, where nobody meant to look about. So a player who answers a message in the middle of a battle may come back to a man who faces another way.

## Done-when
- With another window in front the mouse turns nothing, and the view follows it again once the game is in front
- Nothing jumps as the game comes back to the front, and the cursor is not put anywhere while it is behind

## Notes
- Seen in the trial of the held window, its last hold: gpc21:/opt/coding/share/horse-and-sword/window/held-window-trial/run-53063329135.txt (yaw 101.7 before the press). astra found it, rated low: window/reviews/held-window-last.md there.
- `client/main.pmr#asked` decides whether the mouse looks. Whether X11 and Wayland do the same has not been tried.
