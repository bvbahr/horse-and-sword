---
created: 2026-12-31
---

# B-DH7WLN5S4BFKGQPG The hang-up test gives a starting server too little time on a loaded host

## Why
`server/signals_test.pmr` gives a debug server 5 s to say that it is up. Alone it takes 0.2 to 2 s on gpc21 at a load of 130 (main and `campaign-spike` alike, 12 starts each, 2026-12-31), but a whole `mise run check` failed on nothing else when it took longer with every suite running at once.

`cd6512b6` on `campaign-p3-squares` gives all six waits one limit of 15 s (`HANG_S`). `campaign-spike` does not land on main for a long while, so pick that commit onto main with the next change that lands anyway; a run of the whole check for it alone is not worth the turn.

## Done-when
- main's test waits up to 15 s for a server that has not ended, and still ends at once when it has

## Notes
TODO
