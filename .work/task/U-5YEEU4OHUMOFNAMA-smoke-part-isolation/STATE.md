---
phase: execute
parent: U-JG4XRI7AJ2KUDN3A
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Every server started by mise run smoke and dev/smoke-resume.sh binds an ephemeral port (--port 0) and isolates XDG_STATE_HOME, key files, and temporary outputs per part under $HAS_OUT
  - mise run smoke runs all 10 existing sequential parts through dev/smoke-xvfb.sh with the same checks, exact failure exit codes (including exit 1 for render_gate_melee and render_gate_strike client failures), CLI validation tests in dev/smoke-lib-test.sh, and zero orphaned processes on exit, failure, or INT/TERM
---

# task/smoke-part-isolation

## Purpose
Wire ephemeral server ports (`--port 0`), per-part `$HAS_OUT`/`XDG_STATE_HOME`/key/log isolation, and `dev/smoke-xvfb.sh` into `dev/smoke-resume.sh` and `mise-tasks/smoke` (preserving all 10 sequential parts, exact failure exit codes, and zero-orphan signal teardown). Second vertical step of `slice/s-parallel-smoke-runs` (depends on `U-AUGHHFAHSAW4XF5H`).

## Scope
In:
- `dev/smoke-resume.sh`: per-run `$HAS_OUT` isolation (`SMOKE_RESUME_DIR` / `mktemp -d`), isolated `XDG_STATE_HOME`, ephemeral `--port 0`, `dev/smoke-xvfb.sh`, and signal-deferred launch/cleanup.
- `mise-tasks/smoke`: sequential execution of all 10 existing parts using `--port 0`, `dev/smoke-xvfb.sh`, per-part isolated `XDG_STATE_HOME`/keys/logs under `$HAS_OUT`, exact original failure exit codes (including exit `1` for `render_gate_melee`/`render_gate_strike` client failures), and signal-deferred cleanup.
- `dev/smoke-lib-test.sh`: add section 6 validating `mise-tasks/smoke` CLI option/argument errors (exit `2`, no side effects).
Out: Changes to `dev/smoke-lib.sh`, `dev/smoke-xvfb.sh`, or `mise-tasks/check/static` already landed by `U-AUGHHFAHSAW4XF5H`; parallel scheduler (`U-CGFXSYZ5GKIPSL2W`); any `.pmr`, `.c`, `.json`, or `.work/` edits.

## Context & constraints
- Third vertical child of `U-JG4XRI7AJ2KUDN3A` (`slice/s-parallel-smoke-runs`), waits for siblings `U-AUGHHFAHSAW4XF5H` (`task/smoke-lib`) and `U-ZBK3WLDPWWG4YTPH` (`task/smoke-xvfb-wrapper`) to merge onto `main`.
- Reference implementation already verified by `astra` with 0 findings on branch `smoke-isolation-and-xvfb` (`0d7e3c5b`).


## Next
Wait for siblings `U-AUGHHFAHSAW4XF5H` (`task/smoke-lib`) and `U-ZBK3WLDPWWG4YTPH` (`task/smoke-xvfb-wrapper`) to merge onto `main`, then branch and wire per-part isolation and `dev/smoke-xvfb.sh` into `dev/smoke-resume.sh` and `mise-tasks/smoke`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
