---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are planning M0, scoping a spike or judging whether M0 is done
refs:
---

# D-QKUEHKSELVD4AB6Y M0 is parallel tech spikes, time-boxed, owner makes the exit call

## Context
Owner's kickoff answer `first-milestone`, 2026-12-19: tech spikes.

## Decision
The first milestone, M0, is a set of parallel tech spikes: battle scale, netcode, rules evaluator, campaign throughput, state-preserving restart and Windows. It is time-boxed to about four weeks, and the owner makes the exit call.

## Why
The biggest risks (language ecosystem, battle scale, netcode volume) are cheapest to find before any design is built on them.

## Consequences
The spikes run in parallel within the time box, a spike may be cut if time is short, and the owner, not the agents, declares M0 done.
