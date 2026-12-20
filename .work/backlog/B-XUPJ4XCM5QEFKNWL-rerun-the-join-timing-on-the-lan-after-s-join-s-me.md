---
created: 2026-12-20
---

# B-XUPJ4XCM5QEFKNWL Rerun the join timing on the LAN after s-join's merge

## Why
TODO: the need or problem, and who has it.

## Done-when
- the join timing, refusals and seat move are shown again on deb19 and gpc21 from main

## Notes
s-join's LAN numbers (host on deb19, client on gpc21: join round trip 1-6 ms, join to first snapshot p50 190 / worst 214 ms) predate its last merge, which grew the accept by 12 bytes, and its refusal and seat-move runs predate the fix round. Fold into the next two-machine run (M1 slice 9 or 10). Found in U-QTPFPC4R5OD27VSN.
