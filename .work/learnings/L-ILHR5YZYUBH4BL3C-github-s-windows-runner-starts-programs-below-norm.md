---
date: 2027-01-01
read_if:
  - you time a program on GitHub's Windows runner, or a check there fails now and then for want of time
  - a script is to start a Windows program as a player would
refs:
  - .github/scripts/check-double-click.ps1
  - .github/scripts/console-desk.cs
---

# L-ILHR5YZYUBH4BL3C GitHub's Windows runner starts programs below normal priority, and beside one that Explorer started they starve

## Observation
GitHub's Windows runner runs its scripts at BelowNormal, as Windows runs a scheduled task, and what a script starts inherits it. A program that Explorer started, as a double click does, runs at Normal. Beside a game on its start screen that draws with the processor, one that the script started got a third of one processor of four and drew 30 frames in over 170 s, where two games started alike took 33 s each. With the script at Normal it took 23 s. Raising its window to the front changed nothing.

Start-Process gives a program either no redirected stream or its choice of files, and no way to leave one stream with nothing behind it. A program that is to have one stream only has to be started by CreateProcess itself.

## Why it matters
It looked like a fault of the game beside another, and it failed now and then, by how fast the runner was that day. A time taken on the runner says nothing about a player's computer unless both programs were started alike.
