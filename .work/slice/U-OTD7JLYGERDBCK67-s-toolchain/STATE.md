---
phase: execute
parent: U-CU3XTACESHQUN24O
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - A fresh checkout builds and runs an empty core, server and client through mise tasks with pinned tool versions
  - The same empty skeleton builds for Windows
  - The static-analysis gate runs in the hooks and fails on a seeded defect
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-toolchain

## Purpose
Pin the pomar toolchain, set up the starting repo layout (core, server, client and content as a layout to start from and not a design), the static-analysis gate and the mise tasks that run them.

## Scope
In: Toolchain pin, layout, gate, mise tasks. Build output goes under /scratch/$USER/horse-and-sword.
Out: Any game logic, and tests (D-D4FZG3W2Q7WUFBOS).

## Context & constraints
The pillars require static analysis to gate every commit. darg-pomar's toolchain pins are the precedent to adapt.

## Next
Coder subagent builds toolchain pin, layout, gate and Windows skeleton on a worktree branch

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
1. Fresh checkout, empty core/server/client (pomar 0.1.2 pinned in `mise.toml`, archive digests in `mise.lock`). A copy of the staged tree in a new folder with an empty build dir: `mise install` then `mise run build` built core, server and client (debug 3.8 ms / 20 ms / 60 ms); `mise run smoke` ran the server (logs `server up`, `server down`, exit 0) and the client for 5 frames under xvfb (`client: 4.5 (Core Profile) Mesa 25.0.7 on llvmpipe`, exit 0).

2. `.github/workflows/windows.yml` (weekly cron and `workflow_dispatch` only; `windows-latest`): msvc-dev-cmd, mise-action (pomar from `mise.lock`, `--locked`), the SDL3 3.2.10 VC development package fetched by digest, then `mise run build` and a run of the server. It passes `actionlint`. UNVERIFIED: it has never run, only the lead's dispatch proves it. The client is built and linked there, not run (the runner has no GPU).
3. `mise run check` = `pomar check` (core, server, client; `--deny-warnings`), `pomar fmt --check`, `reuse lint`, `dp check`; it passes on the branch. `.githooks/pre-commit` runs the first three on a copy of the staged tree, then `dp check --staged --hook`; `.githooks/commit-msg` runs `dp check-msg`. In a fresh clone of the branch, `mise run hooks` then a commit with `let unused: int = "text"` added to server/main.pmr was refused (not committed, defect reverted by discarding the clone):
   ```
   [check:static] $ pomar check core --deny-warnings
   [check:static] $ pomar check server --deny-warnings
   server/main.pmr:6:23: error: expected int, found Str
   [check:static] ERROR task failed        (commit exit status 1)
   ```
   The hooks are per worktree (`git config --worktree core.hooksPath`) so a branch without `.githooks` keeps dev-proc's own hook; this clone has several worktrees and no `extensions.worktreeConfig`, so `mise run hooks` refuses here and says to set it once.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-toolchain → slice/s-toolchain (parent U-D4SGJOS7P47XSXXI → U-CU3XTACESHQUN24O)
- 2026-12-19 phase initialize → execute
- 2026-12-19 coder: skeleton, mise tasks and pins on branch worktree-agent-aaf3765f2157816cf
