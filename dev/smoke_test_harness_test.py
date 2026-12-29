#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""In-process tests for dev/smoke_test_harness.py (D-RQ22FRPXTSJNXIVN).

Every test runs strictly under this unittest worker's single subreaper without
spawning nested subreaper children.
"""

from __future__ import annotations

from contextlib import ExitStack
import ctypes
import errno
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

_REPO_ROOT = str(Path(__file__).resolve().parent.parent)
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from dev import smoke_test_harness  # noqa: E402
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

_SYS_PIDFD_OPEN = 434

_PIDFD_SEND_SIGNAL_SNIPPET = """
def pidfd_send_signal(fd, sig):
    if hasattr(signal, "pidfd_send_signal"):
        signal.pidfd_send_signal(fd, sig)
        return
    libc = ctypes.CDLL(None, use_errno=True)
    if hasattr(libc, "pidfd_send_signal"):
        libc.pidfd_send_signal.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint]
        libc.pidfd_send_signal.restype = ctypes.c_int
        ctypes.set_errno(0)
        rc = libc.pidfd_send_signal(fd, sig, None, 0)
    else:
        libc.syscall.argtypes = [ctypes.c_long, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint]
        libc.syscall.restype = ctypes.c_long
        ctypes.set_errno(0)
        rc = libc.syscall(424, fd, sig, None, 0)
    if rc != 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), "pidfd_send_signal")
"""


def _pidfd_open(pid: int) -> int:
    if hasattr(os, "pidfd_open"):
        return os.pidfd_open(pid, 0)
    libc = ctypes.CDLL(None, use_errno=True)
    if hasattr(libc, "pidfd_open"):
        libc.pidfd_open.argtypes = [ctypes.c_int, ctypes.c_uint]
        libc.pidfd_open.restype = ctypes.c_int
        ctypes.set_errno(0)
        fd = int(libc.pidfd_open(pid, 0))
    else:
        libc.syscall.argtypes = [ctypes.c_long, ctypes.c_int, ctypes.c_uint]
        libc.syscall.restype = ctypes.c_long
        ctypes.set_errno(0)
        fd = int(libc.syscall(_SYS_PIDFD_OPEN, pid, 0))
    if fd < 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), "pidfd_open")
    return fd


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

            with self.subTest(case="exited_after_ready_before_signal"):
                ready_exit_f = os.path.join(td, "ready-then-exit")
                ready_exit_code = WAIT_STOPPED_SNIPPET + textwrap.dedent("""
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
                    tmp = sys.argv[1] + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as rf:
                        rf.write(f"{gc.pid}\\n")
                    os.replace(tmp, sys.argv[1])
                    os._exit(0)
                """)
                real_popen = subprocess.Popen
                real_path = smoke_test_harness.Path
                seen_proc: list[subprocess.Popen[bytes]] = []

                def _capture_popen(*args: object, **kwargs: object) -> subprocess.Popen[bytes]:
                    proc = real_popen(*args, **kwargs)  # type: ignore[call-overload]
                    seen_proc.append(proc)
                    return proc

                class _WaitExitOnReadyPath:
                    def __init__(self, target: str) -> None:
                        self._path = real_path(target)
                        self._target = target

                    def exists(self) -> bool:
                        if not self._path.exists():
                            return False
                        if self._target == ready_exit_f and seen_proc and seen_proc[0].returncode is None:
                            cpid = seen_proc[0].pid
                            dl = smoke_test_harness.time.monotonic() + 5.0
                            while smoke_test_harness.time.monotonic() < dl:
                                with open(f"/proc/{cpid}/stat", "rb") as sf:
                                    raw = sf.read()
                                cols = raw[raw.rfind(b")") + 2 :].split() if b")" in raw else []
                                if cols and cols[0] == b"Z":
                                    break
                                smoke_test_harness.time.sleep(0.005)
                            else:
                                raise AssertionError(f"pid {cpid} never entered state Z")
                        return True

                with (
                    mock.patch.object(subprocess, "Popen", side_effect=_capture_popen),
                    mock.patch.object(smoke_test_harness, "Path", _WaitExitOnReadyPath),
                    self.assertRaises(AssertionError) as after_ready_ctx,
                ):
                    run_cli(
                        [sys.executable, "-B", "-c", ready_exit_code, ready_exit_f],
                        env=self._env(),
                        timeout_s=5.0,
                        signal_on_ready=(ready_exit_f, signal.SIGTERM),
                        ready_timeout_s=5.0,
                    )
                gc_pid = int(Path(ready_exit_f).read_text(encoding="utf-8").strip())
                self.assertIn("exited with 0 after ready_path", str(after_ready_ctx.exception))
                self.assertIn(f"leaked_pids=[{gc_pid}]", str(after_ready_ctx.exception))
                self._assert_echild()

            with self.subTest(case="process_lookup_error_on_ready_signal"):
                ready_esrch_f = os.path.join(td, "ready-esrch")
                ready_esrch_code = WAIT_STOPPED_SNIPPET + textwrap.dedent("""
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
                    tmp = sys.argv[1] + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as rf:
                        rf.write(f"{gc.pid}\\n")
                    os.replace(tmp, sys.argv[1])
                    time.sleep(60)
                """)
                real_kill = smoke_test_harness.os.kill
                raised_once = False

                def _fail_term_once(pid: int, sig: int) -> None:
                    nonlocal raised_once
                    if sig == signal.SIGTERM and not raised_once:
                        raised_once = True
                        raise ProcessLookupError(errno.ESRCH, "No such process")
                    real_kill(pid, sig)

                with (
                    mock.patch.object(smoke_test_harness.os, "kill", side_effect=_fail_term_once),
                    self.assertRaises(AssertionError) as esrch_ctx,
                ):
                    run_cli(
                        [sys.executable, "-B", "-c", ready_esrch_code, ready_esrch_f],
                        env=self._env(),
                        timeout_s=5.0,
                        signal_on_ready=(ready_esrch_f, signal.SIGTERM),
                        ready_timeout_s=5.0,
                    )
                gc_pid = int(Path(ready_esrch_f).read_text(encoding="utf-8").strip())
                self.assertTrue(raised_once)
                self.assertIn("disappeared after ready_path", str(esrch_ctx.exception))
                self.assertIn(f"leaked_pids=[{gc_pid}]", str(esrch_ctx.exception))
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
        child_code = WAIT_STOPPED_SNIPPET + _PIDFD_SEND_SIGNAL_SNIPPET + textwrap.dedent("""
            import ctypes, os, signal, subprocess, sys, time
            if signal.getsignal(signal.SIGTERM) != signal.SIG_DFL:
                raise SystemExit("child did not inherit SIGTERM=SIG_DFL")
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
            worker_pidfd = int(sys.argv[2])
            try:
                pidfd_send_signal(worker_pidfd, signal.SIGTERM)
            finally:
                os.close(worker_pidfd)
            time.sleep(60)
        """)

        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            ready_f = os.path.join(td, "child-ready")
            second_ran = False
            inner_td_path: list[str] = []
            opened_pidfd: list[int] = []
            unexpected_res: list[CliResult] = []
            env = self._env()

            class _First(unittest.TestCase):
                __module__ = "_inproc_sigterm_suite"

                def test_stops_on_sigterm(self) -> None:
                    with ExitStack() as stack:
                        inner_td = stack.enter_context(tempfile.TemporaryDirectory(prefix=TEMP_PREFIX))
                        inner_td_path.append(inner_td)
                        with defer_termination():
                            worker_pidfd = _pidfd_open(os.getpid())
                            stack.callback(os.close, worker_pidfd)
                            opened_pidfd.append(worker_pidfd)
                        res = run_cli(
                            [sys.executable, "-B", "-c", child_code, ready_f, str(worker_pidfd)],
                            env=env,
                            timeout_s=15.0,
                            pass_fds=(worker_pidfd,),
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
            self.assertEqual(len(opened_pidfd), 1)
            with self.assertRaises(OSError) as fd_ctx:
                os.fstat(opened_pidfd[0])
            self.assertEqual(fd_ctx.exception.errno, errno.EBADF)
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
