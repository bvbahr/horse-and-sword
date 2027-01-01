---
date: 2027-01-01
read_if:
  - you lead a program's output to a file or a pipe on Windows
  - a panic's words are missing where the other lines are there
refs:
  - core/console_windows.pmr#lead
---

# L-4TNKZDXBXA4GXY4C A Windows program started without streams has no descriptor behind C's stderr, so a panic's words are lost until it is opened anew

## Observation
pomar's panic writes to C's `stderr`, not to descriptor 2. A Windows program that was given no stream has a `stderr` without a descriptor, so pointing descriptor 2 and Windows' own handle at a file leaves the panic's words nowhere. `stderr` has to be opened anew, on anything, before it can be pointed along. Lines said by `core/lines` go through Windows' handle and arrive either way, which hides the gap until something panics.

## Why it matters
The one line the file is kept for is the one that goes missing, and a run that does not panic shows nothing wrong.
