---
created: 2026-12-29
---

# B-6VX7SUBR4IPCL473 Tighten smoke CLI test probes for Xvfb environment cookie leaks

## Why
During `astra` Round 1 review of `task/smoke-xvfb-cli` (`aa80b640`, Low finding at `dev/smoke_xvfb_test.py:119`), the X11 cookie-leak probe verified Xvfb's argv and the child's argv/environ, but did not inspect `/proc/<xvfb_pid>/environ`. A regression passing the cookie exclusively through Xvfb's environment would escape detection.

## Done-when
- `dev/smoke_xvfb_test.py` reads `/proc/<xvfb_pid>/environ` and checks both raw and hexadecimal cookie representations across inspected argv and environment buffers.

## Notes
Low finding harvested from `U-AUGHHFAHSAW4XF5H` (`task/smoke-xvfb-cli`, `astra` Round 1 `APPROVE — 0H/0M/1L`). Group any future low-severity smoke CLI test-probe nits here.
- Also from U-45NQSILCKV2TSKPY (a748e91b, astra Verification Pass 1 Low): dev/smoke_run.py treats explicit JSON null for server_fail_exit_code/fail_exit_code as omission rather than rejecting it.
- Observed once during pre-commit (2026-12-29): dev/smoke_run_test.py::test_early_and_spawn_window_signals_cleanup_all_descendants (target=smoke-resume, SIGINT, delay_s=0.03) exited 2 with 'smoke-resume.sh: interrupt trap: line 2: unexpected EOF while looking for matching )', then passed on retry; worth auditing bash trap quoting/interrupt timing.
