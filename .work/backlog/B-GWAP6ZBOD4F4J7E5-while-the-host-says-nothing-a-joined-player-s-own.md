---
created: 2026-12-24
---

# B-GWAP6ZBOD4F4J7E5 While the host says nothing, a joined player's own man walks on alone

## Why
While the host says nothing, the battle on a joined player's screen stands but their own man walks on, and is thrown back once the host is heard again: 14 m after 4 s.

## Done-when
- After a host's silence of 4 s the avatar is thrown back no further than a man walks in half a second

## Notes
From the trials and the review of U-RGXS552ZWX6S7GGB (2026-12-24).
- The avatar is predicted from the client's own frames (client/avatar.pmr), whatever the host says. It could stop where the soldiers do, `extrapolation_ms` past the newest state, or the player could be told that the host is silent, which B-F4VLCUYXVS376CLI wants too.
- The player's own blow does stand, as the view does (client/served.pmr, `seen`): on a link whose news is often 316 ms late it stops in the air and jumps on. How that feels is the owner's to say; no one has watched it.
- 2026-12-24: a client cannot tell a host that stood from a link that is cut both ways. The first leaves the avatar where it was; on the second the host walks it on by the last input until the seat falls silent (3 s), so an avatar that stops on the screen is wrong there.
