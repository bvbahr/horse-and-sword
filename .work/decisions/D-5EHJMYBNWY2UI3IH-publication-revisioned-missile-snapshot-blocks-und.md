---
status: accepted
importance: structural
date: 2026-12-27
read_if:
  - you change missile replication, net snapshot bandwidth budgeting, or landed missile visuals
  - you change save rollback resynchronization or wire datagram fit checks
refs:
  - content/net/net.json
  - core/net/handshake.pmr
  - core/net/header_code.pmr#AvatarState
  - core/net/snapshot.pmr#held
  - core/net/uplink.pmr#Command
  - core/save/host.pmr
---

# D-5EHJMYBNWY2UI3IH Publication-revisioned missile snapshot blocks under a shared per-seat bandwidth scheduler

## Context
Replicating hundreds of simultaneous flying arrows and landed visuals across eight seats must stay within the per-player upload budget and datagram size limit (D-HIF5COZLUTITDA4D), handle packet loss, reconnects, unreachable seats, save rollbacks, and gore-switch suppression (D-PVTOV3P2MKUUD6FJ), without introducing unbounded host memory or colliding with melee snapshot encoding.

## Decision
Replicate in-flight missiles as host-authoritative snapshot state partitioned into fixed atomic blocks tagged by a host session epoch and monotonic publication revision decoupled from physical release tick, rather than fire-and-forget launch events. Confirm block receipts against exact recently transmitted revisions, re-acknowledge validated duplicates so lost acknowledgements converge, trigger rate-limited block resynchronization if a client lacks a retained active slot, and advance the host epoch modularly on save restores and revision wraps with confirmed header-only delivery so even empty-world rollbacks clear stale client state. Route fight verdicts across all ticks, agent snapshots, and missile traffic through one unified per-seat sliding-window bandwidth scheduler with a guaranteed missile floor and fair oldest-first overdue draining, enforce fail-closed datagram fit checks against configurable datagram sizes, keep landed arrows as a bounded best-effort visual ring suppressed on bodies client-side when gore is off, and decode snapshot aim pitch ranged-aware so it cannot collide with melee flags.

## Why
Fire-and-forget spawn events silently lose arrows under packet loss and cannot populate airborne volleys on join, reconnect, or rollback. Decoupling publication revision from physical release tick guarantees tick-zero launches, rewound player shots, and rapid slot reuse always replicate reliably. A unified per-seat scheduler prevents independent agent and missile caps from stacking above the upload budget while guaranteeing liveness and zero traffic to unreachable seats.

## Consequences
Unreachable seats pay zero missile wire cost and bounded fixed bookkeeping memory. Landed missiles are never persisted in saves and never affect simulation state, while M3 implementation gates verify synchronized bursts, packet loss, empty-world rollbacks, and epoch rollover under the shared scheduler.
