---
date: 2027-01-01
read_if:
  - a test on Windows checks who owns a file, or expects one to be refused or taken
  - a test of files passes on Linux and is refused on the Windows runner
refs:
  - core/save/lock.pmr#make_own_file
  - .github/workflows/windows.yml
---

# L-TMLXUOSLAUX5HFIO What a test makes on GitHub's Windows runner belongs to Administrators, not to the user

## Observation
The runner's user is elevated, and Windows gives what an elevated user makes to BUILTIN\Administrators by default. The game takes only files of the user's own, so a file that a test had put there by plain means was refused for its owner, before what the test was about was looked at.

## Why it matters
Such a test fails where the game is right, or passes for the wrong reason: a hard link that should be refused for its second name was refused for its owner. `make_own_file` makes a file the user's own; writing into it later keeps the owner. Stops being true on a runner that is not elevated.
