#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""In-process subreaper CLI test suite for dev/smoke_run.py xvfb (D-RQ22FRPXTSJNXIVN).

Uses the shared in-process subreaper harness (dev/smoke_test_harness.py) so every
test proves zero leaked descendants to confirmed ECHILD and zero leaked
smoke-xvfb-* directories inside per-test TemporaryDirectory() roots.
"""

from __future__ import annotations

from contextlib import ExitStack
import ctypes
import importlib.util
import json
import math
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import tempfile
import textwrap
import time
from typing import IO
import unittest
from unittest import mock

_REPO_ROOT = str(Path(__file__).resolve().parent.parent)
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from dev.smoke_test_harness import (  # noqa: E402
    CliResult,
    FIND_XVFB_SNIPPET,
    REPO_ROOT,
    TEMP_PREFIX,
    WAIT_STOPPED_SNIPPET,
    XLIB_OPEN_SNIPPET,
    assert_socket_gone_or_replaced,
    create_trap_ps_dir,
    defer_termination,
    leaked_xvfb_dirs,
    load_xlib,
    read_temp,
    run_cli,
    set_up_subreaper_module,
    snapshot_and_drain_descendants,
    stop_unreaped_proc,
    tear_down_subreaper_module,
)

setUpModule = set_up_subreaper_module
tearDownModule = tear_down_subreaper_module

SMOKE_RUN = str(REPO_ROOT / "dev" / "smoke_run.py")

_X11_AUTH_PROBE = FIND_XVFB_SNIPPET + XLIB_OPEN_SNIPPET + textwrap.dedent(r"""
    import ctypes, json, os, secrets, socket, stat, struct, sys
    disp, xauth = os.environ["DISPLAY"], os.environ["XAUTHORITY"]
    priv_dir, sock_path = os.path.dirname(xauth), f"/tmp/.X11-unix/X{disp.lstrip(':')}"
    sst = os.lstat(sock_path)
    with open(xauth, "rb") as af:
        data = af.read()
    pos = 0
    fam = struct.unpack_from(">H", data, pos)[0]; pos += 2
    pos += 2 + struct.unpack_from(">H", data, pos)[0]
    pos += 2 + struct.unpack_from(">H", data, pos)[0]
    pl = struct.unpack_from(">H", data, pos)[0]; pos += 2; proto = data[pos:pos + pl]; pos += pl
    dl = struct.unpack_from(">H", data, pos)[0]; pos += 2; cookie = data[pos:pos + dl]
    def raw_x11(ck):
        p, d = (b"MIT-MAGIC-COOKIE-1", ck) if ck is not None else (b"", b"")
        pad = lambda n: b"\x00" * ((-n) % 4)
        pkt = struct.pack("<BBHHHHH", ord("l"), 0, 11, 0, len(p), len(d), 0) + p + pad(len(p)) + d + pad(len(d))
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(5.0); s.connect(sock_path); s.sendall(pkt)
            hdr = s.recv(8)
            return bool(hdr) and hdr[0] == 1
    def xlib_open(auth_p):
        x11, old = load_xlib(), os.environ.get("XAUTHORITY", "")
        try:
            os.environ["XAUTHORITY"] = auth_p
            dpy = x11.XOpenDisplay(disp.encode("ascii"))
            if dpy:
                x11.XCloseDisplay(dpy)
                return True
            return False
        finally:
            os.environ["XAUTHORITY"] = old
    xvfb_pid_before, xvfb_cmd = find_xvfb_pid(xauth.encode())
    xvfb_argv = [a for a in xvfb_cmd.split("\x00") if a] if xvfb_cmd else []
    seq_1, seq_2 = xlib_open(xauth), xlib_open(xauth)
    xvfb_pid_after, _ = find_xvfb_pid(xauth.encode())
    with open(f"/proc/{os.getpid()}/cmdline", "rb") as f:
        c_cmd = f.read().decode("latin1", "replace")
    with open(f"/proc/{os.getpid()}/environ", "rb") as f:
        c_env = f.read().decode("latin1", "replace")
    bad_ck = secrets.token_bytes(16)
    while bad_ck == cookie:
        bad_ck = secrets.token_bytes(16)
    bad_auth = os.path.join(sys.argv[1], "wrong.Xauthority")
    with open(bad_auth, "wb") as bf:
        bf.write(struct.pack(">HHHH", 0xFFFF, 0, 0, len(proto)) + proto + struct.pack(">H", 16) + bad_ck)
    ck_hex = cookie.hex()
    with open(os.path.join(sys.argv[1], "cookie.hex"), "w", encoding="ascii") as cf:
        cf.write(ck_hex)
    print(json.dumps({
        "display": disp, "sock_path": sock_path, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino,
        "priv_mode": stat.S_IMODE(os.lstat(priv_dir).st_mode), "auth_mode": stat.S_IMODE(os.lstat(xauth).st_mode),
        "family": fam, "proto": proto.decode("ascii", "replace"), "cookie_len": len(cookie),
        "raw_valid": raw_x11(cookie), "raw_missing": raw_x11(None), "raw_wrong": raw_x11(bad_ck),
        "xlib_valid": seq_1, "xlib_seq_second": seq_2,
        "xlib_missing": xlib_open(os.path.join(sys.argv[1], "missing")), "xlib_wrong": xlib_open(bad_auth),
        "xvfb_found": bool(xvfb_cmd), "noreset_in_argv": "-noreset" in xvfb_argv,
        "nolisten_tcp_in_argv": any(xvfb_argv[i : i + 2] == ["-nolisten", "tcp"] for i in range(len(xvfb_argv) - 1)),
        "xvfb_pid_unchanged": (xvfb_pid_before is not None) and (xvfb_pid_before == xvfb_pid_after),
        "cookie_leaked": any(ck_hex in s for s in (xvfb_cmd, c_cmd, c_env)) or (cookie.decode("latin1") in xvfb_cmd),
    }))
""")

_IDEMPOTENT_TERM_MARKER_CODE = textwrap.dedent("""
    import os, signal, sys, time
    signaled = False
    def _on_term(_sig, _frame):
        global signaled
        if signaled:
            return
        signaled = True
        fd = os.open(sys.argv[2], os.O_CREAT | os.O_WRONLY, 0o600)
        os.close(fd)
    signal.signal(signal.SIGTERM, _on_term)
    fd = os.open(sys.argv[1], os.O_CREAT | os.O_WRONLY, 0o600)
    os.close(fd)
    while True:
        time.sleep(1)
""")


@unittest.skipUnless(sys.platform == "linux", "dev/smoke_run.py requires Linux PR_SET_CHILD_SUBREAPER and Xvfb")
class SmokeXvfbCliTests(unittest.TestCase):
    _trap_tmp: tempfile.TemporaryDirectory[str]
    _trap_bin: str

    @classmethod
    def setUpClass(cls) -> None:
        cls._trap_tmp = tempfile.TemporaryDirectory(prefix=TEMP_PREFIX)
        cls._trap_bin = create_trap_ps_dir(cls._trap_tmp.name)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._trap_tmp.cleanup()

    def _env(self, extra: dict[str, str] | None = None, *, extra_bin: str | None = None) -> dict[str, str]:
        env = dict(os.environ)
        prefix = f"{self._trap_bin}:{extra_bin}" if extra_bin else self._trap_bin
        env["PATH"] = f"{prefix}:{env.get('PATH', '')}"
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if extra:
            env.update(extra)
        return env

    def _smoke_argv(self, *cli_args: str) -> list[str]:
        return [sys.executable, "-B", SMOKE_RUN, *cli_args]

    def _run_smoke(
        self,
        *cli_args: str,
        env: dict[str, str] | None = None,
        timeout_s: float = 20.0,
        signal_on_ready: tuple[str, int] | None = None,
        ready_timeout_s: float = 5.0,
    ) -> CliResult:
        return run_cli(
            self._smoke_argv(*cli_args),
            env=self._env() if env is None else env,
            timeout_s=timeout_s,
            signal_on_ready=signal_on_ready,
            ready_timeout_s=ready_timeout_s,
        )

    def test_trap_ps_is_armed(self) -> None:
        res = run_cli(["ps"], env=self._env(), timeout_s=5.0)
        self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (99, False, []), res)
        self.assertIn("TRAP", res.stderr)

    def test_cli_validation_exit_2_no_side_effects(self) -> None:
        for flag in ("-h", "--help"):
            with self.subTest(help_flag=flag):
                res = self._run_smoke(flag, timeout_s=10.0)
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
                self.assertIn("xvfb", res.stdout)
                self.assertEqual(res.stderr, "")

        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            parent, default_tmp, reg_file, missing_dir = (
                os.path.join(td, n) for n in ("parent", "default-tmp", "file", "missing")
            )
            os.mkdir(parent)
            os.mkdir(default_tmp)
            Path(reg_file).write_text("x", encoding="utf-8")
            bad_screens = (
                "0x480x24",
                "640x480",
                "640x480x24\n",
                "abc",
                "\u0666\u0664\u0660x\u0664\u0668\u0660x\u0662\u0664",
                f"{'9' * 5000}x480x24",
            )
            bad_timeouts = (
                "",
                "0",
                "-1",
                "nan",
                "inf",
                "-inf",
                "1e500",
                "1e-400",
                "1_0",
                " 1.0",
                "1.0\n",
                "\u0661",
                "9" * 5000,
                "abc",
            )
            cases = [
                [],
                ["bogus"],
                ["xvfb"],
                ["xvfb", "--"],
                ["xvfb", "true"],
                ["xvfb", "--dir", parent],
                ["xvfb", "--dir", parent, "true"],
                ["xvfb", "--dir", parent, "--screen=640x480x24", "true"],
                ["xvfb", "--dir", parent, "--", ""],
                ["xvfb", "--dir", parent, ""],
                ["xvfb", "--dir", "", "--", "true"],
                ["xvfb", "--dir=", "--", "true"],
                ["xvfb", "--dir", missing_dir, "--", "true"],
                ["xvfb", "--dir", reg_file, "--", "true"],
                ["xvfb", "--dir", parent, "--dir"],
                ["xvfb", "--dir", parent, "--screen"],
                ["xvfb", "--dir", parent, "--timeout"],
                *([["xvfb", "--dir", parent, "--screen", s, "--", "true"] for s in bad_screens]),
                *([["xvfb", "--dir", parent, "--timeout", t, "--", "true"] for t in bad_timeouts]),
                ["xvfb", "--dir", parent, "--unknown", "1", "--", "true"],
                ["xvfb", "--dir", parent, "--unknown=1", "--", "true"],
                ["xvfb", "--dir", parent, os.fsdecode(b"--\xff"), "1", "--", "true"],
                ["xvfb", "--dir", parent, os.fsdecode(b"--\xff=1"), "--", "true"],
                ["xvfb", "--dir", parent, "--screen", "640x480x24", "--screen=640x480x24", "--", "true"],
                ["xvfb", "--dir", parent, "--timeout", "5", "--timeout=5", "--", "true"],
            ]
            env = self._env({"TMPDIR": default_tmp})
            for args in cases:
                with self.subTest(args=args):
                    res = self._run_smoke(*args, env=env, timeout_s=10.0)
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), f"expected error on stderr for args={args!r}")
            self.assertFalse(os.path.exists(missing_dir))
            self.assertEqual(os.listdir(parent), [])
            self.assertEqual(os.listdir(default_tmp), [])

            if os.geteuid() != 0:
                with self.subTest(case="unwritable_dir"):
                    ro_dir = os.path.join(td, "readonly")
                    os.mkdir(ro_dir, 0o700)
                    try:
                        os.chmod(ro_dir, 0o500)
                        res = self._run_smoke("xvfb", "--dir", ro_dir, "--", "true", env=env, timeout_s=10.0)
                        self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
                        self.assertTrue(res.stderr.strip(), res)
                        self.assertEqual(os.listdir(ro_dir), [])
                    finally:
                        os.chmod(ro_dir, 0o700)

    def test_xvfb_lifecycle_auth_noreset_and_exit_codes(self) -> None:
        x11 = load_xlib()
        self.assertEqual(list(x11.XOpenDisplay.argtypes), [ctypes.c_char_p])
        self.assertIs(x11.XOpenDisplay.restype, ctypes.c_void_p)
        self.assertEqual(list(x11.XCloseDisplay.argtypes), [ctypes.c_void_p])
        self.assertIs(x11.XCloseDisplay.restype, ctypes.c_int)

        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            sgid_parent, scratch, default_tmp = (os.path.join(td, n) for n in ("sgid", "scratch", "default-tmp"))
            for p in (sgid_parent, scratch, default_tmp):
                os.mkdir(p)
            os.chmod(sgid_parent, 0o2755)
            self.assertEqual(stat.S_IMODE(os.lstat(sgid_parent).st_mode), 0o2755)

            res = self._run_smoke(
                "xvfb", "--dir", sgid_parent, "--screen", "320x240x24", "--",
                sys.executable, "-B", "-c", _X11_AUTH_PROBE, scratch,
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
            self.assertEqual(leaked_xvfb_dirs(sgid_parent), [])
            info = json.loads(res.stdout)
            ck_hex = Path(scratch, "cookie.hex").read_text(encoding="ascii")
            self.assertNotIn(ck_hex, res.stdout)
            self.assertNotIn(ck_hex, res.stderr)
            self.assertEqual(
                (info["priv_mode"], info["auth_mode"], info["family"], info["proto"], info["cookie_len"]),
                (0o700, 0o600, 0xFFFF, "MIT-MAGIC-COOKIE-1", 16),
            )
            self.assertTrue(info["raw_valid"] and info["xlib_valid"] and info["xlib_seq_second"])
            self.assertTrue(
                info["xvfb_found"]
                and info["nolisten_tcp_in_argv"]
                and info["noreset_in_argv"]
                and info["xvfb_pid_unchanged"]
            )
            self.assertFalse(
                info["raw_missing"]
                or info["raw_wrong"]
                or info["xlib_missing"]
                or info["xlib_wrong"]
                or info["cookie_leaked"]
            )
            assert_socket_gone_or_replaced(info["sock_path"], info["sock_dev"], info["sock_ino"])

            default_probe = textwrap.dedent("""
                import json, os, sys
                disp, priv_dir = os.environ["DISPLAY"], os.path.dirname(os.environ["XAUTHORITY"])
                locked = os.path.join(priv_dir, "locked-000"); os.mkdir(locked, 0o700); os.chmod(locked, 0o000)
                sock = f"/tmp/.X11-unix/X{disp.lstrip(':')}"; sst = os.lstat(sock)
                print(json.dumps({
                    "arg1": sys.argv[1], "sock_path": sock, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino,
                    "under_tmpdir": os.path.dirname(priv_dir) == os.path.realpath(sys.argv[2]),
                    "video_driver": os.environ.get("SDL_VIDEO_DRIVER"),
                }))
            """)
            r_def = self._run_smoke(
                "xvfb", "--screen=320x240x24", "--",
                sys.executable, "-B", "-c", default_probe, "", default_tmp,
                env=self._env({"TMPDIR": default_tmp, "SDL_VIDEO_DRIVER": "wayland"}),
            )
            self.assertEqual((r_def.returncode, r_def.timed_out, r_def.leaked_pids), (0, False, []), r_def)
            def_info = json.loads(r_def.stdout)
            self.assertEqual((def_info["arg1"], def_info["under_tmpdir"]), ("", True))
            # a client on this display must not go to the desktop's Wayland
            self.assertEqual(def_info["video_driver"], "x11")
            self.assertEqual(leaked_xvfb_dirs(default_tmp), [])
            assert_socket_gone_or_replaced(def_info["sock_path"], def_info["sock_dev"], def_info["sock_ino"])

            non_exec = os.path.join(td, "not-executable")
            Path(non_exec).write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
            os.chmod(non_exec, 0o644)
            for expected_rc, cmd in (
                (42, [sys.executable, "-B", "-c", "raise SystemExit(42)"]),
                (
                    128 + signal.SIGUSR1,
                    [sys.executable, "-B", "-c", "import os, signal; os.kill(os.getpid(), signal.SIGUSR1)"],
                ),
                (127, [os.path.join(td, "definitely-missing-cmd")]),
                (126, [non_exec]),
            ):
                with self.subTest(expected_rc=expected_rc):
                    r_case = self._run_smoke("xvfb", "--dir", sgid_parent, "--", *cmd)
                    self.assertEqual((r_case.returncode, r_case.timed_out, r_case.leaked_pids), (expected_rc, False, []), r_case)
                    self.assertEqual(leaked_xvfb_dirs(sgid_parent), [])

    def test_xvfb_four_concurrent_distinct_displays(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            barrier_dir, xvfb_parent = os.path.join(td, "barrier"), os.path.join(td, "xvfb")
            os.mkdir(barrier_dir)
            os.mkdir(xvfb_parent)
            worker_code = XLIB_OPEN_SNIPPET + textwrap.dedent("""
                import ctypes, json, os, sys, time
                x11 = load_xlib()
                dpy = x11.XOpenDisplay(None)
                if not dpy:
                    raise SystemExit("XOpenDisplay failed")
                disp = os.environ["DISPLAY"]
                sock = f"/tmp/.X11-unix/X{disp.lstrip(':')}"
                sst = os.lstat(sock)
                tmp_m = os.path.join(sys.argv[1], f".tmp-{sys.argv[2]}")
                m = os.path.join(sys.argv[1], f"r-{sys.argv[2]}")
                with open(tmp_m, "w", encoding="utf-8") as f:
                    f.write(disp)
                os.replace(tmp_m, m)
                dl = time.monotonic() + 10.0
                while sum(1 for n in os.listdir(sys.argv[1]) if n.startswith("r-")) < 4 and time.monotonic() < dl:
                    time.sleep(0.02)
                if sum(1 for n in os.listdir(sys.argv[1]) if n.startswith("r-")) != 4:
                    raise SystemExit("barrier timed out waiting for 4 displays")
                x11.XCloseDisplay(dpy)
                print(json.dumps({"display": disp, "sock_path": sock, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino}))
            """)
            out_files: list[IO[bytes]] = []
            err_files: list[IO[bytes]] = []
            procs: list[subprocess.Popen[bytes]] = []
            leaked: list[int] = []
            timed_out = False
            with ExitStack() as stack:
                try:
                    for idx in range(4):
                        out_f = stack.enter_context(tempfile.TemporaryFile())
                        err_f = stack.enter_context(tempfile.TemporaryFile())
                        out_files.append(out_f)
                        err_files.append(err_f)
                        with defer_termination():
                            procs.append(subprocess.Popen(
                                self._smoke_argv(
                                    "xvfb", "--dir", xvfb_parent, "--screen", "320x240x24", "--",
                                    sys.executable, "-B", "-c", worker_code, barrier_dir, str(idx),
                                ),
                                stdin=subprocess.DEVNULL,
                                stdout=out_f,
                                stderr=err_f,
                                env=self._env(),
                                cwd=str(REPO_ROOT),
                                start_new_session=True,
                            ))
                    deadline = time.monotonic() + 30.0
                    while any(p.poll() is None for p in procs) and time.monotonic() < deadline:
                        time.sleep(0.02)
                    timed_out = any(p.poll() is None for p in procs)
                finally:
                    with defer_termination():
                        stop_err: BaseException | None = None
                        try:
                            for p in procs:
                                try:
                                    stop_unreaped_proc(p)
                                except BaseException as exc:
                                    if stop_err is None:
                                        stop_err = exc
                        finally:
                            leaked = snapshot_and_drain_descendants()
                        if stop_err is not None:
                            raise stop_err
                stdouts = [read_temp(fh) for fh in out_files]
                stderrs = [read_temp(fh) for fh in err_files]

            self.assertFalse(timed_out, f"concurrent Xvfb workers timed out; stderrs={stderrs!r}")
            self.assertEqual((leaked, leaked_xvfb_dirs(xvfb_parent)), ([], []))
            displays: list[str] = []
            for idx, p in enumerate(procs):
                self.assertEqual(p.returncode, 0, f"worker {idx} failed: stderr={stderrs[idx]!r}")
                info = json.loads(stdouts[idx])
                displays.append(info["display"])
                assert_socket_gone_or_replaced(info["sock_path"], info["sock_dev"], info["sock_ino"])
            self.assertEqual(len(set(displays)), 4, displays)

    def test_signal_teardown_and_detached_grandchildren(self) -> None:
        spawn_code = FIND_XVFB_SNIPPET + WAIT_STOPPED_SNIPPET + textwrap.dedent(r"""
            import json, os, signal, subprocess, sys, time
            det_ign_code, ign_ready, term_seen, ready_f, sock_f, mode = sys.argv[1:7]
            xvfb_pid, _ = find_xvfb_pid(os.environ["XAUTHORITY"].encode())
            if xvfb_pid is None:
                raise SystemExit("Xvfb pid not found")
            sock = f"/tmp/.X11-unix/X{os.environ['DISPLAY'].lstrip(':')}"; sst = os.lstat(sock)
            with open(sock_f, "w", encoding="utf-8") as sf:
                json.dump({"sock_path": sock, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino}, sf)
            devnull = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
            det_ign = subprocess.Popen([sys.executable, "-B", "-c", det_ign_code, ign_ready, term_seen], **devnull)
            det_stop = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(60)"], **devnull)
            dl = time.monotonic() + 10.0
            while not os.path.isfile(ign_ready) and time.monotonic() < dl:
                time.sleep(0.01)
            if not os.path.isfile(ign_ready):
                raise SystemExit("det_ign never armed SIGTERM handler")
            os.kill(det_stop.pid, signal.SIGSTOP)
            wait_until_stopped(det_stop.pid)
            if mode == "exit":
                os._exit(0)
            tmp = ready_f + ".tmp"
            with open(tmp, "w", encoding="utf-8") as rf:
                rf.write(f"{os.getpid()} {det_ign.pid} {det_stop.pid} {xvfb_pid}\n")
            os.replace(tmp, ready_f)
            time.sleep(60)
        """)
        for label, sig in (("SIGTERM", signal.SIGTERM), ("SIGINT", signal.SIGINT), ("normal-exit", None)):
            with self.subTest(case=label), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
                xvfb_parent, ign_ready, term_seen, ready_f, sock_f = (
                    os.path.join(td, n) for n in ("xvfb", "ign-ready", "term-seen", "ready", "sock.json")
                )
                os.mkdir(xvfb_parent)
                res = self._run_smoke(
                    "xvfb", "--dir", xvfb_parent, "--screen", "320x240x24", "--",
                    sys.executable, "-B", "-c", spawn_code,
                    _IDEMPOTENT_TERM_MARKER_CODE, ign_ready, term_seen, ready_f, sock_f,
                    "exit" if sig is None else "wait",
                    timeout_s=20.0,
                    signal_on_ready=(ready_f, sig) if sig is not None else None,
                    ready_timeout_s=10.0,
                )
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0 if sig is None else 128 + sig, False, []), res)
                self.assertEqual(res.stderr, "", res)
                self.assertEqual(leaked_xvfb_dirs(xvfb_parent), [])
                self.assertTrue(os.path.isfile(ign_ready) and os.path.isfile(term_seen))
                if sig is not None:
                    self.assertEqual(len(Path(ready_f).read_text(encoding="utf-8").split()), 4)
                sinfo = json.loads(Path(sock_f).read_text(encoding="utf-8"))
                assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

        with self.subTest(case="sigterm_during_drain_subreaper"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            xvfb_parent, ign_ready, drain_term_seen, sock_f = (
                os.path.join(td, n) for n in ("xvfb", "ign-ready", "drain-term-seen", "sock.json")
            )
            os.mkdir(xvfb_parent)
            drain_spawn_code = textwrap.dedent("""
                import json, os, subprocess, sys, time
                sock = f"/tmp/.X11-unix/X{os.environ['DISPLAY'].lstrip(':')}"; sst = os.lstat(sock)
                with open(sys.argv[4], "w", encoding="utf-8") as sf:
                    json.dump({"sock_path": sock, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino}, sf)
                _detached = subprocess.Popen(
                    [sys.executable, "-B", "-c", sys.argv[1], sys.argv[2], sys.argv[3]],
                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    start_new_session=True,
                )
                dl = time.monotonic() + 10.0
                while not os.path.isfile(sys.argv[2]) and time.monotonic() < dl:
                    time.sleep(0.01)
                if not os.path.isfile(sys.argv[2]):
                    raise SystemExit("detached grandchild never armed SIGTERM handler")
                os._exit(0)
            """)
            res = self._run_smoke(
                "xvfb", "--dir", xvfb_parent, "--screen", "320x240x24", "--",
                sys.executable, "-B", "-c", drain_spawn_code,
                _IDEMPOTENT_TERM_MARKER_CODE, ign_ready, drain_term_seen, sock_f,
                timeout_s=20.0,
                signal_on_ready=(drain_term_seen, signal.SIGTERM),
                ready_timeout_s=10.0,
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (128 + signal.SIGTERM, False, []), res)
            self.assertEqual(res.stderr, "", res)
            self.assertEqual(leaked_xvfb_dirs(xvfb_parent), [])
            self.assertTrue(os.path.isfile(drain_term_seen))
            sinfo = json.loads(Path(sock_f).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

    def test_inherited_sigchld_sig_ign_restored(self) -> None:
        wrapper = (
            "import os, signal, sys; signal.signal(signal.SIGCHLD, signal.SIG_IGN); "
            "os.execv(sys.executable, [sys.executable, *sys.argv[1:]])"
        )
        probe = run_cli(
            [
                sys.executable, "-B", "-c", wrapper, "-B", "-c",
                "import signal; print(int(signal.getsignal(signal.SIGCHLD) == signal.SIG_IGN))",
            ],
            env=self._env(),
            timeout_s=10.0,
        )
        self.assertEqual((probe.returncode, probe.timed_out, probe.leaked_pids, probe.stdout.strip()), (0, False, [], "1"), probe)
        self.assertEqual(signal.getsignal(signal.SIGCHLD), signal.SIG_DFL)

        child_code = textwrap.dedent("""
            import json, os, signal, subprocess, sys
            if signal.getsignal(signal.SIGCHLD) != signal.SIG_DFL:
                raise SystemExit("SIGCHLD was not restored to SIG_DFL")
            sock = f"/tmp/.X11-unix/X{os.environ['DISPLAY'].lstrip(':')}"; sst = os.lstat(sock)
            with open(sys.argv[1], "w", encoding="utf-8") as sf:
                json.dump({"sock_path": sock, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino}, sf)
            _detached = subprocess.Popen(
                [sys.executable, "-B", "-c", "import time; time.sleep(60)"],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
            )
            os._exit(42)
        """)
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            xvfb_parent, sock_f = os.path.join(td, "xvfb"), os.path.join(td, "sock.json")
            os.mkdir(xvfb_parent)
            res = run_cli(
                [
                    sys.executable, "-B", "-c", wrapper, "-B", SMOKE_RUN,
                    "xvfb", "--dir", xvfb_parent, "--screen", "320x240x24", "--",
                    sys.executable, "-B", "-c", child_code, sock_f,
                ],
                env=self._env(),
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (42, False, []), res)
            self.assertEqual(res.stderr, "", res)
            self.assertEqual(leaked_xvfb_dirs(xvfb_parent), [])
            sinfo = json.loads(Path(sock_f).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

    def test_timeout_maps_to_124_for_command_and_xvfb_startup(self) -> None:
        with self.subTest(phase="command"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            xvfb_parent, sock_f, term_f = (os.path.join(td, n) for n in ("xvfb", "sock.json", "term-seen"))
            os.mkdir(xvfb_parent)
            to_code = textwrap.dedent("""
                import json, os, signal, sys, time
                signaled = False
                def _on_term(_sig, _frame):
                    global signaled
                    if signaled:
                        return
                    signaled = True
                    fd = os.open(sys.argv[2], os.O_CREAT | os.O_WRONLY, 0o600)
                    os.close(fd)
                signal.signal(signal.SIGTERM, _on_term)
                sock = f"/tmp/.X11-unix/X{os.environ['DISPLAY'].lstrip(':')}"; sst = os.lstat(sock)
                with open(sys.argv[1], "w", encoding="utf-8") as sf:
                    json.dump({"sock_path": sock, "sock_dev": sst.st_dev, "sock_ino": sst.st_ino}, sf)
                while True:
                    time.sleep(1)
            """)
            # The limit covers the display's start and the command's too, which a busy host makes long: a command that
            # was stopped before it was ready says nothing about how it is stopped, so it gets a longer limit. Each
            # limit has to last its time, or one that fires too early would pass as a busy host.
            for limit_s in (1.2, 5.0, 25.0):
                Path(term_f).unlink(missing_ok=True)
                start_s = time.monotonic()
                res = self._run_smoke(
                    "xvfb", "--dir", xvfb_parent, "--timeout", str(limit_s), "--",
                    sys.executable, "-B", "-c", to_code, sock_f, term_f,
                    timeout_s=limit_s + 20.0,
                )
                self.assertGreaterEqual(time.monotonic() - start_s, limit_s, res)
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (124, False, []), res)
                self.assertIn("timed out", res.stderr)
                self.assertEqual(leaked_xvfb_dirs(xvfb_parent), [])
                if os.path.isfile(sock_f):
                    break
            self.assertTrue(os.path.isfile(sock_f), "the command was never ready before its limit")
            self.assertTrue(os.path.isfile(term_f), "the command was stopped without a SIGTERM it could see")
            sinfo = json.loads(Path(sock_f).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

        with self.subTest(phase="xvfb_startup_timeout"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            fake_bin, xvfb_parent, pid_f = (os.path.join(td, n) for n in ("fake-bin", "xvfb", "pid"))
            os.mkdir(fake_bin)
            os.mkdir(xvfb_parent)
            fake_xvfb = os.path.join(fake_bin, "Xvfb")
            Path(fake_xvfb).write_text('#!/bin/sh\necho "$$" > "$FAKE_XVFB_PID_FILE"\nexec sleep 60\n', encoding="utf-8")
            os.chmod(fake_xvfb, 0o755)
            Path(pid_f).touch()
            # As above, for a fake display that had not started; under the 15 s that the tool itself gives a display.
            for limit_s in (0.8, 4.0, 12.0):
                start_s = time.monotonic()
                res = self._run_smoke(
                    "xvfb", "--dir", xvfb_parent, "--timeout", str(limit_s), "--", "true",
                    env=self._env({"FAKE_XVFB_PID_FILE": pid_f}, extra_bin=fake_bin),
                    timeout_s=limit_s + 20.0,
                )
                self.assertGreaterEqual(time.monotonic() - start_s, limit_s, res)
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (124, False, []), res)
                self.assertIn("timed out", res.stderr)
                self.assertEqual(leaked_xvfb_dirs(xvfb_parent), [])
                if Path(pid_f).read_text(encoding="utf-8").split():
                    break
            self.assertEqual(len(Path(pid_f).read_text(encoding="utf-8").split()), 1)

        with self.subTest(phase="xvfb_startup_crash"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            crash_bin, xvfb_parent = os.path.join(td, "crash-bin"), os.path.join(td, "xvfb")
            os.mkdir(crash_bin)
            os.mkdir(xvfb_parent)
            crash_xvfb = os.path.join(crash_bin, "Xvfb")
            Path(crash_xvfb).write_text("#!/bin/sh\necho 'fake xvfb boom' >&2\nexit 1\n", encoding="utf-8")
            os.chmod(crash_xvfb, 0o755)
            res = self._run_smoke(
                "xvfb", "--dir", xvfb_parent, "--timeout", "5.0", "--", "true",
                env=self._env(extra_bin=crash_bin),
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
            self.assertIn("fake xvfb boom", res.stderr)
            self.assertEqual(leaked_xvfb_dirs(xvfb_parent), [])

    def test_teardown_pgid_wait_is_strictly_bounded(self) -> None:
        spec = importlib.util.spec_from_file_location("_smoke_run_unit_under_test", SMOKE_RUN)
        if spec is None or spec.loader is None:
            self.fail(f"failed to create module spec for {SMOKE_RUN}")
        mod = importlib.util.module_from_spec(spec)
        with mock.patch.object(sys, "dont_write_bytecode", True):
            spec.loader.exec_module(mod)
        self.assertEqual(mod.__all__, [])

        class _StubProc:
            def __init__(self, pid: int, *, wait_rc: int | None = None) -> None:
                self.pid, self.returncode, self.wait_rc = pid, None, wait_rc
                self.wait_timeouts: list[float | None] = []

            def wait(self, timeout: float | None = None) -> int:
                self.wait_timeouts.append(timeout)
                if timeout is None:
                    raise AssertionError("proc.wait called with unbounded timeout=None")
                if self.wait_rc is None:
                    raise subprocess.TimeoutExpired(cmd=["stub"], timeout=timeout)
                self.returncode = self.wait_rc
                return self.wait_rc

        with self.subTest(case="surviving_leader"):
            proc = _StubProc(424242, wait_rc=None)
            with mock.patch.object(mod, "_pgid_alive", return_value=True), mock.patch.object(mod.os, "killpg") as killpg_mock:
                t0 = time.monotonic()
                rc = mod._teardown_pgid(proc, terminate=True, grace_s=0.04, kill_grace_s=0.04)
                elapsed = time.monotonic() - t0
            self.assertEqual((rc, proc.wait_timeouts), (1, [0.0]))
            self.assertLess(elapsed, 1.0)
            self.assertTrue(all(t is not None and math.isfinite(t) for t in proc.wait_timeouts))
            kill_calls = [c.args for c in killpg_mock.call_args_list]
            self.assertTrue(kill_calls and all(pid == proc.pid for pid, _ in kill_calls))
            pairs = list(zip(kill_calls, kill_calls[1:]))
            self.assertIn(((proc.pid, signal.SIGCONT), (proc.pid, signal.SIGTERM)), pairs)
            self.assertIn(((proc.pid, signal.SIGCONT), (proc.pid, signal.SIGKILL)), pairs)
            sigs = [sig for _, sig in kill_calls]
            self.assertLess(sigs.index(signal.SIGTERM), sigs.index(signal.SIGKILL))

        with self.subTest(case="dead_pgid_stuck_wait"):
            proc = _StubProc(424243, wait_rc=None)
            with mock.patch.object(mod, "_pgid_alive", return_value=False), mock.patch.object(mod.os, "killpg") as killpg_mock:
                t0 = time.monotonic()
                rc = mod._teardown_pgid(proc, terminate=False, grace_s=0.04, kill_grace_s=0.04)
                elapsed = time.monotonic() - t0
            self.assertEqual((rc, proc.wait_timeouts), (1, [0.04]))
            self.assertLess(elapsed, 1.0)
            killpg_mock.assert_not_called()

        for raw_rc, expected_rc in ((-signal.SIGTERM, 128 + signal.SIGTERM), (42, 42)):
            with self.subTest(case="normal_exit", raw_rc=raw_rc):
                proc = _StubProc(424244, wait_rc=raw_rc)
                with mock.patch.object(mod, "_pgid_alive", return_value=False), mock.patch.object(mod.os, "killpg") as killpg_mock:
                    rc = mod._teardown_pgid(proc, terminate=False, grace_s=0.04, kill_grace_s=0.04)
                self.assertEqual((rc, proc.wait_timeouts), (expected_rc, [0.04]))
                killpg_mock.assert_not_called()

        with self.subTest(case="run_cmd_no_redundant_teardown"):
            proc = _StubProc(424245, wait_rc=None)
            cancel = mod._CancelState()
            try:
                with (
                    mock.patch.object(mod.subprocess, "Popen", return_value=proc),
                    mock.patch.object(mod, "_wait_process", return_value=(False, True)),
                    mock.patch.object(mod, "_teardown_pgid", return_value=1) as teardown_mock,
                ):
                    res = mod._run_cmd(["stub"], env={}, cancel=cancel, deadline=time.monotonic() + 10.0)
            finally:
                cancel.close()
            self.assertEqual(res, (mod._TIMEOUT_EXIT_CODE, False, True, "timed out"))
            self.assertIsNone(proc.returncode)
            teardown_mock.assert_called_once_with(proc, terminate=True)

        for drain_survivors in ([], [999999]):
            with self.subTest(case="run_managed_signal_during_drain", survivors=drain_survivors):
                prev_term = signal.getsignal(signal.SIGTERM)
                prev_int = signal.getsignal(signal.SIGINT)
                captured: list[object] = []

                def _body(cancel: object) -> int:
                    captured.append(cancel)
                    return 0

                def _fake_drain() -> list[int]:
                    captured[0].on_signal(signal.SIGINT, None)  # type: ignore[attr-defined]
                    return list(drain_survivors)

                stderr_buf = mock.MagicMock()
                with (
                    mock.patch.object(mod, "_drain_subreaper", side_effect=_fake_drain),
                    mock.patch.object(mod.sys, "stderr", stderr_buf),
                ):
                    rc = mod._run_managed(_body)
                self.assertEqual(rc, 128 + signal.SIGINT)
                self.assertIs(signal.getsignal(signal.SIGTERM), prev_term)
                self.assertIs(signal.getsignal(signal.SIGINT), prev_int)
                if drain_survivors:
                    stderr_buf.write.assert_called()
                    self.assertIn("999999", "".join(c.args[0] for c in stderr_buf.write.call_args_list))
                else:
                    stderr_buf.write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
