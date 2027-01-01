---
created: 2026-12-26
---

# B-N2QQWUT4TCM2RR7Z Small rests of the scene that goes by the card

## Why
Small rests of the scene that goes by the card, none of which a player on a common display meets often. They are kept together for whoever works on it next.

## Done-when
- Each is mended, or found not worth it

## Notes
- The scene aims at 60 frames a second whatever the display's refresh: at 50 Hz it gives pixels away, at 144 Hz it settles for 60.
- A minimised client on Wayland goes on drawing, since Wayland does not say that it is minimised.
- A fight of about a minute can leave a resting card with the smaller picture for more than two minutes after it. What the game itself counts to draw could say that the battle has eased, sooner than the card does.
- Under a perfectly even load a card may rest at a low clock with the softest picture and never try for more. No battle is so even; asking anyway gave late frames for little.
- With 1 frame in 200 late, a display of 120 Hz loses pixels sooner than one of 60.
- Where a full card left the scene smaller than its window (U-PTPLEFK5Q4NRW7RS), the client's closing line on the scene's size compares it with the targets and not with the window, and so does not count that time.
- A full card is asked first for the size that was there, so a small window moved to a large display can stay coarser than the card's room allows until its size changes again. A game opens maximised, so few meet it.
- client/render.pmr empties GL's error flag in loops without an end, which a context that is lost and says so each time would hold for ever.
