#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""In-process tests for dev/smoke_test_harness.py (D-RQ22FRPXTSJNXIVN).

Every test runs strictly under this unittest worker's single subreaper without
spawning nested subreaper children.
"""

from __future__ import annotations

import ctypes
import os
from pathlib import Path
import signal
import sys
import tempfile
import textwrap
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parent.parent)
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from dev.smoke_test_harness import (  # noqa: E402
    CliResult,
    FIND_XVFB_SNIPPET,
    REPO_ROOT,
    TEMP_PREFIX,
    TestTerminated,
    WAIT_STOPPED_SNIPPET,
    XLIB_OPEN_SNIPPET,
    assert_socket_gone_or_replaced,
    create_trap_ps_dir,
    defer_termination,
    leaked_xvfb_dirs,
    load_xlib,
    run_cli,
    set_up_subreaper_module,
    tear_down_subreaper_module,
)

setUpModule = set_up_subreaper_module
tearDownModule = tear_down_subreaper_module


@unittest.skipUnless(sys.platform == "linux", "smoke tests require Linux PR_SET_CHILD_SUBREAPER")
class SmokeTestHarnessTests(unittest.TestCase):
    def _env(self, extra: dict[str, str] | None = None) -> dict[str, str]:
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if extra:
            env.update(extra)
        return env

    def _assert_echild(self) -> None:
        with self.assertRaises(ChildProcessError):
            os.waitpid(-1, os.WNOHANG)

    def test_detects_and_reaps_detached_sigstop_grandchild(self) -> None:
        child_code = WAIT_STOPPED_SNIPPET + textwrap.dedent("""
            import os, signal, subprocess, sys, time
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", "import time; time.sleep(60)"],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            os.kill(gc.pid, signal.SIGSTOP)
            wait_until_stopped(gc.pid)
            sys.stdout.write(f"{gc.pid}\\n")
            sys.stdout.flush()
            os._exit(0)
        """)
        res = run_cli([sys.executable, "-B", "-c", child_code], env=self._env(), timeout_s=10.0)
        self.assertEqual((res.returncode, res.timed_out), (0, False), res)
        gc_pid = int(res.stdout.strip())
        self.assertEqual(res.leaked_pids, [gc_pid], res)
        self._assert_echild()

    def test_ready_timeout_cleans_up_to_echild(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            never_ready = os.path.join(td, "never-ready")
            with self.assertRaises(AssertionError) as ctx:
                run_cli(
                    [sys.executable, "-B", "-c", "import time; time.sleep(60)"],
                    env=self._env(),
                    timeout_s=5.0,
                    signal_on_ready=(never_ready, signal.SIGTERM),
                    ready_timeout_s=0.1,
                )
            self.assertIn("did not appear", str(ctx.exception))
            self._assert_echild()

            with self.subTest(case="early_exit_before_ready"):
                with self.assertRaises(AssertionError) as exit_ctx:
                    run_cli(
                        [sys.executable, "-B", "-c", "import sys; sys.exit(7)"],
                        env=self._env(),
                        timeout_s=5.0,
                        signal_on_ready=(never_ready, signal.SIGTERM),
                        ready_timeout_s=2.0,
                    )
                self.assertIn("exited with 7", str(exit_ctx.exception))
                self._assert_echild()

            with self.subTest(case="signal_on_ready_delivers_sigterm"):
                ready_f = os.path.join(td, "ready-term")
                ready_code = textwrap.dedent("""
                    import os, sys, time
                    tmp = sys.argv[1] + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as rf:
                        rf.write("ok\\n")
                    os.replace(tmp, sys.argv[1])
                    time.sleep(60)
                """)
                res = run_cli(
                    [sys.executable, "-B", "-c", ready_code, ready_f],
                    env=self._env(),
                    timeout_s=5.0,
                    signal_on_ready=(ready_f, signal.SIGTERM),
                    ready_timeout_s=5.0,
                )
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (-signal.SIGTERM, False, []), res)
                self._assert_echild()

            with self.subTest(case="timeout_escalates_to_sigkill"):
                ign_ready = os.path.join(td, "ready-ign")
                ign_code = textwrap.dedent("""
                    import os, signal, sys, time
                    signal.signal(signal.SIGTERM, signal.SIG_IGN)
                    tmp = sys.argv[1] + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as rf:
                        rf.write("ok\\n")
                    os.replace(tmp, sys.argv[1])
                    time.sleep(60)
                """)
                res = run_cli(
                    [sys.executable, "-B", "-c", ign_code, ign_ready],
                    env=self._env(),
                    timeout_s=0.1,
                    signal_on_ready=(ign_ready, signal.SIGTERM),
                    ready_timeout_s=5.0,
                )
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (-signal.SIGKILL, True, []), res)
                self._assert_echild()

    def test_defer_termination_reentrant_and_reraise_false(self) -> None:
        ran_after_inner = False
        with self.assertRaises(TestTerminated) as term_ctx:
            with defer_termination():
                with defer_termination():
                    os.kill(os.getpid(), signal.SIGTERM)
                ran_after_inner = True
        self.assertTrue(ran_after_inner)
        self.assertIsInstance(term_ctx.exception, KeyboardInterrupt)
        self.assertEqual(term_ctx.exception.signum, signal.SIGTERM)

        ran_after_int = False
        with self.assertRaises(KeyboardInterrupt) as int_ctx:
            with defer_termination():
                os.kill(os.getpid(), signal.SIGINT)
                ran_after_int = True
        self.assertTrue(ran_after_int)
        self.assertNotIsInstance(int_ctx.exception, TestTerminated)

        ran_after_absorbed = False
        with defer_termination(reraise=False):
            os.kill(os.getpid(), signal.SIGTERM)
            ran_after_absorbed = True
        self.assertTrue(ran_after_absorbed)

        with self.assertRaises(TestTerminated) as post_ctx:
            os.kill(os.getpid(), signal.SIGTERM)
        self.assertIsInstance(post_ctx.exception, KeyboardInterrupt)
        self.assertEqual(post_ctx.exception.signum, signal.SIGTERM)

    def test_sigterm_aborts_unittest_suite_in_process_and_drains_sigstop_grandchild(self) -> None:
        child_code = WAIT_STOPPED_SNIPPET + textwrap.dedent("""
            import os, signal, subprocess, sys, time
            assert signal.getsignal(signal.SIGTERM) == signal.SIG_DFL, "child did not inherit SIGTERM=SIG_DFL"
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", "import time; time.sleep(60)"],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            os.kill(gc.pid, signal.SIGSTOP)
            wait_until_stopped(gc.pid)
            tmp = sys.argv[1] + ".tmp"
            with open(tmp, "w", encoding="utf-8") as rf:
                rf.write(f"{os.getpid()} {gc.pid}\\n")
            os.replace(tmp, sys.argv[1])
            os.kill(os.getppid(), signal.SIGTERM)
            time.sleep(60)
        """)

        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            ready_f = os.path.join(td, "child-ready")
            second_ran = False
            inner_td_path: list[str] = []
            unexpected_res: list[CliResult] = []
            env = self._env()

            class _First(unittest.TestCase):
                __module__ = "_inproc_sigterm_suite"

                def test_stops_on_sigterm(self) -> None:
                    with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as inner_td:
                        inner_td_path.append(inner_td)
                        res = run_cli(
                            [sys.executable, "-B", "-c", child_code, ready_f],
                            env=env,
                            timeout_s=15.0,
                        )
                        unexpected_res.append(res)

            class _Second(unittest.TestCase):
                __module__ = "_inproc_sigterm_suite"

                def test_must_not_run(self) -> None:
                    nonlocal second_ran
                    second_ran = True

            suite = unittest.TestSuite([
                _First("test_stops_on_sigterm"),
                _Second("test_must_not_run"),
            ])
            result = unittest.TestResult()
            try:
                suite.run(result)
            except TestTerminated as exc:
                term_exc = exc
            else:
                self.fail(
                    f"TestTerminated not raised; unexpected_res={unexpected_res!r}, "
                    f"errors={result.errors!r}, failures={result.failures!r}"
                )
            self.assertIsInstance(term_exc, KeyboardInterrupt)
            self.assertEqual(term_exc.signum, signal.SIGTERM)
            self.assertFalse(second_ran)
            self.assertEqual(result.testsRun, 1)
            self.assertEqual(result.errors, [])
            self.assertEqual(result.failures, [])
            self.assertEqual(len(inner_td_path), 1)
            self.assertFalse(os.path.exists(inner_td_path[0]))
            self.assertEqual(len(Path(ready_f).read_text(encoding="utf-8").split()), 2)
            self._assert_echild()

        with self.subTest(case="deferred_cleanup_completes_before_suite_abort"):
            cleanup_completed = False
            second_ran_deferred = False

            class _FirstDeferred(unittest.TestCase):
                __module__ = "_inproc_sigterm_suite"

                def test_deferred_cleanup_then_abort(self) -> None:
                    nonlocal cleanup_completed
                    with defer_termination():
                        os.kill(os.getpid(), signal.SIGTERM)
                        cleanup_completed = True

            class _SecondDeferred(unittest.TestCase):
                __module__ = "_inproc_sigterm_suite"

                def test_must_not_run(self) -> None:
                    nonlocal second_ran_deferred
                    second_ran_deferred = True

            deferred_suite = unittest.TestSuite([
                _FirstDeferred("test_deferred_cleanup_then_abort"),
                _SecondDeferred("test_must_not_run"),
            ])
            deferred_result = unittest.TestResult()
            with self.assertRaises(TestTerminated) as deferred_ctx:
                deferred_suite.run(deferred_result)
            self.assertIsInstance(deferred_ctx.exception, KeyboardInterrupt)
            self.assertEqual(deferred_ctx.exception.signum, signal.SIGTERM)
            self.assertTrue(cleanup_completed)
            self.assertFalse(second_ran_deferred)
            self.assertEqual(deferred_result.testsRun, 1)
            self.assertEqual(deferred_result.errors, [])
            self.assertEqual(deferred_result.failures, [])

    def test_trap_ps_xlib_and_socket_helpers(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            trap_bin = create_trap_ps_dir(td)
            env = self._env({"PATH": f"{trap_bin}:{os.environ.get('PATH', '')}"})
            res = run_cli(["ps"], env=env, cwd=td, timeout_s=5.0)
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (99, False, []), res)
            self.assertIn("TRAP", res.stderr)

            cwd_res = run_cli(
                [sys.executable, "-B", "-c", "import os; print(os.getcwd())"],
                env=env,
                timeout_s=5.0,
            )
            self.assertEqual((cwd_res.returncode, cwd_res.timed_out, cwd_res.leaked_pids), (0, False, []), cwd_res)
            self.assertEqual(Path(cwd_res.stdout.strip()).resolve(), REPO_ROOT)

            x11 = load_xlib()
            self.assertEqual(x11.XOpenDisplay.argtypes, [ctypes.c_char_p])
            self.assertEqual(x11.XOpenDisplay.restype, ctypes.c_void_p)
            self.assertEqual(x11.XCloseDisplay.argtypes, [ctypes.c_void_p])
            self.assertEqual(x11.XCloseDisplay.restype, ctypes.c_int)

            missing_sock = os.path.join(td, "missing-sock")
            assert_socket_gone_or_replaced(missing_sock, 0, 0)

            sock_path = os.path.join(td, "X99")
            Path(sock_path).write_text("old", encoding="utf-8")
            old_st = os.lstat(sock_path)
            with self.assertRaises(AssertionError):
                assert_socket_gone_or_replaced(sock_path, old_st.st_dev, old_st.st_ino)

            replacement = os.path.join(td, "X99.new")
            Path(replacement).write_text("new", encoding="utf-8")
            os.replace(replacement, sock_path)
            new_st = os.lstat(sock_path)
            self.assertNotEqual((new_st.st_dev, new_st.st_ino), (old_st.st_dev, old_st.st_ino))
            assert_socket_gone_or_replaced(sock_path, old_st.st_dev, old_st.st_ino)

            xvfb_parent = os.path.join(td, "xvfb-parent")
            os.mkdir(xvfb_parent)
            for name in ("smoke-xvfb-b", "smoke-xvfb-a", "smoke-other", "unrelated"):
                os.mkdir(os.path.join(xvfb_parent, name))
            self.assertEqual(leaked_xvfb_dirs(xvfb_parent), ["smoke-xvfb-a", "smoke-xvfb-b"])

            for snippet in (FIND_XVFB_SNIPPET, WAIT_STOPPED_SNIPPET, XLIB_OPEN_SNIPPET):
                compile(snippet, "<snippet>", "exec")


if __name__ == "__main__":
    unittest.main()
