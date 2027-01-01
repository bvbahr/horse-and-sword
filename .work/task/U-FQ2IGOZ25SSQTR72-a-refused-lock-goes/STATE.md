---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A lock file that a call on Linux made and then refuses is gone again, and one it found stays as it was
  - On a disk that gives files another owner the game starts the second time as it did the first
  - An independent review leaves nothing at medium or above, and mise run check and GitHub's Windows run pass
---

# task/a-refused-lock-goes

## Purpose
On Linux, a player whose files lie on a disk that gives each new file a fixed owner starts the game once, and never again: the game makes a lock file, refuses it as not theirs, and leaves it there, where it is refused at every later start. What a call made and refuses is to go again, as it does on Windows since U-F3TH37TVJBR4EVFX.

## Scope
In: the lock files of the save, the player's key and the options on Linux (`core/save/c/lock.c`, `client/c/choices.c`).
Out: keeping options or a key on such a disk, which the game refuses on purpose, as others may read or change them there; anything on Windows.

## Context & constraints
- From B-HXHCDLNDYPYPMKSF, found by reading. Some network and FAT mounts give files such an owner; no player has reported it.
- What is removed is only what this call made: another start may have made, hold or wait for a file of the same name.
- L-MF4XVXHRZBTKQQY5 is the same on Windows, where the file goes by its handle. On Linux it goes by its name, which may by then be another file's.
- `client/player_key.pmr` is being changed in U-3BKRM5JP4FZYRD4R, and is left alone here.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
A coder builds it on branch `a-refused-lock-goes`. Then the review, a Windows run and the landing.

## Evidence

## Harvest
