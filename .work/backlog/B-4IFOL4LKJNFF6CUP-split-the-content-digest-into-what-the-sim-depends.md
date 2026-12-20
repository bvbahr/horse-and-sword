---
created: 2026-12-20
---

# B-4IFOL4LKJNFF6CUP Split the content digest into what the sim depends on and what it does not

## Why
TODO: the need or problem, and who has it.

## Done-when
- a client-only setting can differ between host and client without refusing the join, and anything the sim reads still refuses it

## Notes
The join's content digest covers all of content/net/net.json, including client-only settings (interpolation, join retry times, the test link), so a player who tunes one is refused with a content mismatch. Found in U-QTPFPC4R5OD27VSN.
