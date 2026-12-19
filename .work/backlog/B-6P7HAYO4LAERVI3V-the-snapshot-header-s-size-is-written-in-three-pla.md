---
created: 2026-12-19
---

# B-6P7HAYO4LAERVI3V The snapshot header's size is written in three places

## Why
The header's size is written in the encoder (core/net/snapshot.pmr), as `SNAPSHOT_HEADER_BYTES` in core/net/content.pmr (the worst case, which the content check fits blocks against) and as a literal 16 in bench/net/snapshot_run.pmr (the figure the bench counts). They can drift apart without any check noticing, and the bench's header share and the load-time refusal of oversized blocks would then be wrong.

## Done-when
- The encoder owns the header's size (worst case and the bench's count both come from it), and the content check and the bench read it from there

## Notes
TODO
