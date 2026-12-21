---
created: 2026-12-21
---

# B-UTH35IXIGW2KJW72 Clash report leftovers: a split at contact, and receive timestamps

## Why
The end-of-run reports of a played clash leave two things out: the host's bytes per snapshot are not split at the clash, and the client's arrival gaps are blurred by its frames.

## Done-when
- the host reports bytes and datagrams per snapshot before and after contact, or bench:net does
- arrival gaps come from receive timestamps (SO_TIMESTAMP in core/net/c/udp.c and its Windows twin)

## Notes
From U-F3T5LQDTBRP3IRTI.
