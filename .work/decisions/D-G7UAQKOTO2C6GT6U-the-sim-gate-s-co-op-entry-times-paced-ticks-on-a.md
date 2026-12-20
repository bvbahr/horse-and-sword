---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - running or changing the sim gate, or setting up a gate host
refs:
  - content/bench/benches.json
  - content/bench/hosts.json
  - bench/runner/main.pmr
---

# D-G7UAQKOTO2C6GT6U The sim gate's co-op entry times paced ticks on a host held at full clock speed

## Context
Back to back, the co-op tick was 1.8 ms at p99 on deb19; paced at 30 Hz, as a host plays it, the powersave governor let the clock fall to 800 MHz between ticks and p99 rose to 8.3 ms. The owner asked for the host to be held at full speed.

## Decision
The co-op entry (battle-coop-paced-1t) times paced ticks, and the runner refuses a gate host whose governor is not one content names as holding the clock up; a host without cpufreq is refused unless its content allows it. The crush entries stay back to back, since pacing needs a hosting record.

## Why
Paced ticks are what a host plays, and back to back hid the clock drop, while paced at powersave measured the governor, not the sim. A virtual machine's clock is the hypervisor's, so nothing shows it is held; gate numbers are judged only on the named bare-metal host.

## Consequences
deb19 runs the performance governor, set by the owner as root and kept by a tmpfiles line; a new gate host needs the same root step before its first run.
