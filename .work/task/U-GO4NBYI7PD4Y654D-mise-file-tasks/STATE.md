---
phase: execute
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
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Probe on a throwaway branch whether mise on the hosted Windows runner runs an extensionless bash file task (with _default, depends, arguments and a pomar build under the MSVC environment).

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
