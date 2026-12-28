---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - '`mise run smoke` makes every run it makes now, in under 90 s on gpc21, with the same exit code when any part fails'
  - Every server started by mise run smoke binds an ephemeral port (--port 0) and isolates XDG_STATE_HOME, key files, and temporary outputs per part under $HAS_OUT so concurrent worktrees and parallel parts never collide
  - Every parallel part preserves its diagnostic output, fails the run on any part failure (propagating nonzero exit), and cleans up every child process group (including Xvfb and server processes) on exit or failure
---

# slice/s-parallel-smoke-runs

## Purpose
Run the independent parts of `mise run smoke` in parallel with ephemeral server ports (`--port 0`), race-free Xvfb display allocation, per-part state isolation, and strict process-group cleanup so smoke completes in under 90 s on `gpc21` and concurrent worktrees never collide. Support work unblocking `U-4MLO2YODSWDTYEVM` (`slice/s-m2-gates`) and every remaining M2 slice integration gate.

## Scope
In:
- `dev/smoke_run.py` and `dev/smoke_run_test.py` (Python 3.13 stdlib, wired into `mise-tasks/check/static` per `D-I6WPQ446W2MWBGAS`), plus `mise-tasks/smoke` and `dev/smoke-resume.sh` (shellcheck-clean, REUSE-compliant).
- Bounded parallel execution of every smoke run currently executed by `mise-tasks/smoke` (including `dev/smoke-resume.sh`), preserving every check (`blows struck`, `ruled >= 1`, server liveness before shutdown, exit-code propagation, coherent per-part output).
- Ephemeral ports (`--port 0`) for both the strike server and join server (replacing hardcoded `17776`/`17777`), race-free `Xvfb -displayfd` display selection with stdin-only `xauth`, per-part `XDG_STATE_HOME`/key/log directories under `$HAS_OUT`, and guaranteed process-group cleanup (`L-MCCIIAU4EPSR6N54`) on normal exit, part failure, or `INT`/`TERM`.
Out: Any `.pmr`, `.c`, `.json`, or `.work/` file changes; removing or weakening any existing smoke scenario or assertion; third-party Python packages.

## Context & constraints
- Support work unblocking `U-4MLO2YODSWDTYEVM` (`slice/s-m2-gates`) and all remaining M2 post-merge gates (current sequential `mise run smoke` took 214.29 s on `9eaa0ee` and hardcodes ports `17776`/`17777`).
- Must honor `L-MCCIIAU4EPSR6N54` (killing a client under `xvfb-run` orphans Xvfb unless the process group is cleaned up), `L-GDSGKC43TNDNTCXZ` (stderr readiness lines), `L-4PD26NVFJFFLTTBW`, `L-PQYCQFSJKAEN6MVE`, and `$HAS_BUILD`/`$HAS_OUT` build-output containment.
- Must remain `shellcheck` clean, `reuse lint` clean, and portable to GitHub Actions Ubuntu CI runners as well as `gpc21`.

### Origin
Promoted from backlog: B-QSCQIX5LHZMABM4G Run the parts of smoke at the same time

### Why
`mise run smoke` takes about 260 s, since its runs follow each other. On gpc21 under load 50 the same runs in seven parts, four at a time, each took under a minute (2026-12-22). Each part needs a display number and a port of its own: xvfb-run fails when it reuses a display that has not closed yet.

### Done-when
- `mise run smoke` makes every run it makes now, in under 90 s on gpc21, with the same exit code when any part fails

### Notes
- The run `render_gate_look` fails when it is squeezed: six at the same time lost scripted orders in 12 of 12 runs of 96381f2 and 5 of 12 of ca01bb9 (`OrdersLost`), and none when run alone. A script goes by the wall clock and a march is aimed from the camera as it stands in that frame (`controls::Script.at`), so frames of half a second aim it at the sky. Step a script by at most its next ask, or run this part by itself.
- A unit test too: test_a_watching_player_takes_no_soldier_and_can_give_one_up hit its 10 s limit once at a host load of about 80 and passed alone in 7.9 s (2026-12-23).
- Seen again 2026-12-23 at load 50: test_a_fallen_avatar_takes_over_the_same_soldier_every_run, test_a_watching_player_takes_no_soldier_and_can_give_one_up and test_a_player_who_flies_after_a_fall_takes_a_soldier_only_by_asking hit 10 s each; alone 1.2, 2.7 and 2.6 s. Run check apart from the smoke parts.
- 2026-12-23: the last part of smoke also fails now and then on GitHub's runner, where the parts run one at a time: OrdersLost(not_given = 1), one order asked for off the field, in 2 of that day's 10 runs of main that ended (51408767295, 51427159034), both on commits that touch records only.
- 2026-12-23: smoke's battle parts end with HostSilent above a load of about 90 on gpc21, main and branch alike (render_gate_follow by turns: both failed 2 of 2 at load 95 to 134 and both passed at 70 to 80).
- 2026-12-24: a whole run ended with HostSilent at load 69 to 83, another passed at 33 to 68.
- 2026-12-24: HostSilent again on 3121780 at a load of about 50; the runner drew a frame in 2 to 4.7 s.
- 2026-12-24: a client whose own frame stalls no longer ends with HostSilent (U-GNLDTZE3QVLD75D2), so the parts that ended so under load should pass now; a part that still does means a host that said nothing.
- 2026-12-25: at a load of about 40 the strike run ended with "the host ruled on none of the held strikes", drawn at 1920x1080 at 0.65 s a frame; main and branch alike side by side (51 and 52 frames, then 22 and 18, no blow struck), and both strike three times and are ruled on at 320x180. It draws the small window since.
- 2026-12-26: two worktrees that run smoke at the same time share the ports 17776 and 17777, so the second one's server does not start and its client joins the other's ("bind: Address already in use", then "the host's content is not the content this client holds"). Where the two hold the same content nothing is said, and the client is tested against the other worktree's host. Ports of the checkout's own would mend it.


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
