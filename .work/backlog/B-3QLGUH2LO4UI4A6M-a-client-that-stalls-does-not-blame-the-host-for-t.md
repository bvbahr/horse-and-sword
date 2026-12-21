---
created: 2026-12-21
---

# B-3QLGUH2LO4UI4A6M A client that stalls does not blame the host for the silence

## Why
A client whose own frame stalls for silence_ms (5 s) reads no packets meanwhile, then ends with HostSilent, which blames the host for the client's own stall.

## Done-when
- time the client spent stalled does not count as the host's silence
- a host that is really gone still ends the client in time

## Notes
Seen once on llvmpipe with a 5677 ms first frame, before the warm-up. From U-WVQFQIJCMKDBFEQX.
