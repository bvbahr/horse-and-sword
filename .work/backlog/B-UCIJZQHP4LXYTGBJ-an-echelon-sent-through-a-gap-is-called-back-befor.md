---
created: 2027-01-02
---

# B-UCIJZQHP4LXYTGBJ An echelon sent through a gap is called back before it has moved

## Why
The second echelon of a breakthrough is sent through the gap and called back before it has moved, again and again. In 8 of 45 battles of `army_center_breakthrough` it goes back to a mission it was just taken from, 14 times in all and 12 of them with nothing changed in the battle. Whoever watches sees a company turn on the spot, and the gap is not used.

## Done-when
- An echelon sent through a gap goes through it, unless the gap is closed by a foe
- It returns to a mission just left only when something in the battle changed

## Notes
Two causes, both in `core/battle/ai.pmr#compute_breakthrough_order`, found by the design of U-ETO5IHQAAX74ARWG:

- The way round the spearhead is asked anew every second from where the echelon stands. It wheels for about 10 s first, and after 1.4 m of that the way counts as blocked; two seconds later there is one again.
- When the foe in the gap falls it is sent at the next, 100 m off, and dropped 5 s later because `breakthrough_breach_window_ticks` has run out.

To try: it keeps the way it was given until it has walked it, and the gap stays open for an echelon on its way. The tool that counts missions is on the shelf under `companies-keep-their-foe/missions/`.
