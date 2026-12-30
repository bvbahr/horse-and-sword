---
date: 2026-12-29
read_if:
  - writing or modifying in-process Python subreaper unittest harnesses or SIGTERM unwinding tests
refs:
  - dev/smoke_test_harness.py#TestTerminated
  - dev/smoke_test_harness.py#run_cli
  - dev/smoke_test_harness_test.py#SmokeTestHarnessTests
---

# L-NTWPPCWVMWA5EU24 In-process Python subreaper unittest termination needs KeyboardInterrupt unwinding, deferred setup, and pidfd fallback

## Observation
`unittest._Outcome.testPartExecutor` catches every `BaseException` except `KeyboardInterrupt` as a test error and continues running subsequent tests, so an in-process `SIGTERM` unwinding exception must subclass `KeyboardInterrupt`. Leaving `subprocess.Popen`, signal-handler installation, or `atexit.unregister` outside `defer_termination()` opens a window where `SIGTERM` leaks an unbound `Popen` (`ResourceWarning`) or bypasses exit draining. Driving an inner `unittest.TestSuite` in-process from a module with `setUpModule`/`tearDownModule` re-enters the outer module fixtures unless inner `TestCase` subclasses set a synthetic `__module__` absent from `sys.modules`. In addition, `mise`'s `python-build-standalone` 3.13.11 omits `os.pidfd_open` and `signal.pidfd_send_signal`, requiring a `libc`/Linux-syscall fallback to target the worker without `getppid()` misdelivery races.

## Why it matters
In-process `PR_SET_CHILD_SUBREAPER` test suites stay race-free, leak-free under `-W error::ResourceWarning` and `PYTHONOPTIMIZE=1`, and avoid nested subreaper supervisors. Revisit only if `python-build-standalone` ships native `pidfd` bindings or Python changes `unittest` exception handling.
