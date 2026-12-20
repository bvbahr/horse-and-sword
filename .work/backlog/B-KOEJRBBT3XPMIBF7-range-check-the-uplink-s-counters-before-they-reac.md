---
created: 2026-12-20
---

# B-KOEJRBBT3XPMIBF7 Range-check the uplink's counters before they reach a save

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
The host reads a command's `newest` and the stance's `number` as u32 and keeps them as i32 in `Inputs`, which a save requires in 0..2^31-1. A client sending a value of 2^31 or more makes the host's saves unresumable. Refuse such a command at decode, for both fields (found in the s-spectate review).
