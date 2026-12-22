---
created: 2026-12-22
---

# B-WWNV7625I7QHUHXS Small gaps in how a player's options are kept

## Why
The review of the options screen left small things that hurt no one while there is one option and one client.

## Done-when
- Two clients that share a state folder do not write the same `options.json.partial`
- A choice changes its own value in the file and leaves the others as they are there, so a second client or an older one cannot undo them
- A file written by `write_file` survives a loss of power: it is flushed before it is renamed
- With `--ui-fixture` Escape either works or the card does not offer it
- Only the left Shift, or both by a written rule, counts for the options' keys

## Notes
Take the second with the next option (B-PHPYYNJZK4O7DN4I), which is when it starts to matter. `client/choices.pmr`, `core/save/battle.pmr`.
