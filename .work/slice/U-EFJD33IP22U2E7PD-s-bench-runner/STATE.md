---
phase: finalize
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
Reviewer checks the runner; the render bench registers itself in content/bench/benches.json when it exists

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Every bench is registered in content/bench/benches.json (battle crush 1t and 4t, campaign tick, eval and frame, render tiered) with its bar from D-SI2UIL3H3IARI4KM and D-BL4EQ7G7ZG3F3M3I; the runner names none.
- One run of each at commit 0c54d3c, recorded in bench/results/gate.jsonl, no retries, all within: on deb19 (load1 0.2-0.3 before) crush 1t p50 2.342 ms, p99 4.110 ms (worst repeat 4.183); crush 4t p50 0.742 ms (cv 0.025), p99 3.486 ms (worst repeat 4.289, cv 0.224); campaign tick p99 3.096 ms against 50; evaluator 16.75 M cond/s against 1; bubble frame p99 0.155 ms against 2. On gpc21, with load1 0.22, GPU 0% and no compute apps before, render-tiered frame p50 0.56 ms and p99 0.94 ms (worst repeat 1.00) against 16.67 and 33.3.
- Noise limits are per bench: 0.05 of p50 for the one-thread crush, 0.15 for the four-thread crush, 0.1 for the rest. The four-thread crush uses all four cores, and its p50 spread was 0.003-0.107 on a quiet deb19.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: friction, our design: a 5-repeat 4-thread run of the crush on deb19 (4 cores) shows one repeat in about three with a p50 25 percent over the rest (0.84-0.89 against 0.69 ms), where the 1-thread run spreads 0.3 percent; four threads leave no core for ssh and the system, so the sim gate's noise is the host's load by design, and the noise metric is p50 (p99 of 600 ticks is bimodal on its own, 2.0-3.5 ms)
- [x] learning: correctness, our design: the 1-minute load average includes the bench's own load (0.25 to 0.56 over a 4-thread run), so a quiet-host rule can judge it only before the run; after the run it is recorded, and noise is judged by the spread of the repeats
- [x] learning: toolchain, pomar: std/process, std/json, std/flag and std/os were enough for the whole runner (ssh and scp as plain argv, waitfor spawned, JSON read through core/content/reader and records written with json::encode), so the runner is pomar; gaps were small: no Reader.texts (added to core/content/reader.pmr), Output.capture needs two allocators, a flag set stops at the first positional so flags go before the host
- [x] decision: bench results append to the committed bench/results/gate.jsonl, because the trend across commits is the record the periodic gate exists for; raw output stays under /scratch/<user>/horse-and-sword/<hash>/gate/raw; .gitattributes marks it merge=union, and each record cites the commit it ran on, so integration must keep those commits: merge, never squash or rebase
- [x] decision: the noise limit is per bench (cv_max in benches.json): 0.15 for the four-thread crush because four threads on four cores leave nothing for ssh and the system, 0.05 to 0.1 elsewhere; a miss of a bar is always recorded as over, noisy or not, so a loose limit cannot hide a regression

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-bench-runner → slice/s-bench-runner (parent U-D4SGJOS7P47XSXXI → U-XXRNP3EOL6VJ6M6X)
- 2026-12-19 phase initialize → execute
- 2026-12-19 gate runner written in pomar: bench/runner, content/bench (hosts, benches), mise bench:gate
- 2026-12-19 review round: rebased on main; gates, env and per-bench noise limits in content; content validated as names; render and campaign benches registered
- 2026-12-19 phase execute → finalize
