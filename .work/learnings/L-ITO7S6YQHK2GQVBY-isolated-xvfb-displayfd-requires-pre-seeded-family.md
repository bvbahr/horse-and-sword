---
date: 2026-12-29
read_if:
  - starting Xvfb with -displayfd, writing Xauthority files, or tearing down smoke-resume process groups
refs:
  - dev/smoke_run.py#_start_xvfb
  - dev/smoke_run.py#_teardown_pgid
  - dev/smoke-resume.sh
---

# L-ITO7S6YQHK2GQVBY Isolated Xvfb displayfd requires pre-seeded FamilyWild auth, -noreset, and SIGCONT-first teardown

## Observation
`Xvfb -auth` defers loading authorization entries until the first client connects, so pointing it at an empty file leaves an unauthorized startup window; pre-seeding a private `0o600` `FamilyWild` (`0xFFFF`) `MIT-MAGIC-COOKIE-1` file before launch closes that window without passing cookies on argv or running `xauth`. `Xvfb -displayfd` allocates `/tmp/.X11-unix/X<display>` directly without creating `/tmp/.X<display>-lock`, and without `-noreset` the server resets between sequential X11 clients. Separately, `dev/smoke-resume.sh` sends `SIGSTOP` to `server1`, so tearing down smoke process groups must deliver `SIGCONT` before `SIGTERM` and `SIGKILL` to prevent stopped processes from ignoring termination.

## Why it matters
Any future isolated-display runner or smoke-test teardown must keep pre-seeded private `FamilyWild` auth, `-noreset`, lockless socket cleanup expectations, and `SIGCONT`-first process-group signaling so parallel smoke runs neither leak cookies nor stall on stopped servers. Revisit only if Xorg changes `Xvfb -auth`/`-displayfd` behavior or `dev/smoke-resume.sh` stops pausing servers with `SIGSTOP`.
