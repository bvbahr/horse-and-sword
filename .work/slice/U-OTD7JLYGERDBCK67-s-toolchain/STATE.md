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
Lead reviews the branch, merges it, dispatches the windows workflow once and records the Harvest; then the slice can close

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
- [ ] learning: toolchain, language. pomar ships exact release archives for linux x64/arm64, macOS and Windows x64, and the archive carries std and the SDL3, OpenGL and stb bindings, so one pin (0.1.2, digest in mise.lock via mise's github backend) fixes compiler, standard library and bindings together. No dependency manager or build file exists or is needed; a project is a folder (`pomar build server`).
- [ ] learning: toolchain, language. One binary gives type check (`pomar check --deny-warnings`), formatter check (`pomar fmt --check`) and tests, so the gate needs no extra tool except licences; there is no lint beyond compiler warnings and no incremental build or watch cache for builds (the whole program is rebuilt every time; cold and warm builds measured equal).
- [ ] learning: toolchain, language. Windows builds natively only through MSVC (`cl`, `link`, `SDL3.lib` from the VC development zip, `vsenv.bat`); the Linux path is `cc`. pomar can also cross-build `--target windows-x64` through `zig cc` (documented, not tried here): a possible way to prove Windows from the Linux hosts, to try in slice/s-windows.
- [ ] learning: toolchain, our design. SDL3 is a system library, not vendored: Linux needs apt libsdl3-dev (3.2.10 here), Windows the pinned VC zip; the binding was generated against 3.4.2 headers and still runs on 3.2.10. The SDL version is therefore a second pin, outside mise.
- [ ] learning: toolchain, library (mise). `mise.lock` records archive digests for every platform including windows-x64, and pipx tools lock with hashes under `.mise/locks`; mise templates have no file-exists test, so the scratch default is stated and hosts without /scratch must set HAS_BUILD. Per-worktree git hooks need `extensions.worktreeConfig`, a clone-owner switch (design of the multi-worktree workflow).
- [ ] learning: friction, language. Compiler errors name the line, the column and usually the fix (`there is no const: write let MAX = 10`, `setup is not a pointer, write &mut setup`, `this String needs a buffer`), so the three mistakes of a first program were fixed in one pass each. The call-site rules (`&mut x` to pass, `mut x` to call a mutating method) are the main learning cost.
- [ ] learning: friction, language. `pomar check` takes one path while `pomar fmt` takes several, so the gate lists core, server and client as separate commands. std has no signal handling that I found (grep of std/os*.pmr), so a server that runs until signalled has no clean-shutdown hook; the empty server logs and exits instead.
- [ ] learning: FFI, language and library. `sdl3::GlWindow.open` asks for GL 4.6 core and falls back to 3.3; under xvfb with no GPU it got `4.5 (Core Profile) Mesa 25.0.7 on llvmpipe`, so the OpenGL window and context work headless on this host and in CI containers. Every raw GL call needs `#unsafe`, and each goes through a generated `pomar_glFoo` wrapper that looks the function up on first call (per-call cost not measured; the render spikes should).
- [ ] learning: correctness, language. Overflow and conversion checks stay on in `--release` (`--unchecked` removes them), and 0.1.2 made parallel code generation deterministic (identical C for identical sources), which the cross-platform hash comparison of the sim relies on; the Windows build uses MSVC while Linux uses gcc, so a hash mismatch would not be attributable to pomar alone.
- [ ] learning: performance, language. Builds on this host (16 cores, load 4 to 8, so not a quiet run and not a reference measurement), the empty programs, three runs each, equal cold and warm: server debug 0.04 s, client debug 0.08 s, server release 0.53 s, client release 1.35 s (earlier single runs under load 8 gave 0.82 s and 2.3 s). Binaries: debug 481 KB and 1.18 MB, release 37 KB and 538 KB. `pomar check` of the client is 11 ms for 13 545 lines in 26 modules (the std and bindings it loads); the whole `check:static` (three checks, fmt, reuse) takes about 1 s. These say nothing about build time at game scale; the spikes' real code needs the same measurement.
- [ ] backlog: try `pomar build --target windows-x64` through zig cc from Linux as a cheaper Windows proof than the Actions workflow.
- [ ] process: AGENTS.md Drive `test:` line says "mise run check once s-toolchain provides it"; it now does (the lead edits it).

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-toolchain → slice/s-toolchain (parent U-D4SGJOS7P47XSXXI → U-CU3XTACESHQUN24O)
- 2026-12-19 phase initialize → execute
- 2026-12-19 coder: skeleton, pins, gate, Windows workflow and learnings on branch worktree-agent-aaf3765f2157816cf; the workflow is unverified until dispatched
