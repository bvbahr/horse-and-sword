---
created: 2026-12-22
---

# B-WWNV7625I7QHUHXS Small gaps in how a player's options are kept

## Why
The review of the options screen left small things that hurt no one while there is one option and one client.

## Done-when
- Two clients that share a state folder do not write the same `options.json.partial`
- A file written by `write_file` survives a loss of power: it is flushed before it is renamed
- With `--ui-fixture` Escape either works or the card does not offer it
- Only the left Shift, or both by a written rule, counts for the options' keys

## Notes
That a choice changes only its own value in the file is part of U-HODQR5E4KDMCJUEQ. `client/choices.pmr`, `core/save/battle.pmr`.
- 2026-12-24: the options screen can only be pictured with a patch, since a scripted run cannot open it; an unwritable file prints one line on stderr for each step of a slider dragged.
