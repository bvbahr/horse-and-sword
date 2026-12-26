---
created: 2026-12-26
---

# B-PMPGWOC6IUSHEMTB A host with eight seats can send everyone the whole battle at once

## Why
All players of a host share one send buffer. With eight seats, a moment at which everyone is owed the whole battle, a join on top of a hold-up of the host say, can fill it, and what the kernel refuses then is lost for whoever comes last.

## Done-when
- With eight seats and everyone owed the whole battle at once, no send is refused, or what is refused goes out with the next snapshot

## Notes
From the reviews of U-EZ622GTLNRWFEPIH (2026-12-25). Never seen, only reckoned: the most one player's snapshot takes is 12,480 to 16,128 bytes of the 212,992 after a hold-up, and a join 120,768. D-SZVAEUIP3EZTSXEY keeps the sockets at the system's buffers for the sake of what is received; the send side was not measured there. The other way is to spread the sends over the tick.
