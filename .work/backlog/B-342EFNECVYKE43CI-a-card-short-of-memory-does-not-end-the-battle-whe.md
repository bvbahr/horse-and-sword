---
created: 2026-12-31
---

# B-342EFNECVYKE43CI A card short of memory does not end the battle when the window changes size

## Why
The scene's targets are made anew when the window's size has settled. If the card has no memory for the new ones, the battle ends with an error, though it could go on with the old ones stretched. Found by reading the code (`client/render.pmr`, `client/stage.pmr`), not brought about; it takes a card nearly full and a larger window.

## Done-when
- A remake that fails keeps the old targets, or smaller ones, and the battle goes on

## Notes
TODO
