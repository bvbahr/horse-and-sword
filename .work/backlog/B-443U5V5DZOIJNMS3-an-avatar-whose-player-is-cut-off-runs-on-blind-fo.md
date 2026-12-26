---
created: 2026-12-26
---

# B-443U5V5DZOIJNMS3 An avatar whose player is cut off runs on blind for three seconds

## Why
A player whose link drops while they run goes on running blind for 3 s on the host: it repeats their last input until the seat falls silent (`seat_silence_ms`). When the link is back they find their avatar about 9 m on, perhaps among the enemy, or dead.

## Done-when
- An avatar whose player has not been heard for longer than a loss of datagrams explains stands, well before the AI takes the seat
- Under the loss and jitter of `bench:net` an avatar halts no oftener than today

## Notes
- From the last review of U-4I3AR7FZQBAXAXVV (2026-12-26): `core/net/uplink.pmr#take` repeats the input, `halt` stops the avatar when the AI gets the seat. The client's own avatar already stands after `extrapolation_ms`, so the two would agree.
- The reviewer's trial with a player who stood still during an 8 s cut also jumped, 4.62 m, and no one has found why.
