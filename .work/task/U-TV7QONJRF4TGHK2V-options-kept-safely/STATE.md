---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-24
success_criteria:
  - Two clients that share a state folder do not write the same `options.json.partial`
  - 'A file written by `write_file` survives a loss of power: it is flushed before it is renamed'
  - With `--ui-fixture` Escape either works or the card does not offer it
  - Only the left Shift, or both by a written rule, counts for the options' keys
  - The file names the size of the interface only once the player has picked one, so that a later start by the size of the window can tell
---

# task/options-kept-safely

## Purpose
A client that cannot read its options file does not start. So a file cut short by a power failure, or written by two clients at once, keeps a player out of the game. The players of the second playtest bring machines of their own, and some will run two clients on one.

## Scope
In: how the options file is written and when, what it says of a size nobody picked, and two small faults of the options' keys.

Out: a start by the size of the window (the owner is asked on drive-calls/2026-12-24f-ui-size), new options, how saves are written.

## Context & constraints
- core/save/disk already writes a file so that a power failure leaves the old one or the new one, whole; it waits for the disk, and a drag of a slider writes at each step, so the frames must not pay for that.
- A choice changes only its own value in the file, and what another client keeps there stays (D-GRVDG3CFSUYPW372).
- The pull request spectate-gate-races changes client/main.pmr, and fluid-formations core/save/battle.pmr: keep the change small there.

### Origin
Promoted from backlog: B-WWNV7625I7QHUHXS Small gaps in how a player's options are kept

### Why
The review of the options screen left small things that hurt no one while there is one option and one client.

### Done-when
- Two clients that share a state folder do not write the same `options.json.partial`
- A file written by `write_file` survives a loss of power: it is flushed before it is renamed
- With `--ui-fixture` Escape either works or the card does not offer it
- Only the left Shift, or both by a written rule, counts for the options' keys

### Notes
That a choice changes only its own value in the file is part of U-HODQR5E4KDMCJUEQ. `client/choices.pmr`, `core/save/battle.pmr`.
- 2026-12-24: the options screen can only be pictured with a patch, since a scripted run cannot open it; an unwritable file prints one line on stderr for each step of a slider dragged.


## Next
Being built on the branch options-kept. Then a review, merge and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
