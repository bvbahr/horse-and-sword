---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - A bench reports p50 and p99 from a stated number of repeated runs on each host
  - A run is noisy by a stated rule (a CPU load threshold or a coefficient-of-variation limit), and a noisy run is voided and reported as such
  - A run waits for low CPU load up to a timeout before it starts
  - Each run records the commit, the host, the load and the build mode
  - The sim mode runs as agent1@deb19.lan over ssh, with no -march=native in binaries sent to deb19
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-bench-runner

## Purpose
Build the runner that takes the gate measurements of D-KPT4F4OSPTZG3BFM: the sim over ssh on deb19, and the render on gpc21 under a quiet-host runner. Benches run periodically, not on each merge.

## Scope
In: The runner, its noise rule and its recorded fields, for both hosts.
Out: The benches' content (each spike owns its bench) and per-merge runs.

## Context & constraints
gpc21 is shared and loaded, so its numbers are only trusted through the quiet-host runner. deb19 is quiet and low-end, with four threads and no -march=native so the binary runs there.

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
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-bench-runner → slice/s-bench-runner (parent U-D4SGJOS7P47XSXXI → U-XXRNP3EOL6VJ6M6X)
