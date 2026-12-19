---
awaiting: owner
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - Every spike reports against its own success criteria, with measurements taken on the reference hosts of D-KPT4F4OSPTZG3BFM
  - A written language evaluation (slice/s-evaluation) judges only the failures pomar causes, and lets the owner make the exit call (D-IOSZ6IHYW35NDQXJ)
  - The two 5,000-agent scale gates (D-BL4EQ7G7ZG3F3M3I) are passed, or each miss is explained as language-caused or as a design problem
  - The owner declares M0 done
  - The M0 work finishes within about four weeks of s-toolchain entering execute; that date is recorded in this unit's Log when it happens, and the time box starts then
---

# milestone/m0-tech-spikes

## Purpose
Find the project's biggest technical risks before design builds on them, and give the owner what they need to judge the provisional language. It is a set of parallel tech spikes, time-boxed to about four weeks (D-QKUEHKSELVD4AB6Y).

## Scope
In: Pinning the toolchain, the spikes that test the language and the scale gates, and the written evaluation that ends M0.
Out: The game's design, real content and art, and anything not needed to judge the language or the gates. Siege navigation and avatar melee latency wait for a later milestone.

## Context & constraints
The language is provisional and the gates are the owner's. Spike code may be thrown away at the gate, so the spikes keep no tests that pin it (D-D4FZG3W2Q7WUFBOS): they use one-off runs recorded as evidence, and periodic benches. The time box is tight if the owner's targets, deb19 ssh access and a Windows host are not in place in the first week; then the integration wave is cut, in the order s-net, s-windows, and not the rules spike.

## Next
Awaiting the owner: declare M0 done, and M1's aim, on the dert shelf's drive-calls/2026-12-20a/drive-calls.ask.json; the exit call is made (keep pomar). Then finalize and close M0, and scope M1 for the owner's approval

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Spikes: every slice closed against its own criteria on the reference hosts (dp report). Gates: sim 3.49 ms p99 (8), render crush path 0.92 / 1.48 ms (16.7 / 33.3), campaign 3.10 ms (50), netcode 233 ms at a 100 ms round trip (250) and 0.94 Mbit/s (3), laptop 1.09 / 1.58 ms; none missed. Evaluation docs/m0-evaluation.md; the owner's exit call 2026-12-19: keep pomar (D-IOSZ6IHYW35NDQXJ). Time box: started 2026-12-19, finished the same day, well inside four weeks.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner sets the s-net bandwidth per player (set in D-SI2UIL3H3IARI4KM)
- [x] decision: the owner sets the campaign size and daily-tick budget (set in D-SI2UIL3H3IARI4KM)
- [x] decision: the owner sets the rules evaluator throughput (set in D-SI2UIL3H3IARI4KM)
- [x] decision: the owner names the Windows host (set in D-SI2UIL3H3IARI4KM)
- [x] backlog: siege navigation (walls, gates, ladders) and avatar melee latency, as a later milestone
- [x] learning: whether pomar's threading ergonomics need a job system for the battle sim (answered by L-5WB3JRGUEWTIHQZC: they do not)
- 2026-12-19 phase initialize → execute

## Log
- 2026-12-19 initialized
- 2026-12-19 M0 time box started: s-toolchain entered execute on 2026-12-19
