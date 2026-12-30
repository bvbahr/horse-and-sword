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
- `dev/smoke_xvfb_test.py` still takes for granted that its display's socket file is there. An Xvfb that ends can delete the file of one just started on the same number (434 of 1719 in a probe that forced it); `X11_SOCKET_SNIPPET` in dev/smoke_test_harness.py is how dev/smoke_run_test.py lives with it.
- One batch of smoke suites at a load of about 90 had 10 failed runs, most at fixed time limits; in two of them a part exited 1 for a reason nobody traced.
- test_timeout_maps_to_124_for_command_and_xvfb_startup gives a new Python process 1.2 s to start and write two files. At a load of 120 (2026-12-30) it was ended before it had, and the check failed. Wait for the child's file before the time runs, or give it more.
