---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - No call on Linux leaves a lock file that it refuses as another's, and none removes a lock file
  - On a disk that gives files another owner the game starts after an option was changed, and after options.json was deleted as the box advises
  - An independent review leaves nothing at medium or above, and mise run check and GitHub's Windows run pass
---

# task/a-refused-lock-goes

## Purpose
On Linux, a player whose options lie on a disk that gives each new file a fixed owner can play until they change an option, and never again: the game makes a lock file, refuses it as not theirs, and leaves it there, where it is refused at every later start. The box then advises deleting a file that is not there.

## Scope
In: the lock files of the save, the player's key and the options on Linux (`core/save/c/lock.c`, `client/c/choices.c`).
Out: keeping options, a key or a save on such a disk. Each is refused on purpose, as others may read or change it there: a changed option is not kept, and a join and a host with `--save` do not start. Their texts, which say "Permission denied" and not that the file is another's: no player has met such a disk yet. A lock file that an earlier build left there. A disk that takes no locks at all. Anything on Windows.

## Context & constraints
- From B-HXHCDLNDYPYPMKSF, found by reading. Some network and FAT mounts give files such an owner; no player has reported it.
- A lock file goes by its name on Linux, and other starts open and lock what is under that name. So a refused one cannot be taken away again safely, and the call finds out beforehand, by a file of its own, whether it would be another's.
- L-MF4XVXHRZBTKQQY5 is the same on Windows, where the file goes by its handle and is removed.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Built on branch `a-refused-lock-goes`, with main merged in. GitHub's Windows run 53091892199 tries it; then the landing.

## Evidence
- As the game was (`d8d7d3e6`), real client and server on a disk where another user owns every file, as on an NFS export that squashes its users (a small FUSE filesystem): after an option was changed the next start was refused for `options.json`, which was not there; with an `options.json` there, the start was refused and went on being refused once the file was deleted. A join and a host with `--save` were refused at the first start already, and left a lock file. On an ordinary folder each of these started. What would disprove the fault was written down before the first run.
- The same runs with the mend (`db2f1f5d`): after an option was changed the game starts again; with an `options.json` there it is refused, and starts once the file is deleted; a join and a host with `--save` are refused as before. The disk's own log shows no lock file made in any of them, and nothing left. Tools and results on the shelf, `lock-files/fixed-owner-trial/`.
- On `db2f1f5d` `mise run check`, `check:traps` (648 passed, 0 failed), the smoke runs, `net:hash` and `save:resume` passed. The two new tests, and the older one of the read-only folder, were seen failing with the faults they are for.
- With main merged in (`12b3399c`) `mise run check` passed. GPT 6.3 astra's review of the mend ended with nothing at medium or above (shelf, `lock-files/reviews/refused-linux-r2.md` and `-r3.md`). Three low findings are dropped, as no player meets them: another program that puts a file under the random name within the moment of the look; an options path of more than 4,088 bytes on such a disk; a folder with exactly one file left to make, in which nothing may be removed.
- A first mend removed the lock file that a call had made. GPT 6.3 astra found that it could take away a lock another start held (shelf, `lock-files/reviews/refused-linux-r1.md`), and it was dropped.

## Harvest
- [x] learning: a lock file is never removed by its name, and what a disk does with a file's owner is found out on a file of one's own; a disk with a fixed owner can be had without root by a small FUSE filesystem → L-HVZAFJIYF2NFRC2H
