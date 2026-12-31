---
status: accepted
importance: structural
date: 2026-12-27
read_if:
  - you change player bow controls, ranged lag compensation, or rewind stand history
  - you change fight event kinds, verdicts, or client arrow prediction reconciliation
refs:
  - core/net/fight.pmr#Fate
  - core/net/fight.pmr#Verdict
  - core/net/fight.pmr#Seat
  - core/net/rewind.pmr#History
  - core/net/uplink.pmr#EventKind
---

# D-46LZ2D2GMD4OVZTW Authoritative player bow lifecycle with exact historical stand rewind and live host flight

## Context
Player bows are in the first M3 cut under the co-op lag-compensation framework established in D-FGZVB444O5T66XOK and the shared player-AI fairness rule (D-4V36OLH2HLC3LFL4). Because moving infantry and horses orient their posed collision solids from velocity and horse heading rather than quantized combat facing alone, naive stand reconstruction would disagree with live hit geometry, and client-supplied draw timing or ammo accounting would allow race and duplication bugs.

## Decision
Track player weapon swaps, draws, cancellations, and releases inside the existing contiguous host-authoritative combat event stream without trusting client-reported draw durations, checking effective skill-adjusted cadence, strict rewind bounds, active slot, ammo availability, and pool capacity before consuming ammo. Record exact post-stand collision form, pose, facing vector, and step-start liveness in rewind history; on an accepted release, step the arrow forward across historical ticks from the player's release tick to host present against those exact stands (terminating on any target that was alive at that historical step so dead targets never ghost, while applying live damage only to still-living victims), then admit surviving arrows into live host flight. Carry the authoritative missile identifier on Launched verdicts and persist it with outstanding verdicts so clients reconcile local predicted arrows cleanly across every verdict and snapshot arrival order.

## Why
Rewinding to the player's release tick and stepping forward to host time makes point-blank shots responsive against moving targets while keeping medium- and long-range flight strictly in shared host time. Persisting exact collision stands prevents rewind hit geometry from diverging from live contact sweeps, checking capacity before spending ammo prevents silent arrow loss, and keying client prediction handover on the authoritative missile identifier eliminates duplicate or orphaned predicted arrows.

## Consequences
Rewind history grows per-agent stand fields and is invalidated to the current tick on edited-content loads so renumbered pose or form tables cannot be dereferenced. Players hit by arrows resolve directly against live stands including resting shields rather than melee's guard-delay queue.
