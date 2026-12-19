---
created: 2026-12-19
---

# B-PCZRM6PDREJRZ775 Check a snapshot datagram before writing it into history

## Why
snapshot Client.receive (core/net/snapshot.pmr) writes into history before checking reader.failed, so a malformed datagram corrupts an older tick.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
TODO
