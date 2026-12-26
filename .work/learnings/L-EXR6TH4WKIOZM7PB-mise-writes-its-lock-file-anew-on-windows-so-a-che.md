---
date: 2026-12-26
read_if:
  - a Windows checkout differs from its commit, or you add a file a tool writes again
refs:
  - .gitattributes
---

# L-EXR6TH4WKIOZM7PB mise writes its lock file anew on Windows, so a checkout there looks changed

## Observation
On Windows mise writes `mise.lock` anew while it installs, with the line endings it holds to there. In a checkout that git gave Windows' endings, the file then differs from its commit although nothing in it changed, and the pack takes the tree for a changed one. The lock file is therefore checked out with Unix endings everywhere.

## Why it matters
The pack names a commit in the player text as the source the licence promises, so it has to be able to tell a changed tree. The failure names a file no one touched, which sends the search the wrong way.
