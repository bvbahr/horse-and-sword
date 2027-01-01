---
created: 2026-12-21
---

# B-T5JI6WSLC3UPJU4J Confirm snapshot datagrams instead of runs of blocks

## Why
A snapshot owes the host about 33 confirmations, one per run of consecutive blocks, each repeated 3 times, so every command goes out full with 64 of them, about 480 bytes. In the bench a tenth of them expire before all their repeats are sent. A client at 60 fps may send about 60 such packets a second, against 20 snapshot datagrams down, on the same Wi-Fi.

## Done-when
- the host remembers which blocks each datagram held, and a client confirms datagrams, 1 to 3 a snapshot
- bytes and packets up are shown before and after for a real client

## Notes
Found by the review of U-YVMVIS7AAPZB6MBU. The client rate is read from the code, not measured.
- Since U-HUA3DANCS4MEK3II (2027-01-01) every confirmation is said once before any is said again. Seen there: a client sends about 32 kB a second up, and at 20 frames a second some confirmations still go unsaid (joins/deaf-player-trial on the shelf).
