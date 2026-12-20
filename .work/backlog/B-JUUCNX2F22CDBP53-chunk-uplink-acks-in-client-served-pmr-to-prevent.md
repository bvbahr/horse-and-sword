---
created: 2026-12-20
---

# B-JUUCNX2F22CDBP53 Chunk uplink acks in client/served.pmr to prevent put_u8 overflow on slow frames

## Why
When a slow client frame (such as debug Mesa llvmpipe smoke tests) queues more than 255 snapshot acks before sending, uplink::encode panics inside put_u8 unless acks are split across datagrams.

## Done-when
- client/served.pmr splits queued uplink acks into <=255-entry chunks per datagram on main without dropping acks or panicking under slow frames

## Notes
Spotted during art-style-sketches llvmpipe smoke testing.
