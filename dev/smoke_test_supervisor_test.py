#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""Unit and fault-injection tests for dev/smoke_test_supervisor.py.

Pure Python child processes (zero Xvfb dependency, zero `ps` invocations).
"""

from __future__ import annotations

import errno
import json
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

_REPO_ROOT = str(Path(__file__).resolve().parent.parent)
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

import dev.smoke_test_supervisor as sup  # noqa: E402
from dev.smoke_test_supervisor import (  # noqa: E402
    DEFAULT_EXEC_TIMEOUT_S,
    DEFAULT_OUTER_MARGIN_S,
    DEFAULT_READY_TIMEOUT_S,
    DEFAULT_SWEEP_GRACE_S,
    TIMEOUT_STAGE_EXEC,
    TIMEOUT_STAGE_READY,
    _check_watched_pids,
    _cleanup_prefixed_dirs,
    _snapshot_prefixed_dirs,
    compute_outer_timeout,
    make_trap_ps_bin,
    rmtree_nofollow,
    run_supervised,
)

_TEMP_PREFIX = "smoke-sup-test-"

_WAIT_READY_SNIPPET = """
def wait_ready(path, timeout_s=5.0):
    dl = time.monotonic() + timeout_s
    while time.monotonic() < dl:
        if os.path.isfile(path):
            try:
                with open(path, "rb") as rf:
                    if b"\\n" in rf.read():
                        return
            except OSError:
                pass
        time.sleep(0.01)
    raise AssertionError(f"ready file {path!r} never appeared")
"""

_WAIT_STOPPED_SNIPPET = """
def wait_until_stopped(pid, timeout_s=5.0):
    dl = time.monotonic() + timeout_s
    while time.monotonic() < dl:
        try:
            with open(f"/proc/{pid}/stat", "rb") as f:
                raw = f.read()
            rparen = raw.rfind(b")")
            cols = raw[rparen + 2 :].split() if rparen >= 0 else []
            if cols and cols[0] == b"T":
                return
        except OSError:
            pass
        time.sleep(0.01)
    raise AssertionError(f"pid {pid} never entered state T")
"""


def _assert_pid_dead(tc: unittest.TestCase, pid: int) -> None:
    try:
        os.kill(pid, 0)
    except (ProcessLookupError, PermissionError):
        return
    tc.fail(f"expected pid {pid} to be dead after supervisor sweep, but os.kill({pid}, 0) succeeded")


class BudgetAndRmtreeTests(unittest.TestCase):
    def test_compute_outer_timeout_additive_and_rejects_invalid_values(self) -> None:
        self.assertAlmostEqual(
            compute_outer_timeout(
                ready_timeout_s=2.5,
                exec_timeout_s=10.0,
                sweep_grace_s=1.5,
                outer_margin_s=3.0,
            ),
            17.0,
            places=9,
        )
        self.assertAlmostEqual(
            compute_outer_timeout(
                ready_timeout_s=0.0,
                exec_timeout_s=0.0,
                sweep_grace_s=0.0,
                outer_margin_s=0.0,
            ),
            0.0,
            places=9,
        )
        for bad in (-0.1, -1, float("nan"), float("inf"), float("-inf"), True, False, "1.0"):
            for param in ("ready_timeout_s", "exec_timeout_s", "sweep_grace_s", "outer_margin_s"):
                kwargs = {
                    "ready_timeout_s": 0.0,
                    "exec_timeout_s": 1.0,
                    "sweep_grace_s": 1.0,
                    "outer_margin_s": 1.0,
                }
                kwargs[param] = bad  # type: ignore[assignment]
                with self.subTest(param=param, bad=bad), self.assertRaises(ValueError):
                    compute_outer_timeout(**kwargs)  # type: ignore[arg-type]

        with self.assertRaises(ValueError):
            compute_outer_timeout(
                ready_timeout_s=1e308,
                exec_timeout_s=1e308,
                sweep_grace_s=0.0,
                outer_margin_s=0.0,
            )

    def test_run_supervised_input_validation_and_unencodable_paths(self) -> None:
        cmd = [sys.executable, "-B", "-c", "pass"]
        for bad_argv in ([], "", "echo hi", [123], [""], ["echo", "bad\x00arg"], ["echo", "\ud800"]):
            with self.subTest(bad_argv=bad_argv), self.assertRaises(ValueError):
                run_supervised(bad_argv)  # type: ignore[arg-type]

        with self.assertRaises(ValueError):
            run_supervised(cmd, stdin_text=123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            run_supervised(cmd, stdin_text="bad-\ud800")
        with self.assertRaises(ValueError):
            run_supervised(cmd, env={"BAD=KEY": "1"})
        with self.assertRaises(ValueError):
            run_supervised(cmd, env={"K": "val\x00ue"})
        with self.assertRaises(ValueError):
            run_supervised(cmd, env={"K": "\ud800"})
        with self.assertRaises(ValueError):
            run_supervised(cmd, env={"\ud800": "1"})

        # Lone-surrogate paths must be rejected upfront with ValueError.
        for bad_path in ("\ud800", "/tmp/\ud800", "/tmp/\udc80"):
            with self.subTest(bad_path=repr(bad_path)):
                with self.assertRaises(ValueError):
                    run_supervised(cmd, sweep_xvfb_parent=bad_path)
                with self.assertRaises(ValueError):
                    run_supervised(cmd, cwd=bad_path)
                with self.assertRaises(ValueError):
                    run_supervised(cmd, watch_pids_file=bad_path)
                with self.assertRaises(ValueError):
                    run_supervised(cmd, ready_file=bad_path, send_signal="SIGTERM")

        with self.assertRaises(ValueError):
            run_supervised(cmd, send_signal="SIGTERM", ready_file=None)
        with self.assertRaises(ValueError):
            run_supervised(cmd, send_signal=None, ready_file="/tmp/unused")
        with self.assertRaises(ValueError):
            run_supervised(cmd, send_signal="SIGTERM", ready_file="")

        for bad_sig in ("SIGUSR1", "SIGSTOP", "sigterm", "", "BOGUS", 15):
            with self.subTest(bad_sig=bad_sig), self.assertRaises(ValueError):
                run_supervised(cmd, send_signal=bad_sig, ready_file="/tmp/unused")  # type: ignore[arg-type]

        for bad_prefix in ("", ".", "..", "a/b", "bad\x00prefix", "bad\ud800", 123):
            with self.subTest(bad_prefix=bad_prefix), self.assertRaises(ValueError):
                run_supervised(cmd, xvfb_dir_prefix=bad_prefix)  # type: ignore[arg-type]

        with self.assertRaises(ValueError):
            run_supervised(cmd, sweep_xvfb_parent="")
        with self.assertRaises(ValueError):
            run_supervised(cmd, exec_timeout_s=-1.0)
        with self.assertRaises(ValueError):
            run_supervised(cmd, sweep_grace_s=float("nan"))
        with self.assertRaises(ValueError):
            run_supervised(cmd, outer_margin_s=float("inf"))

        # Direct teardown helpers must never raise on unencodable paths.
        snap_dirs, snap_err = _snapshot_prefixed_dirs("\ud800", "smoke-xvfb-")
        self.assertEqual(snap_dirs, [])
        self.assertIsNotNone(snap_err)
        self.assertIn("encodable", snap_err or "")

        clean_dirs, clean_err = _cleanup_prefixed_dirs("\ud800", "smoke-xvfb-")
        self.assertEqual(clean_dirs, [])
        self.assertIsNotNone(clean_err)
        self.assertIn("encodable", clean_err or "")

    def test_rmtree_nofollow_guards_root_dots_intermediate_symlinks_and_modes(self) -> None:
        for bad_path in (
            "",
            "/",
            "///",
            "/.",
            "/./.",
            "/tmp/..",
            "/tmp/a/..",
            ".",
            "./",
            "..",
            "../outside",
            "/tmp/bad\x00path",
            "/tmp/\ud800",
        ):
            with self.subTest(bad_path=repr(bad_path)), self.assertRaises(ValueError):
                rmtree_nofollow(bad_path)

        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            # Missing path is tolerated silently.
            rmtree_nofollow(os.path.join(td, "does-not-exist"))

            outside_dir = os.path.join(td, "outside-dir")
            os.mkdir(outside_dir, 0o700)
            outside_target = os.path.join(outside_dir, "target")
            os.mkdir(outside_target, 0o700)
            outside_sentinel = os.path.join(outside_target, "keep.txt")
            Path(outside_sentinel).write_text("intact-dir\n", encoding="utf-8")

            outside_file = os.path.join(td, "outside-file.txt")
            Path(outside_file).write_text("intact-file\n", encoding="utf-8")

            # Intermediate symlink MUST raise without deleting anything inside target!
            inter_link = os.path.join(td, "intermediate-link")
            os.symlink(outside_dir, inter_link)
            with self.assertRaises((OSError, ValueError)):
                rmtree_nofollow(os.path.join(inter_link, "target"))
            self.assertTrue(os.path.isdir(outside_target))
            self.assertEqual(Path(outside_sentinel).read_text(encoding="utf-8"), "intact-dir\n")

            with self.assertRaises(ValueError):
                rmtree_nofollow(os.path.join(inter_link, "."))
            self.assertEqual(Path(outside_sentinel).read_text(encoding="utf-8"), "intact-dir\n")

            # Nested symlinks + restricted directories inside target tree.
            target = os.path.join(td, "smoke-xvfb-tree")
            os.mkdir(target, 0o700)
            os.symlink(outside_dir, os.path.join(target, "link-to-dir"))
            os.symlink(outside_file, os.path.join(target, "link-to-file"))
            os.symlink(os.path.join(td, "nonexistent-target"), os.path.join(target, "dangling"))

            ro_sub = os.path.join(target, "ro-sub")
            os.mkdir(ro_sub, 0o700)
            locked_sub = os.path.join(ro_sub, "locked-000")
            os.mkdir(locked_sub, 0o700)
            locked_file = os.path.join(locked_sub, "secret")
            Path(locked_file).write_text("data\n", encoding="utf-8")
            os.chmod(locked_file, 0o400)
            os.chmod(locked_sub, 0o000)
            os.chmod(ro_sub, 0o500)
            os.chmod(target, 0o000)

            try:
                rmtree_nofollow(target)
            finally:
                if os.path.exists(target):
                    os.chmod(target, 0o700)
                if os.path.exists(ro_sub):
                    os.chmod(ro_sub, 0o700)
                if os.path.exists(locked_sub):
                    os.chmod(locked_sub, 0o700)

            self.assertFalse(os.path.lexists(target))
            self.assertEqual(Path(outside_sentinel).read_text(encoding="utf-8"), "intact-dir\n")
            self.assertEqual(Path(outside_file).read_text(encoding="utf-8"), "intact-file\n")

            # Top-level symlink (both with and without trailing slash) is unlinked without touching target.
            top_link = os.path.join(td, "top-link")
            os.symlink(outside_dir, top_link)
            rmtree_nofollow(top_link + "/")
            self.assertFalse(os.path.lexists(top_link))
            self.assertEqual(Path(outside_sentinel).read_text(encoding="utf-8"), "intact-dir\n")

            os.symlink(outside_file, top_link)
            rmtree_nofollow(top_link)
            self.assertFalse(os.path.lexists(top_link))
            self.assertEqual(Path(outside_file).read_text(encoding="utf-8"), "intact-file\n")

            # Top-level regular file is unlinked cleanly.
            plain_file = os.path.join(td, "plain.txt")
            Path(plain_file).write_text("bye\n", encoding="utf-8")
            rmtree_nofollow(plain_file)
            self.assertFalse(os.path.lexists(plain_file))


@unittest.skipUnless(sys.platform == "linux", "PR_SET_CHILD_SUBREAPER tests require Linux")
class SmokeTestSupervisorTests(unittest.TestCase):
    def setUp(self) -> None:
        self._trap_td = tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX)
        self._ps_marker = Path(self._trap_td.name) / "ps-invoked"
        self._trap_bin = make_trap_ps_bin(self._trap_td.name, marker_file=self._ps_marker)

    def tearDown(self) -> None:
        try:
            self.assertFalse(
                self._ps_marker.exists(),
                "trap `ps` was invoked during supervised test execution",
            )
        finally:
            self._trap_td.cleanup()

    def _env(self, extra: dict[str, str] | None = None) -> dict[str, str]:
        env = dict(os.environ)
        env["PATH"] = f"{self._trap_bin}:{env.get('PATH', '')}"
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if extra:
            env.update(extra)
        return env

    def test_trap_ps_fails_with_exit_99_when_invoked(self) -> None:
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            marker = Path(td) / "called"
            trap_bin = make_trap_ps_bin(td, marker_file=marker)
            env = dict(os.environ)
            env["PATH"] = f"{trap_bin}:{env.get('PATH', '')}"
            proc = subprocess.run(["ps"], env=env, capture_output=True, text=True, check=False)
            self.assertEqual(proc.returncode, 99)
            self.assertIn("TRAP: ps must not be invoked", proc.stderr)
            self.assertTrue(marker.is_file())

    def test_normal_nonzero_signal_exit_and_io_capture(self) -> None:
        probe = textwrap.dedent("""
            import json, os, sys
            data = sys.stdin.read()
            sys.stdout.write(json.dumps({
                "stdin": data,
                "cwd": os.getcwd(),
                "is_session_leader": os.getsid(0) == os.getpid(),
                "is_pgrp_leader": os.getpgrp() == os.getpid(),
            }))
            sys.stderr.write("err-line\\n")
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            res = run_supervised(
                [sys.executable, "-B", "-c", probe],
                env=self._env(),
                cwd=td,
                stdin_text="hello-supervisor\n",
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertIsNone(res["timed_out_stage"])
            self.assertEqual(res["stderr"], "err-line\n")
            payload = json.loads(res["stdout"])
            self.assertEqual(payload["stdin"], "hello-supervisor\n")
            self.assertEqual(os.path.realpath(payload["cwd"]), os.path.realpath(td))
            self.assertTrue(payload["is_session_leader"])
            self.assertTrue(payload["is_pgrp_leader"])
            self.assertEqual(res["leaked_before"], [])
            self.assertEqual(res["leaked_after"], [])
            self.assertIs(res["echild_before"], True)
            self.assertIs(res["echild_after"], True)
            self.assertIsNone(res["xvfb_dirs_before_error"])
            self.assertIsNone(res["xvfb_dirs_cleanup_error"])
            self.assertIsNone(res["watch_pids_error"])
            self.assertIsNone(res["proc_scan_error"])
            expected_outer = DEFAULT_EXEC_TIMEOUT_S + DEFAULT_SWEEP_GRACE_S + DEFAULT_OUTER_MARGIN_S
            self.assertAlmostEqual(res["outer_timeout_s"], expected_outer, places=9)

        res_nonzero = run_supervised(
            [sys.executable, "-B", "-c", "raise SystemExit(42)"],
            env=self._env(),
        )
        self.assertEqual(res_nonzero["exit_code"], 42, res_nonzero)
        self.assertIsNone(res_nonzero["timed_out_stage"])
        self.assertIs(res_nonzero["echild_after"], True)

        res_self_sig = run_supervised(
            [sys.executable, "-B", "-c", "import os, signal; os.kill(os.getpid(), signal.SIGUSR1)"],
            env=self._env(),
        )
        self.assertEqual(res_self_sig["exit_code"], 128 + int(signal.SIGUSR1), res_self_sig)
        self.assertIs(res_self_sig["echild_after"], True)

    def test_signal_delivery_after_ready_file_and_early_exit(self) -> None:
        handler_script = textwrap.dedent("""
            import os, signal, sys, time
            ready_f, sig_file = sys.argv[1:3]
            def _on_sig(signum, _frame):
                with open(sig_file, "w", encoding="utf-8") as sf:
                    sf.write(f"{signum}\\n")
                signal.signal(signum, signal.SIG_DFL)
                os.kill(os.getpid(), signum)
            for s in (signal.SIGINT, signal.SIGTERM):
                signal.signal(s, _on_sig)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            while True:
                time.sleep(1)
        """)
        for sig_name, signum in (
            ("SIGINT", signal.SIGINT),
            ("SIGTERM", signal.SIGTERM),
            ("SIGKILL", signal.SIGKILL),
        ):
            with self.subTest(signal=sig_name), tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
                ready_f = os.path.join(td, "ready")
                sig_file = os.path.join(td, "seen-sig")
                # Omit ready_timeout_s on SIGINT to verify DEFAULT_READY_TIMEOUT_S is applied.
                kwargs: dict[str, object] = {}
                if sig_name != "SIGINT":
                    kwargs["ready_timeout_s"] = 5.0
                res = run_supervised(
                    [sys.executable, "-B", "-c", handler_script, ready_f, sig_file],
                    env=self._env(),
                    ready_file=ready_f,
                    send_signal=sig_name,
                    exec_timeout_s=5.0,
                    **kwargs,  # type: ignore[arg-type]
                )
                self.assertIsNone(res["timed_out_stage"], res)
                self.assertEqual(res["exit_code"], 128 + int(signum), res)
                self.assertEqual(res["leaked_after"], [], res)
                self.assertIs(res["echild_after"], True)
                if sig_name == "SIGINT":
                    self.assertAlmostEqual(
                        res["outer_timeout_s"],
                        DEFAULT_READY_TIMEOUT_S + 5.0 + DEFAULT_SWEEP_GRACE_S + DEFAULT_OUTER_MARGIN_S,
                        places=9,
                    )
                if sig_name != "SIGKILL":
                    self.assertEqual(Path(sig_file).read_text(encoding="utf-8").strip(), str(int(signum)))

        # Child exiting before ready_file appears reports its real exit code (not a ready timeout).
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            never_ready = os.path.join(td, "never-ready")
            res = run_supervised(
                [sys.executable, "-B", "-c", "raise SystemExit(19)"],
                env=self._env(),
                ready_file=never_ready,
                ready_timeout_s=5.0,
                send_signal="SIGTERM",
                exec_timeout_s=5.0,
            )
            self.assertEqual(res["exit_code"], 19, res)
            self.assertIsNone(res["timed_out_stage"], res)
            self.assertIs(res["echild_after"], True)

    def test_inherited_sigchld_sig_ign_in_helper_and_target_preserves_reaping(self) -> None:
        # 1) Target inherits SIGCHLD=SIG_IGN via ignore_sigchld=True.
        script = textwrap.dedent("""
            import signal
            assert signal.getsignal(signal.SIGCHLD) == signal.SIG_IGN
            raise SystemExit(7)
        """)
        res = run_supervised(
            [sys.executable, "-B", "-c", script],
            env=self._env(),
            ignore_sigchld=True,
        )
        self.assertEqual(res["exit_code"], 7, res)
        self.assertEqual(res["leaked_before"], [], res)
        self.assertEqual(res["leaked_after"], [], res)
        self.assertIs(res["echild_after"], True)

        # 2) Supervisor helper itself genuinely inherits SIGCHLD=SIG_IGN across execve()
        #    and MUST reset SIGCHLD=SIG_DFL so exit codes and leaked grandchildren are reaped.
        gc_code = textwrap.dedent("""
            import signal, sys, time
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(sys.argv[1], "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            time.sleep(30)
        """)
        target_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            gc_code, gc_ready, watch_f = sys.argv[1:4]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, gc_ready],
                start_new_session=True,
            )
            wait_ready(gc_ready)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{gc.pid}\\n")
            raise SystemExit(42)
        """)
        wrapper_code = textwrap.dedent("""
            import json, os, signal, sys
            repo_root, target_code, gc_code, gc_ready, watch_f = sys.argv[1:6]
            sys.path.insert(0, repo_root)
            from dev.smoke_test_supervisor import run_supervised
            signal.signal(signal.SIGCHLD, signal.SIG_IGN)
            res = run_supervised(
                [sys.executable, "-B", "-c", target_code, gc_code, gc_ready, watch_f],
                env=dict(os.environ),
                sweep_grace_s=0.8,
                watch_pids_file=watch_f,
            )
            print(json.dumps(res))
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            gc_ready = os.path.join(td, "gc-ready")
            watch_f = os.path.join(td, "watch")
            proc = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-W",
                    "error::ResourceWarning",
                    "-c",
                    wrapper_code,
                    _REPO_ROOT,
                    target_code,
                    gc_code,
                    gc_ready,
                    watch_f,
                ],
                env=self._env(),
                capture_output=True,
                text=True,
                timeout=15.0,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, f"stdout={proc.stdout!r} stderr={proc.stderr!r}")
            self.assertEqual(proc.stderr, "")
            report = json.loads(proc.stdout)
            self.assertEqual(report["exit_code"], 42, report)
            self.assertTrue(report["leaked_before"], report)
            self.assertEqual(report["leaked_after"], [], report)
            self.assertIs(report["echild_after"], True)
            self.assertEqual(report["watched_alive_after"], [], report)
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

    def test_readiness_timeout_and_cumulative_additive_stage_budget(self) -> None:
        # Readiness timeout kills hung child cleanly and skips exec stage.
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            never_ready = os.path.join(td, "never-ready")
            res_ready = run_supervised(
                [sys.executable, "-B", "-c", "import time; time.sleep(30)"],
                env=self._env(),
                ready_file=never_ready,
                ready_timeout_s=0.35,
                send_signal="SIGTERM",
                exec_timeout_s=5.0,
                sweep_grace_s=1.0,
                outer_margin_s=2.0,
            )
            self.assertEqual(res_ready["timed_out_stage"], TIMEOUT_STAGE_READY, res_ready)
            self.assertEqual(res_ready["exit_code"], 128 + int(signal.SIGKILL), res_ready)
            self.assertGreaterEqual(res_ready["readiness_elapsed_s"], 0.3, res_ready)
            self.assertEqual(res_ready["exec_elapsed_s"], 0.0, res_ready)
            self.assertAlmostEqual(res_ready["outer_timeout_s"], 0.35 + 5.0 + 1.0 + 2.0, places=9)
            self.assertIs(res_ready["echild_after"], True)

        # Cumulative ready + exec + sweep exceeds max(ready, exec, sweep) + margin,
        # proving the outer timeout is strictly additive rather than max-based.
        gc_code = textwrap.dedent("""
            import signal, sys, time
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(sys.argv[1], "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            time.sleep(30)
        """)
        child_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, signal, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            t_start = time.monotonic()
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            gc_code, gc_ready_f, ready_f, watch_f = sys.argv[1:5]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, gc_ready_f],
                start_new_session=True,
            )
            wait_ready(gc_ready_f)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{os.getpid()} {gc.pid}\\n")
            rem = (t_start + 1.05) - time.monotonic()
            if rem > 0.0:
                time.sleep(rem)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            time.sleep(30)
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            gc_ready_f = os.path.join(td, "gc-ready")
            ready_f = os.path.join(td, "ready")
            watch_f = os.path.join(td, "watch")
            res = run_supervised(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    child_code,
                    gc_code,
                    gc_ready_f,
                    ready_f,
                    watch_f,
                ],
                env=self._env(),
                ready_file=ready_f,
                ready_timeout_s=2.0,
                send_signal="SIGTERM",
                exec_timeout_s=1.2,
                sweep_grace_s=2.0,
                outer_margin_s=0.8,
                watch_pids_file=watch_f,
            )
            self.assertAlmostEqual(res["outer_timeout_s"], 2.0 + 1.2 + 2.0 + 0.8, places=9)
            self.assertEqual(res["timed_out_stage"], TIMEOUT_STAGE_EXEC, res)
            self.assertGreaterEqual(res["readiness_elapsed_s"], 0.9, res)
            self.assertGreaterEqual(res["exec_elapsed_s"], 1.1, res)
            self.assertGreaterEqual(res["sweep_elapsed_s"], 0.85, res)
            total_stage_s = res["readiness_elapsed_s"] + res["exec_elapsed_s"] + res["sweep_elapsed_s"]
            self.assertGreater(total_stage_s, max(2.0, 1.2, 2.0) + 0.8, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["watched_alive_after"], [], res)
            for pid_tok in Path(watch_f).read_text(encoding="utf-8").split():
                _assert_pid_dead(self, int(pid_tok))

    def test_outer_timeout_emergency_cleanup_kills_session_child_and_detached_grandchildren(self) -> None:
        # Spawns a start_new_session=True child, a detached SIGTERM-ignoring grandchild,
        # and a double-forked orphan reparented directly to the subreaper helper, then
        # triggers a genuine outer subprocess.TimeoutExpired while all 3 are alive.
        gc_code = textwrap.dedent("""
            import signal, sys, time
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(sys.argv[1], "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            time.sleep(60)
        """)
        orphan_spawner_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            gc_code, orphan_ready, orphan_pid_file = sys.argv[1:4]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, orphan_ready],
                start_new_session=True,
            )
            wait_ready(orphan_ready)
            with open(orphan_pid_file, "w", encoding="utf-8") as pf:
                pf.write(f"{gc.pid}\\n")
        """)
        child_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, signal, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            gc_code, orphan_spawner, gc1_ready, orphan_ready, orphan_pid_f, watch_f = sys.argv[1:7]
            gc1 = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, gc1_ready],
                start_new_session=True,
            )
            wait_ready(gc1_ready)
            sp = subprocess.run(
                [sys.executable, "-B", "-c", orphan_spawner, gc_code, orphan_ready, orphan_pid_f],
                check=True,
            )
            assert sp.returncode == 0
            with open(orphan_pid_f, encoding="utf-8") as pf:
                gc2_pid = int(pf.read().strip())
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{os.getpid()} {gc1.pid} {gc2_pid}\\n")
            time.sleep(60)
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            gc1_ready = os.path.join(td, "gc1-ready")
            orphan_ready = os.path.join(td, "orphan-ready")
            orphan_pid_f = os.path.join(td, "orphan-pid")
            watch_f = os.path.join(td, "watch")
            with (
                mock.patch.object(sup, "compute_outer_timeout", return_value=1.5),
                self.assertRaises(subprocess.TimeoutExpired),
            ):
                run_supervised(
                    [
                        sys.executable,
                        "-B",
                        "-c",
                        child_code,
                        gc_code,
                        orphan_spawner_code,
                        gc1_ready,
                        orphan_ready,
                        orphan_pid_f,
                        watch_f,
                    ],
                    env=self._env(),
                    exec_timeout_s=30.0,
                    sweep_grace_s=2.0,
                )
            pids = [int(tok) for tok in Path(watch_f).read_text(encoding="utf-8").split()]
            self.assertEqual(len(pids), 3, f"expected 3 spawned pids in watch_f, got {pids}")
            for pid in pids:
                _assert_pid_dead(self, pid)

        # Verify a stale/recycled PID in state_file (mismatched starttime / unrelated parent)
        # is NEVER killed by _emergency_cleanup_helper!
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            unrelated = subprocess.Popen(
                [sys.executable, "-B", "-c", "import time; time.sleep(30)"],
                start_new_session=True,
            )
            helper = subprocess.Popen(
                [sys.executable, "-B", "-c", "import time; time.sleep(30)"],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                start_new_session=True,
            )
            try:
                state_f = os.path.join(td, "stale-state")
                # Bogus starttime (1) simulating PID reuse by an unrelated process.
                Path(state_f).write_text(f"{unrelated.pid} 1\n", encoding="utf-8")
                sup._emergency_cleanup_helper(helper, state_file=state_f)
                self.assertIsNotNone(helper.returncode)
                self.assertIsNone(unrelated.poll(), "unrelated process was killed via stale state_file PID!")
            finally:
                if unrelated.poll() is None:
                    unrelated.kill()
                    unrelated.wait(timeout=2.0)
                if helper.poll() is None:
                    helper.kill()
                    helper.wait(timeout=2.0)

    def test_reaps_detached_sigterm_ignoring_and_sigstop_grandchildren(self) -> None:
        ign_code = textwrap.dedent("""
            import signal, sys, time
            ready_f, term_seen = sys.argv[1:3]
            def _ignore_term(_sig, _frame):
                with open(term_seen, "w", encoding="utf-8") as tf:
                    tf.write("term\\n")
            signal.signal(signal.SIGTERM, _ignore_term)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            while True:
                time.sleep(1)
        """)
        # SIGSTOP grandchild installs a SIGTERM handler that writes `cont_term_seen` and
        # exits; the marker is ONLY written if SIGCONT resumes it before SIGKILL.
        stop_code = textwrap.dedent("""
            import os, signal, sys, time
            ready_f, cont_term_seen = sys.argv[1:3]
            def _on_term(_sig, _frame):
                with open(cont_term_seen, "w", encoding="utf-8") as cf:
                    cf.write("resumed-and-termed\\n")
                raise SystemExit(0)
            signal.signal(signal.SIGTERM, _on_term)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            os.kill(os.getpid(), signal.SIGSTOP)
            while True:
                time.sleep(1)
        """)
        parent_code = _WAIT_READY_SNIPPET + _WAIT_STOPPED_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            ign_code, stop_code, ign_ready, term_seen, stop_ready, cont_term_seen, watch_f = sys.argv[1:8]
            p_ign = subprocess.Popen(
                [sys.executable, "-B", "-c", ign_code, ign_ready, term_seen],
                start_new_session=True,
            )
            p_stop = subprocess.Popen(
                [sys.executable, "-B", "-c", stop_code, stop_ready, cont_term_seen],
                start_new_session=True,
            )
            wait_ready(ign_ready)
            wait_ready(stop_ready)
            wait_until_stopped(p_stop.pid)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{p_ign.pid} {p_stop.pid}\\n")
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            ign_ready = os.path.join(td, "ign-ready")
            term_seen = os.path.join(td, "term-seen")
            stop_ready = os.path.join(td, "stop-ready")
            cont_term_seen = os.path.join(td, "cont-term-seen")
            watch_f = os.path.join(td, "watch")
            res = run_supervised(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    parent_code,
                    ign_code,
                    stop_code,
                    ign_ready,
                    term_seen,
                    stop_ready,
                    cont_term_seen,
                    watch_f,
                ],
                env=self._env(),
                sweep_grace_s=1.0,
                watch_pids_file=watch_f,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertIsNone(res["timed_out_stage"], res)
            watched = [int(tok) for tok in Path(watch_f).read_text(encoding="utf-8").split()]
            self.assertEqual(len(watched), 2)
            leaked_by_pid = {entry[0]: entry[1] for entry in res["leaked_before"]}
            self.assertIn(watched[0], leaked_by_pid, res)
            self.assertIn(watched[1], leaked_by_pid, res)
            self.assertEqual(leaked_by_pid[watched[1]], "T", res)
            self.assertIs(res["echild_before"], False)
            self.assertTrue(
                os.path.isfile(cont_term_seen),
                "SIGSTOP grandchild did not run SIGTERM handler (SIGCONT did not resume it before SIGKILL)",
            )
            self.assertTrue(os.path.isfile(term_seen), "SIGTERM was not delivered before SIGKILL escalation")
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["watched_alive_after"], [], res)
            self.assertGreaterEqual(res["sweep_elapsed_s"], 0.45, res)
            for pid in watched:
                _assert_pid_dead(self, pid)

    def test_pre_sweep_captures_leaked_xvfb_dirs_even_when_child_deletes_on_sigterm(self) -> None:
        leaked_child_code = textwrap.dedent("""
            import os, signal, sys, time
            leaked_dir, ready_f, term_seen = sys.argv[1:4]
            os.mkdir(leaked_dir, 0o700)
            def _on_term(_sig, _frame):
                signal.signal(signal.SIGTERM, signal.SIG_IGN)
                try:
                    os.rmdir(leaked_dir)
                except FileNotFoundError:
                    pass
                with open(term_seen, "w", encoding="utf-8") as tf:
                    tf.write("term\\n")
                raise SystemExit(0)
            signal.signal(signal.SIGTERM, _on_term)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            while True:
                time.sleep(1)
        """)
        parent_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            child_code, leaked_dir, ready_f, term_seen, watch_f = sys.argv[1:6]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", child_code, leaked_dir, ready_f, term_seen],
                start_new_session=True,
            )
            wait_ready(ready_f)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{gc.pid}\\n")
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            xvfb_parent = os.path.join(td, "xvfb")
            os.mkdir(xvfb_parent, 0o700)
            unrelated = os.path.join(xvfb_parent, "keep-other-dir")
            os.mkdir(unrelated, 0o700)
            leaked_dir = os.path.join(xvfb_parent, "smoke-xvfb-leaked-by-child")
            ready_f = os.path.join(td, "ready")
            term_seen = os.path.join(td, "term-seen")
            watch_f = os.path.join(td, "watch")

            res = run_supervised(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    parent_code,
                    leaked_child_code,
                    leaked_dir,
                    ready_f,
                    term_seen,
                    watch_f,
                ],
                env=self._env(),
                sweep_xvfb_parent=xvfb_parent,
                watch_pids_file=watch_f,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_xvfb_dirs_before"], ["smoke-xvfb-leaked-by-child"], res)
            self.assertIsNone(res["xvfb_dirs_before_error"], res)
            self.assertTrue(os.path.isfile(term_seen), res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["leaked_xvfb_dirs_after"], [], res)
            self.assertIsNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertEqual(res["watched_alive_after"], [], res)
            self.assertEqual(os.listdir(xvfb_parent), ["keep-other-dir"])
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

    def test_fault_resilience_sweep_parent_symlink_and_dir_replacement_never_touches_victim(self) -> None:
        ign_gc_code = textwrap.dedent("""
            import signal, sys, time
            ready_f = sys.argv[1]
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            while True:
                time.sleep(1)
        """)
        replace_with_symlink_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            gc_code, ready_f, watch_f, sweep_parent, moved_aside, victim_dir = sys.argv[1:7]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, ready_f],
                start_new_session=True,
            )
            wait_ready(ready_f)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{gc.pid}\\n")
            os.rename(sweep_parent, moved_aside)
            os.symlink(victim_dir, sweep_parent)
        """)
        replace_with_new_dir_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            gc_code, ready_f, watch_f, sweep_parent, moved_aside = sys.argv[1:6]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, ready_f],
                start_new_session=True,
            )
            wait_ready(ready_f)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{gc.pid}\\n")
            os.rename(sweep_parent, moved_aside)
            os.mkdir(sweep_parent, 0o700)
            os.mkdir(os.path.join(sweep_parent, "smoke-xvfb-replacement"), 0o700)
        """)

        # 1) Child moves sweep_xvfb_parent and replaces it with a symlink to an unrelated sibling dir.
        with self.subTest(case="mid_run_symlink_swap"), tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            xvfb_parent = os.path.join(td, "xvfb-parent")
            moved_aside = os.path.join(td, "xvfb-moved")
            victim_dir = os.path.join(td, "victim-sibling")
            os.mkdir(xvfb_parent, 0o700)
            os.mkdir(victim_dir, 0o700)
            victim_entry = os.path.join(victim_dir, "smoke-xvfb-victim")
            os.mkdir(victim_entry, 0o700)
            victim_sentinel = os.path.join(victim_entry, "sentinel.txt")
            Path(victim_sentinel).write_text("victim-intact\n", encoding="utf-8")
            ready_f = os.path.join(td, "ready")
            watch_f = os.path.join(td, "watch")

            res = run_supervised(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    replace_with_symlink_code,
                    ign_gc_code,
                    ready_f,
                    watch_f,
                    xvfb_parent,
                    moved_aside,
                    victim_dir,
                ],
                env=self._env(),
                sweep_xvfb_parent=xvfb_parent,
                sweep_grace_s=0.6,
                watch_pids_file=watch_f,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["watched_alive_after"], [], res)
            self.assertTrue(os.path.isdir(victim_entry), "victim smoke-xvfb-* directory was deleted!")
            self.assertEqual(Path(victim_sentinel).read_text(encoding="utf-8"), "victim-intact\n")
            self.assertIsNotNone(res["xvfb_dirs_before_error"], res)
            self.assertIn("symlink", res["xvfb_dirs_before_error"])
            self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertIn("symlink", res["xvfb_dirs_cleanup_error"])
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

        # 2) Pre-existing symlink sweep_xvfb_parent is rejected before spawn without touching victim.
        with self.subTest(case="initial_symlink_parent"), tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            victim_dir = os.path.join(td, "victim-sibling")
            os.mkdir(victim_dir, 0o700)
            victim_entry = os.path.join(victim_dir, "smoke-xvfb-victim")
            os.mkdir(victim_entry, 0o700)
            symlink_parent = os.path.join(td, "symlink-parent")
            os.symlink(victim_dir, symlink_parent)
            res = run_supervised(
                [sys.executable, "-B", "-c", "pass"],
                env=self._env(),
                sweep_xvfb_parent=symlink_parent,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertIs(res["echild_after"], True)
            self.assertTrue(os.path.isdir(victim_entry))
            self.assertIsNotNone(res["xvfb_dirs_before_error"], res)
            self.assertIn("symlink", res["xvfb_dirs_before_error"])
            self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertIn("symlink", res["xvfb_dirs_cleanup_error"])

        # 3) Child swaps sweep_xvfb_parent with a brand-new directory (different inode).
        with self.subTest(case="mid_run_dir_swap"), tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            xvfb_parent = os.path.join(td, "xvfb-parent")
            moved_aside = os.path.join(td, "xvfb-moved")
            os.mkdir(xvfb_parent, 0o700)
            ready_f = os.path.join(td, "ready")
            watch_f = os.path.join(td, "watch")

            res = run_supervised(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    replace_with_new_dir_code,
                    ign_gc_code,
                    ready_f,
                    watch_f,
                    xvfb_parent,
                    moved_aside,
                ],
                env=self._env(),
                sweep_xvfb_parent=xvfb_parent,
                sweep_grace_s=0.6,
                watch_pids_file=watch_f,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertTrue(os.path.isdir(os.path.join(xvfb_parent, "smoke-xvfb-replacement")))
            self.assertIsNotNone(res["xvfb_dirs_before_error"], res)
            self.assertIn("replaced", res["xvfb_dirs_before_error"])
            self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertIn("replaced", res["xvfb_dirs_cleanup_error"])
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

    def test_fault_resilience_permission_error_on_sweep_parent_still_reaps_descendants(self) -> None:
        if os.geteuid() == 0:
            self.skipTest("root bypasses 0o000 directory permissions")

        stop_ign_code = textwrap.dedent("""
            import os, signal, sys, time
            ready_f = sys.argv[1]
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            os.kill(os.getpid(), signal.SIGSTOP)
            while True:
                time.sleep(1)
        """)
        parent_code = _WAIT_READY_SNIPPET + _WAIT_STOPPED_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            gc_code, ready_f, watch_f = sys.argv[1:4]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, ready_f],
                start_new_session=True,
            )
            wait_ready(ready_f)
            wait_until_stopped(gc.pid)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{gc.pid}\\n")
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            xvfb_parent = os.path.join(td, "locked-parent")
            os.mkdir(xvfb_parent, 0o700)
            ready_f = os.path.join(td, "ready")
            watch_f = os.path.join(td, "watch")
            os.chmod(xvfb_parent, 0o000)
            try:
                res = run_supervised(
                    [sys.executable, "-B", "-c", parent_code, stop_ign_code, ready_f, watch_f],
                    env=self._env(),
                    sweep_xvfb_parent=xvfb_parent,
                    sweep_grace_s=0.8,
                    watch_pids_file=watch_f,
                )
            finally:
                os.chmod(xvfb_parent, 0o700)

            self.assertEqual(res["exit_code"], 0, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["watched_alive_after"], [], res)
            self.assertEqual(res["leaked_xvfb_dirs_before"], [], res)
            self.assertIsNotNone(res["xvfb_dirs_before_error"], res)
            self.assertIn("PermissionError", res["xvfb_dirs_before_error"])
            self.assertIn("EACCES", res["xvfb_dirs_before_error"])
            self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertIn("PermissionError", res["xvfb_dirs_cleanup_error"])
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

    def test_fault_resilience_vanished_non_dir_and_unwritable_sweep_parent(self) -> None:
        ign_gc_code = textwrap.dedent("""
            import signal, sys, time
            ready_f = sys.argv[1]
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(ready_f, "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            while True:
                time.sleep(1)
        """)
        spawn_and_maybe_rm = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            gc_code, ready_f, watch_f, rm_dir = sys.argv[1:5]
            gc = subprocess.Popen(
                [sys.executable, "-B", "-c", gc_code, ready_f],
                start_new_session=True,
            )
            wait_ready(ready_f)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{gc.pid}\\n")
            if rm_dir:
                os.rmdir(rm_dir)
        """)

        # 1) Child removes sweep_xvfb_parent mid-run -> FileNotFoundError recorded, descendants still swept.
        with self.subTest(case="vanished_parent"), tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            xvfb_parent = os.path.join(td, "vanishing-parent")
            os.mkdir(xvfb_parent, 0o700)
            ready_f = os.path.join(td, "ready")
            watch_f = os.path.join(td, "watch")
            res = run_supervised(
                [sys.executable, "-B", "-c", spawn_and_maybe_rm, ign_gc_code, ready_f, watch_f, xvfb_parent],
                env=self._env(),
                sweep_xvfb_parent=xvfb_parent,
                sweep_grace_s=0.6,
                watch_pids_file=watch_f,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["watched_alive_after"], [], res)
            self.assertIsNotNone(res["xvfb_dirs_before_error"], res)
            self.assertIn("FileNotFoundError", res["xvfb_dirs_before_error"])
            self.assertIn("ENOENT", res["xvfb_dirs_before_error"])
            self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertIn("FileNotFoundError", res["xvfb_dirs_cleanup_error"])
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

        # 2) sweep_xvfb_parent is a regular file -> NotADirectoryError recorded, descendants still swept.
        with self.subTest(case="not_a_directory"), tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            not_a_dir = os.path.join(td, "regular-file")
            Path(not_a_dir).write_text("not a dir\n", encoding="utf-8")
            ready_f = os.path.join(td, "ready")
            watch_f = os.path.join(td, "watch")
            res = run_supervised(
                [sys.executable, "-B", "-c", spawn_and_maybe_rm, ign_gc_code, ready_f, watch_f, ""],
                env=self._env(),
                sweep_xvfb_parent=not_a_dir,
                sweep_grace_s=0.6,
                watch_pids_file=watch_f,
            )
            self.assertEqual(res["exit_code"], 0, res)
            self.assertTrue(res["leaked_before"], res)
            self.assertEqual(res["leaked_after"], [], res)
            self.assertIs(res["echild_after"], True)
            self.assertEqual(res["watched_alive_after"], [], res)
            self.assertIsNotNone(res["xvfb_dirs_before_error"], res)
            self.assertIn("NotADirectoryError", res["xvfb_dirs_before_error"])
            self.assertIn("ENOTDIR", res["xvfb_dirs_before_error"])
            self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertIn("NotADirectoryError", res["xvfb_dirs_cleanup_error"])
            _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

        # 3) Readable (0o500) parent with leaked dir: pre-sweep succeeds, post-sweep cleanup fails safely.
        if os.geteuid() != 0:
            with self.subTest(case="unwritable_parent_cleanup_error"), tempfile.TemporaryDirectory(
                prefix=_TEMP_PREFIX
            ) as td:
                xvfb_parent = os.path.join(td, "ro-parent")
                os.mkdir(xvfb_parent, 0o700)
                stuck = os.path.join(xvfb_parent, "smoke-xvfb-stuck")
                os.mkdir(stuck, 0o700)
                ready_f = os.path.join(td, "ready")
                watch_f = os.path.join(td, "watch")
                os.chmod(xvfb_parent, 0o500)
                try:
                    res = run_supervised(
                        [sys.executable, "-B", "-c", spawn_and_maybe_rm, ign_gc_code, ready_f, watch_f, ""],
                        env=self._env(),
                        sweep_xvfb_parent=xvfb_parent,
                        sweep_grace_s=0.6,
                        watch_pids_file=watch_f,
                    )
                finally:
                    os.chmod(xvfb_parent, 0o700)
                self.assertEqual(res["exit_code"], 0, res)
                self.assertEqual(res["leaked_xvfb_dirs_before"], ["smoke-xvfb-stuck"], res)
                self.assertIsNone(res["xvfb_dirs_before_error"], res)
                self.assertTrue(res["leaked_before"], res)
                self.assertEqual(res["leaked_after"], [], res)
                self.assertIs(res["echild_after"], True)
                self.assertEqual(res["leaked_xvfb_dirs_after"], ["smoke-xvfb-stuck"], res)
                self.assertIsNotNone(res["xvfb_dirs_cleanup_error"], res)
                self.assertIn("PermissionError", res["xvfb_dirs_cleanup_error"])
                _assert_pid_dead(self, int(Path(watch_f).read_text(encoding="utf-8").strip()))

    def test_fault_resilience_malformed_watch_pids_file_preserves_report(self) -> None:
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            # 1) Non-UTF-8 bytes in watch_pids_file -> recorded in watch_pids_error without losing report.
            bad_utf8 = os.path.join(td, "bad-utf8")
            Path(bad_utf8).write_bytes(b"\xff\xfe\n")
            res_utf8 = run_supervised(
                [sys.executable, "-B", "-c", "pass"],
                env=self._env(),
                watch_pids_file=bad_utf8,
            )
            self.assertEqual(res_utf8["exit_code"], 0, res_utf8)
            self.assertIs(res_utf8["echild_after"], True)
            self.assertIsNotNone(res_utf8["watch_pids_error"], res_utf8)
            self.assertIn("UnicodeDecodeError", res_utf8["watch_pids_error"])

            # 2) >4300-digit token (Python 3.13 int str-digit limit) -> recorded without ValueError crash.
            huge_digits = os.path.join(td, "huge-digits")
            Path(huge_digits).write_text("9" * 5000 + "\n", encoding="utf-8")
            res_huge = run_supervised(
                [sys.executable, "-B", "-c", "pass"],
                env=self._env(),
                watch_pids_file=huge_digits,
            )
            self.assertEqual(res_huge["exit_code"], 0, res_huge)
            self.assertIs(res_huge["echild_after"], True)
            self.assertIsNotNone(res_huge["watch_pids_error"], res_huge)
            self.assertIn("oversized pid token", res_huge["watch_pids_error"])

            # 3) FIFO watch_pids_file -> rejected non-blockingly without hanging.
            fifo_path = os.path.join(td, "watch-fifo")
            os.mkfifo(fifo_path, 0o600)
            res_fifo = run_supervised(
                [sys.executable, "-B", "-c", "pass"],
                env=self._env(),
                watch_pids_file=fifo_path,
                exec_timeout_s=5.0,
            )
            self.assertEqual(res_fifo["exit_code"], 0, res_fifo)
            self.assertIs(res_fifo["echild_after"], True)
            self.assertIsNotNone(res_fifo["watch_pids_error"], res_fifo)
            self.assertIn("not a regular file", res_fifo["watch_pids_error"])

    def test_proc_scan_failure_is_surfaced_and_fallback_teardown_reaps_child(self) -> None:
        # 1) Direct unit check: _check_watched_pids does not silently report clean when /proc fails.
        orig_listdir = os.listdir

        def _fail_proc_listdir(path: object = ".") -> list[str]:
            if path == "/proc":
                raise PermissionError(errno.EACCES, "simulated /proc failure", "/proc")
            return orig_listdir(path)  # type: ignore[arg-type]

        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            watch_f = os.path.join(td, "watch")
            # Include 0 (must NOT probe own pgid) and 2**31 (must NOT raise OverflowError).
            Path(watch_f).write_text(f"{os.getpid()} 0 2147483648\n", encoding="utf-8")
            with mock.patch.object(sup.os, "listdir", side_effect=_fail_proc_listdir):
                alive, err = _check_watched_pids(watch_f)
            self.assertEqual(alive, [os.getpid()])
            self.assertIsNotNone(err)
            self.assertIn("PermissionError", err or "")
            self.assertIn("out-of-range pid token (0)", err or "")
            self.assertIn("out-of-range pid token (2147483648)", err or "")

        # 2) End-to-end subreaper helper with /proc listing raising PermissionError:
        #    - proc_scan_error is populated (never silently None)
        #    - watch_pids_error is populated (never silently clean)
        #    - fallback child/pgid teardown still terminates & reaps the child and its session grandchild
        gc_code = textwrap.dedent("""
            import signal, sys, time
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            with open(sys.argv[1], "w", encoding="utf-8") as rf:
                rf.write("ready\\n")
            time.sleep(30)
        """)
        child_code = _WAIT_READY_SNIPPET + textwrap.dedent("""
            import os, signal, subprocess, sys, time, warnings
            warnings.simplefilter("ignore", ResourceWarning)
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            gc_code, gc_ready, watch_f = sys.argv[1:4]
            # Spawn grandchild in the SAME session/pgid as child so fallback pgid kill covers it.
            gc = subprocess.Popen([sys.executable, "-B", "-c", gc_code, gc_ready])
            wait_ready(gc_ready)
            with open(watch_f, "w", encoding="utf-8") as wf:
                wf.write(f"{os.getpid()} {gc.pid}\\n")
            time.sleep(30)
        """)
        fault_helper_code = textwrap.dedent("""
            import errno, os, sys
            repo_root = sys.argv[1]
            sys.path.insert(0, repo_root)
            import dev.smoke_test_supervisor as mod
            orig_listdir = os.listdir
            def _patched_listdir(path="."):
                if path == "/proc":
                    raise PermissionError(errno.EACCES, "simulated /proc failure", "/proc")
                return orig_listdir(path)
            os.listdir = _patched_listdir
            raise SystemExit(mod._supervisor_main())
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            gc_ready = os.path.join(td, "gc-ready")
            watch_f = os.path.join(td, "watch")
            out_file = os.path.join(td, "out")
            err_file = os.path.join(td, "err")
            res_file = os.path.join(td, "res.json")
            state_file = os.path.join(td, "state")
            cfg = {
                "argv": [sys.executable, "-B", "-c", child_code, gc_code, gc_ready, watch_f],
                "env": self._env(),
                "cwd": td,
                "stdin_file": None,
                "out_file": out_file,
                "err_file": err_file,
                "result_file": res_file,
                "state_file": state_file,
                "ready_file": None,
                "ready_timeout_s": 0.0,
                "send_signal": None,
                "exec_timeout_s": 0.4,
                "sweep_grace_s": 1.0,
                "sweep_xvfb_parent": None,
                "xvfb_dir_prefix": "smoke-xvfb-",
                "watch_pids_file": watch_f,
                "ignore_sigchld": False,
            }
            proc = subprocess.run(
                [sys.executable, "-B", "-W", "error::ResourceWarning", "-c", fault_helper_code, _REPO_ROOT],
                input=json.dumps(cfg),
                text=True,
                capture_output=True,
                env=self._env(),
                timeout=10.0,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, f"stdout={proc.stdout!r} stderr={proc.stderr!r}")
            self.assertEqual(proc.stderr, "")
            report = json.loads(Path(res_file).read_text(encoding="utf-8"))
            self.assertEqual(report["timed_out_stage"], TIMEOUT_STAGE_EXEC, report)
            self.assertIsNotNone(report["proc_scan_error"], report)
            self.assertIn("PermissionError", report["proc_scan_error"])
            self.assertIn("EACCES", report["proc_scan_error"])
            self.assertIsNotNone(report["watch_pids_error"], report)
            self.assertIn("PermissionError", report["watch_pids_error"])
            self.assertIs(report["echild_after"], True, report)
            self.assertEqual(report["watched_alive_after"], [], report)
            pids = [int(tok) for tok in Path(watch_f).read_text(encoding="utf-8").split()]
            self.assertEqual(len(pids), 2)
            for pid in pids:
                _assert_pid_dead(self, pid)

    def test_supervised_sweep_cleans_leaked_dir_with_symlinks_without_following(self) -> None:
        child_code = textwrap.dedent("""
            import os, sys
            xvfb_parent, outside_dir, outside_file = sys.argv[1:4]
            leaked = os.path.join(xvfb_parent, "custom-xvfb-symlink-case")
            os.mkdir(leaked, 0o700)
            os.symlink(outside_dir, os.path.join(leaked, "escape-dir"))
            os.symlink(outside_file, os.path.join(leaked, "escape-file"))
            sub = os.path.join(leaked, "locked")
            os.mkdir(sub, 0o700)
            with open(os.path.join(sub, "f"), "w", encoding="utf-8") as fh:
                fh.write("x")
            os.chmod(sub, 0o000)
            top_link = os.path.join(xvfb_parent, "custom-xvfb-top-symlink")
            os.symlink(outside_dir, top_link)
        """)
        with tempfile.TemporaryDirectory(prefix=_TEMP_PREFIX) as td:
            xvfb_parent = os.path.join(td, "xvfb")
            os.mkdir(xvfb_parent, 0o700)
            keep_dir = os.path.join(xvfb_parent, "smoke-xvfb-other-prefix")
            os.mkdir(keep_dir, 0o700)

            outside_dir = os.path.join(td, "outside-dir")
            os.mkdir(outside_dir, 0o700)
            outside_sentinel = os.path.join(outside_dir, "sentinel.txt")
            Path(outside_sentinel).write_text("do-not-delete\n", encoding="utf-8")

            outside_file = os.path.join(td, "outside-file.txt")
            Path(outside_file).write_text("still-here\n", encoding="utf-8")

            locked_sub = os.path.join(xvfb_parent, "custom-xvfb-symlink-case", "locked")
            try:
                res = run_supervised(
                    [sys.executable, "-B", "-c", child_code, xvfb_parent, outside_dir, outside_file],
                    env=self._env(),
                    sweep_xvfb_parent=xvfb_parent,
                    xvfb_dir_prefix="custom-xvfb-",
                )
            finally:
                if os.path.exists(locked_sub):
                    os.chmod(locked_sub, 0o700)

            self.assertEqual(res["exit_code"], 0, res)
            self.assertEqual(
                res["leaked_xvfb_dirs_before"],
                ["custom-xvfb-symlink-case", "custom-xvfb-top-symlink"],
                res,
            )
            self.assertIsNone(res["xvfb_dirs_before_error"], res)
            self.assertEqual(res["leaked_xvfb_dirs_after"], [], res)
            self.assertIsNone(res["xvfb_dirs_cleanup_error"], res)
            self.assertEqual(os.listdir(xvfb_parent), ["smoke-xvfb-other-prefix"])
            self.assertTrue(os.path.isdir(outside_dir))
            self.assertEqual(Path(outside_sentinel).read_text(encoding="utf-8"), "do-not-delete\n")
            self.assertEqual(Path(outside_file).read_text(encoding="utf-8"), "still-here\n")
            self.assertTrue(stat.S_ISDIR(os.lstat(keep_dir).st_mode))


if __name__ == "__main__":
    unittest.main()
