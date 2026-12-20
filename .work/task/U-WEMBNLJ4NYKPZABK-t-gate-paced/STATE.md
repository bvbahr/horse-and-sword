---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - the sim gate's definition on a clocking-down host is decided and recorded
  - the gate entries follow it
  - The gate's sim entry times paced ticks, and a bench run records the host's CPU frequency governor, refusing a gate run whose governor would let the clock drop between ticks
  - The owner sets deb19 to the performance governor, persistent across reboots (a root step the agent cannot take)
  - A paced gate run on deb19 at full speed is within 8 ms at p99, recorded in bench/results/gate.jsonl
---

# task/t-gate-paced

## Purpose
The sim gate measures ticks paced at 30 Hz as a host plays them, on deb19 held at full clock speed, as the owner asked

## Scope
In: the bench's paced mode as the gate's sim entry; a governor read and refusal in bench-battle or the gate task; the gate run on deb19 after the owner's root step; the decision recording what the gate measures
Out: changing deb19 ourselves (no sudo there); other hosts' power settings

## Context & constraints
Owner on drive-calls/2026-12-20f-gate-clock: 'can we set the power governor to not go low on the Hz?'. deb19 (intel_pstate, governor powersave, EPP balance_performance, 800 MHz to 3.8 GHz) gives agent1 no sudo, so the owner sets performance as root. Back to back the coop tick is p99 1.80 ms; paced at powersave 8.3 ms, with a core kept busy 1.85 ms (s-m1-gates U-6GEQ4JTVNLF2YXAQ).

### Origin
Promoted from backlog: B-K3CCTGBU6B5WV3FL Decide how the sim gate treats a host that clocks down between ticks

### Why
On deb19's default power setting a paced 30 Hz tick runs at 800 MHz, so the co-op tick is 8.3 ms paced against 1.8 ms back to back; which one the 8 ms bar judges is the owner's call.

### Done-when
- the sim gate's definition on a clocking-down host is decided and recorded
- the gate entries follow it

### Notes
From s-m1-gates (U-6GEQ4JTVNLF2YXAQ). Sheet: drive-calls/2026-12-20f-gate-clock/2026-12-20f-gate-clock.ask.json on the shelf. Until answered the gate times ticks back to back, as M0 did; `--paced` exists on bench-battle.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
