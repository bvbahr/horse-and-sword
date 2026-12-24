---
phase: finalize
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
Merge into main, then close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Two clients never write one unfinished file: its name holds the process id, seen in the system calls of two clients side by side; a test holds it.
- The file outlives a loss of power as a save does: every trace shows the file flushed, renamed and its folder flushed, and write_file is gone. Read from the order of the calls; no power was cut.
- Under --ui-fixture the card offers neither Escape nor F2, which nothing answers there (picture).
- Either Shift counts, by a rule written where the keys are read: while a screen is open the battle hears neither.
- The size is in the file only once picked: a key or a click at 100 % picks it, passing over it by Tab or a window that offers none does not (tests, and a second reader's real windows).
- A drag writes once, as the button is let go, also outside the window; F2 seven times writes seven times; no frame writes by itself. One write waits 1 to 25 ms on gpc21 under load.
- The review (fable) found one thing at medium: a write that failed was not tried again as the run ended. Mended in 9794f37, with a test seen failing first, and shown in a real window.
- On the tree merged into main: mise run check, net:hash (the same hashes as before), save:resume and smoke pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
