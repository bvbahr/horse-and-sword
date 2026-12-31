---
created: 2026-12-31
---

# B-OMOJ4I7C5Q4ME5XO The campaign's smoke run ends in its time limit on a slow host, before its battle begins

## Why
TODO: the need or problem, and who has it.

## Done-when
- The smoke passes beside two busy loops on one processor, and still fails, by name, when the battle cannot be entered.

## Notes
The campaign's smoke run gives up after 60 s. On a host with little processor time that is before its battle begins: on gpc21, at a load of 78 to 113, 2 of 3 runs of one build ended so, and beside two busy loops on one processor of deb19 all 3 runs of each of two builds did, after the same 44 or 45 frames.

Likely, not proven: the host gives up preparing the battle after 15 s (`DEFAULT_PREPARE_TIMEOUT_S`) while the client still warms up its renderer, and the smoke asks for its battle only once. A limit that counts from the first frame, and asking again, would tell a slow host from a broken battle.
