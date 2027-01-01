---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - 'On GitHub''s Windows runner the tests of what the game keeps on a player''s disk pass: options, key, saves, their locks and who may read them (client/choices_test.pmr, client/player_key_test.pmr, core/save/disk_test.pmr, core/save/writer_test.pmr)'
  - What fails there is mended in the game, or in a test that is shown to ask for the wrong thing
  - The Windows run that comes each week runs them, and fails where they fail
  - mise run check passes on the merged code, and an independent review leaves nothing at medium or above
---

# task/kept-files-tried-on-windows

## Purpose
A friend on Windows keeps their options, and the key that holds their place in a battle, as surely as one on Linux.

The code that locks, writes and hides those files has a part of its own for Windows, and its tests ask for that part's promises; but the tests have run on Linux alone, which leaves those lines out. A fault there shows on the first evening: options lost, a place in the battle not given back, or a key others on the computer can read.

## Scope
In: those four test files on the Windows runner; what they find; their place in the weekly Windows run; two small gaps in writer_test.pmr (see below).
Out: the other tests on Windows; macOS; what a host does when its console's text is selected or its network goes (B-TAQU4SC5XY6JD2GI, split off from here).

## Context & constraints
- Windows can be tried on GitHub's runner only, through `workflow_dispatch`; the lead pushes and starts the runs.
- What the code promises there, and has been read for but not run:
  - options and their lock: `client/c/choices.c` (LockFileEx, the handle looked at before and after, a lock file taken away by its handle, the way without one where it cannot be made) (U-5SWZHBCFNRHV5BKG, U-MJA2NF35WMQF3ONK)
  - lasting writes and who may read them: `core/save/c/disk_windows.c`, `win_acl.h` (one owner, protected; refused before a byte is written on a disk that cannot keep that, such as FAT; a partial left read-only is cleared) (U-BMVMB2F4BB3NSRN5)
  - the lock of a host's save and of a player's key: `core/save/c/lock.c` (two at once, one name only, a lock file others could read is closed to them first) (U-BOLUNB4JVXKLC65S)
- Two gaps in core/save/writer_test.pmr that astra found: that the first save still holds 'first host' right after SaveInUse, and a lock file made with the mode Default whose readers are asserted before it is taken.
- `task/play-join-or-host` uses client/player_key.pmr and adds to it: touch little there.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
All is built on the branch `kept-files-tried-on-windows`. What is left: astra's check of the mends of its first review (gpc21:/opt/coding/share/horse-and-sword/kept-files/reviews/code-r1.md), the whole Windows run 53070734519 on `c87b1520`, and landing.

## Evidence
- The first time on Windows (run 53066159307, a throwaway form on `0efb7376`): 29 of the 32 tests passed. In the three others the test was wrong: the runner is elevated, so a file it makes belongs to Administrators, and the game rightly refuses a lock file that is not the user's. They make their files as the user's own now.
- The game was wrong in one thing. On a disk that keeps no rights (exFAT) a save is refused before a byte is written, as designed, but the lock file made for it stayed, and every later start was refused on it. What a call made and refuses is now removed; three tests hold that on an exFAT disk which the weekly run makes.
- The read-only-folder parts of the tests of options, saves and partials try nothing on Windows, where a folder has no such mode.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
