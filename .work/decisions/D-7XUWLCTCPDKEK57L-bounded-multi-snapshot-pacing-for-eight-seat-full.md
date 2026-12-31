---
status: accepted
importance: structural
date: 2026-12-28
read_if:
  - you change host snapshot send scheduling, burst caps, or NoRoom deferral across seats
  - you change UDP socket buffer policy or multi-seat join convergence expectations
refs:
  - core/net/serve.pmr#SNAPSHOT_BURST_MOST
  - core/net/serve.pmr#send_all_by
  - core/net/snapshot.pmr#note_deferred
---

# D-7XUWLCTCPDKEK57L Bounded multi-snapshot pacing for eight-seat full-battle snapshot bursts

## Context
All seats of a host share one OS default UDP send buffer (`D-SZVAEUIP3EZTSXEY`). When eight seats simultaneously owe the full 5,040-agent battle, sending all ~400 datagrams in one snapshot overflows the send buffer (around 92 datagrams on Linux defaults), dropping tail seats or requiring larger socket buffers or sub-tick timers.

## Decision
Cap each host snapshot burst at a bounded datagram budget (`SNAPSHOT_BURST_MOST`), send lead datagrams first in rotating seat order, leave blocks carried by deferred or `NoRoom`-refused datagrams unmarked so they stay due automatically, and drain deferred blocks oldest-first across subsequent snapshots without waiting for another acknowledgement.

## Why
The owner explicitly accepted bounded multi-snapshot convergence over the two alternatives (`drive-calls/2026-12-28-eight-seat-burst`, `accept-bounded-pacing`, 2026-12-28): raising OS socket buffers violates `D-SZVAEUIP3EZTSXEY` and risks bufferbloat/loss, while sub-tick wakeup timers add scheduling complexity for a rare simultaneous-join burst when a 0.35 s bounded drain already gives every seat immediate lead state and nearby fighters.

## Consequences
Normal gameplay and single-seat joins stay unchanged, 8-seat simultaneous full-battle bursts never starve tail seats or inflate socket buffers, and any future change to snapshot pacing must preserve both `D-SZVAEUIP3EZTSXEY` and bounded oldest-first draining of deferred or refused blocks.
