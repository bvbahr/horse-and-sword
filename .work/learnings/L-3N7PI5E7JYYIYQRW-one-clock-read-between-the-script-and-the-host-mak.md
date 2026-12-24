---
date: 2026-12-24
read_if:
  - you make a scripted run or a bench repeatable
  - you read the time in the client or the host
refs:
  - client/stepped.pmr
  - client/avatar.pmr
---

# L-3N7PI5E7JYYIYQRW One clock read between the script and the host makes a bench's runs differ, and a scene nobody steers does not show it

## Observation
The bench was made to go by the frame (U-7AEHCJFH7PQATUOG, 2026-12-24): the host stepped, the view's clock fixed. render_gate_crush then drew the same blocks in every frame of every run, on both hosts. render_gate_follow did not, by 26 blocks of 54,000 in its first row: the player's figure still stamped its inputs with the wall clock. The crush did not show it, as nobody steers a figure there.

The other places that read the clock were the host's count of silent seats and the client's count of a silent host, which would have ended a run whose frames took long.

## Why it matters
One clock read anywhere between the script and the host is enough to make runs differ, and a scene that does not use that path proves nothing about it. Judge repeatability on a scene with a steered figure, by comparing the rows of two runs and not only how the battle ended.
