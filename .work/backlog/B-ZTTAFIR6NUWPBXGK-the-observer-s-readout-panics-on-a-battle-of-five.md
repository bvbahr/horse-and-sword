---
created: 2027-01-01
---

# B-ZTTAFIR6NUWPBXGK The observer's readout panics on a battle of five thousand

## Why
`--observe --skill-readout` on the scene the game opens with (5,040 fighters) ends the client with the panic "observer title is full": the text is made in memory that holds a title. It works on the small scenes it was made for. A developer's tool, and no player meets it.

## Done-when
- The readout of the largest battle comes whole, in the console and in `--skill-readout-file`

## Notes
- Made in `client/observer.pmr` (the title's arena) by `client/skill_readout.pmr#format_observer`. Older than the task that found it, U-74SOR4OWTEEY2MDH.
