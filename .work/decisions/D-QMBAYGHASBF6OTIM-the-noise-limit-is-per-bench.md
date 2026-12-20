---
status: accepted
date: 2026-12-19
read_if:
  - you add a bench or change its noise limit or bar
refs:
  - content/bench/benches.json
  - bench/runner/main.pmr#judge
  - bench/runner/config.pmr#Bench
---

# D-QMBAYGHASBF6OTIM The noise limit is per bench

## Context
Benches differ in how much of the host they use, so one limit would either void good runs or pass noisy ones.

## Decision
Each bench carries its own limit (cv_max) in content: 0.15 for the four-thread crush, 0.05 to 0.1 for the rest. A miss of a bar is always recorded as over, noisy or not.

## Why
Four threads on four cores leave nothing for ssh and the system, so that bench is noisier by design. Recording a miss as over regardless keeps a loose limit from hiding a regression.

## Consequences
A new bench states its limit when it registers; the runner names none.
