---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A lock file that a call on Linux made and then refuses is gone again, and one it found stays as it was
  - On a disk that gives files another owner the game starts after an option was changed, and after options.json was deleted as the box advises
  - An independent review leaves nothing at medium or above, and mise run check and GitHub's Windows run pass
---

# task/a-refused-lock-goes

## Purpose
On Linux, a player whose options lie on a disk that gives each new file a fixed owner can play until they change an option, and never again: the game makes a lock file, refuses it as not theirs, and leaves it there, where it is refused at every later start. The box then advises deleting a file that is not there. What a call made and refuses is to go again, as it does on Windows since U-F3TH37TVJBR4EVFX.

## Scope
In: the lock files of the save, the player's key and the options on Linux (`core/save/c/lock.c`, `client/c/choices.c`).
Out: keeping options, a key or a save on such a disk. Each is refused on purpose, as others may read or change it there: a changed option is not kept, and a join and a host with `--save` do not start. Their texts, which say "Permission denied" and not that the file is another's: no player has met such a disk yet. Anything on Windows.

## Context & constraints
- From B-HXHCDLNDYPYPMKSF, found by reading. Some network and FAT mounts give files such an owner; no player has reported it.
- What is removed is only what this call made: another start may have made, hold or wait for a file of the same name.
- L-MF4XVXHRZBTKQQY5 is the same on Windows, where the file goes by its handle. On Linux it goes by its name, which may by then be another file's.
- `client/player_key.pmr` is being changed in U-3BKRM5JP4FZYRD4R, and is left alone here.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
The mend is built on branch `a-refused-lock-goes`. GPT 6.3 astra reviews it and GitHub's Windows run 53087282830 tries it; then the landing.

## Evidence
- As the game was (`d8d7d3e6`), real client and server on a disk where another user owns every file, as on an NFS export that squashes its users (a small FUSE filesystem): after an option was changed the next start was refused for `options.json`, which was not there; with an `options.json` there, the start was refused and went on being refused once the file was deleted. A join and a host with `--save` were refused at the first start already, and left a lock file. On an ordinary folder each of these started. What would disprove the fault was written down before the first run.
- The same runs with the mend (`2fc2dce5`): after an option was changed the game starts again; with an `options.json` there it is refused, and starts once the file is deleted; a join and a host with `--save` are refused as before. No lock file is left after any of them. `mise run check`, `check:traps`, the smoke runs, `net:hash` and `save:resume` passed. Each new test was seen failing with its fault.
- Not tried by a test: the removal after a second look that fails, but for the options' shared lock, after a tightening that fails, and after a lock that fails for another reason than a holder.

## Harvest
