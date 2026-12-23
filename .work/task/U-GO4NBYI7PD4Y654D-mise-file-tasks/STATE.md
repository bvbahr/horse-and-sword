---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - mise.toml holds only settings and tools; every task is a file under mise-tasks/ with the same name, description and depends as before
  - 'HAS_BUILD has no default: a task or the pre-commit hook run without it stops and says to set it in the user mise config'
  - XDG_CACHE_HOME is set only for the commands that run pomar; mise x -- uv cache dir gives the user's own uv cache
  - mise run check, smoke, net:hash, save:resume and bench:loop pass on Linux, and arguments after -- reach the program
  - The Windows workflow passes, net:udp included
---

# task/mise-file-tasks

## Purpose
Move the tasks and the derived build paths out of mise.toml into mise-tasks/ file tasks and a sourced toolchain/env.sh, so the host's user-scope mise config decides HAS_BUILD and pomar's cache setting no longer leaks into mise's own tool installs (uv).

## Scope
In: every [tasks.*] of mise.toml (35) as a bash file task under mise-tasks/; toolchain/env.sh (HAS_BUILD check, HAS_OUT, EXE, the pomar cache); dev/loop.sh, dev/smoke-resume.sh and .githooks/pre-commit sourcing it; the shell lint over mise-tasks/; the Windows workflow.
Out: changing what any task does; the build-folder key (it stays sha256 of the checkout path, 12 hex digits, so existing folders keep working).

## Context & constraints
- mise works out mise.toml's [env] templates before mise.local.toml, so a HAS_BUILD set there never reached HAS_OUT; the host's user-scope mise config loads first and does (owner's choice, 2026-12-20).
- XDG_CACHE_HOME in [env] reached mise's own `uv tool install reuse`, which failed on deb19 where /scratch/$USER cannot be made.
- Owner calls: no default HAS_BUILD (fail and say to set it); the host sets it in its user mise config; AGENTS.md:9 reworded (d40bfc6).
- Windows CI runs build, build:server, build:client, build:bench-battle, build:net-hash, build:bench-net, net:hash and net:udp through mise; whether mise runs an extensionless bash file task there is unproven.
- Plan reviewed by a subagent (sound with changes); the plan and review live in the lead's conversation artifacts.


## Next
Every criterion holds; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Windows probe (throwaway branch, run 50613148022, deleted after): on windows-latest with msvc-dev-cmd and mise 2026.12.2, `mise tasks ls` lists extensionless file tasks next to the toml ones; `mise run probe -- a "b c"` ran its depends first, then `_default` under Git Bash 5.3 (MINGW64) with the two arguments intact; `cl` is on PATH inside the task and `pomar build server` from it succeeded; a task exiting 7 fails `mise run`. No .ps1 companions are needed.
- Tasks: after each group `mise tasks ls --json` (name, description, depends) matched the baseline taken before the move, 35 of 35 (check:static's description since names the build-folder test it gained). A fresh clone of the branch lists the same 35: the first build commit had left mise-tasks/build/ out, ignored by .gitignore's build/, which is now /build/.
- Linux on gpc21: `mise run check` passes (env-test.sh, shellcheck over mise-tasks/); smoke, net:hash (1 and 4 threads agree, 0x708fb386dd1c4e29), save:resume, net:udp pass; `mise run build:server -- --quiet` and `run:server -- --seconds 1` pass the arguments; bench:loop runs dev/loop.sh through env.sh (5 cycles, 112-142 ms).
- Without HAS_BUILD (`env -u HAS_BUILD MISE_GLOBAL_CONFIG_FILE=/nonexistent mise run build:server`) the task stops with the message naming ~/.config/mise/config.toml, exit 1; check:records and hooks still run.
- `env -u XDG_CACHE_HOME mise x -- uv cache dir` gives /home/agent2/.cache/uv: mise no longer sets XDG_CACHE_HOME.
- On main since PR #1. The Windows workflow failed there for two reasons of its own, not the tasks' (runs 50732305945 and 51443523019): the pattern that reads net:hash's line did not know the numbers it had gained, and the server, which serves until it is ended, held the first run to its limit of 30 minutes (the second was cancelled at that step). The build step passed in both, in 8 and 12 s.
- The Windows workflow passes on 26806f1 (run 51445132219, 2026-12-23): build, server, client, screenshots; the sim's digests at 1, 3 and 4 threads and net:hash at ticks 900, 1800 and 3600 match Linux's; net:udp sent 38 bytes over loopback and decoded them.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: mise works out mise.toml's [env] templates before mise.local.toml's, so a value set in the local file never reaches what mise.toml derives from it; the user-scope config loads first (L-66APUMUT27XCUHKW)
- [x] learning: mise on the hosted Windows runner runs extensionless bash file tasks through Git Bash, with _default, depends and arguments, and the MSVC environment reaches them (L-TPRLC6HM7ALLVMP7)
- [x] learning: verify a move of files from a fresh clone, not the worktree: .gitignore's unanchored build/ silently kept mise-tasks/build/ out of the commit while every local check passed (dropped: the pattern is anchored, and CI checks a fresh clone on every push)

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Windows probe passed; toolchain/env.sh, its test and the shell lint over mise-tasks/ added
- 2026-12-20 pre-commit asks mise for HAS_BUILD through env.sh and hands it to the snapshot
- 2026-12-20 build tasks moved to mise-tasks/build/; mise tasks ls --json unchanged
- 2026-12-20 run, smoke, bench, net and save tasks moved; smoke, net:hash, save:resume, net:udp and run:server -- --seconds 1 pass
- 2026-12-20 check, hooks and loop tasks moved; mise run check passes; core.hooksPath was absolute (the main checkout's hooks ran in every worktree), reset to the relative .githooks by mise run hooks
- 2026-12-20 [env] stripped from mise.toml; mise.toml holds settings and tools only
- 2026-12-20 branch review (pro subagent): blocker (mise-tasks/build/ ignored) folded into the build commit; smoke's trap reaps the server, stale comments fixed, the loop tasks leave env.sh to dev/loop.sh, sha256 falls back to shasum on macOS
- 2026-12-20 Windows run 50614146759 failed: pomar could not write under a HAS_OUT nothing had made (no cache there on Windows); env.sh now makes it
- 2026-12-20 README gains a Building section: HAS_BUILD in the user mise config comes first (owner's ask)
