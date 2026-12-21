---
created: 2026-12-20
---

# B-5I4LN2D23MH7D6K4 Size the socket buffers from net.json and cap datagrams at an MTU-safe size

## Why
TODO: the need or problem, and who has it.

## Done-when
- both buffers come from net.json
- net content refuses a datagram size above an MTU-safe ceiling
- the host report counts only sends the socket took

## Notes
SO_RCVBUF and SO_SNDBUF are the system's defaults, wire.datagram_bytes has no MTU-safe ceiling, and the host report counts sends the socket dropped as sent (udp-hardening's review B5). Found in U-XQ27E345DQWXPVL2.
- Weighs more since U-YVMVIS7AAPZB6MBU: snapshot datagrams are now normally filled towards wire.datagram_bytes.
