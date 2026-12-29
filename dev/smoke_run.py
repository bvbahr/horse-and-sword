#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""Isolated-Xvfb CLI runner for headless Linux smoke checks (D-I6WPQ446W2MWBGAS).

Replaces Bash trap-eval deferral and procps/ps queries so concurrent smoke runs
cannot leak displays, auth cookies, or stopped/detached descendants on timeouts
or signals.
"""

from __future__ import annotations

from collections.abc import Callable
from contextlib import suppress
import ctypes
import errno
import math
import os
import re
import secrets
import select
import signal
import stat
import struct
import subprocess
import sys
import tempfile
import time

__all__: list[str] = []

_PR_SET_CHILD_SUBREAPER = 36
_DEFAULT_SCREEN = "1280x1024x24"
_XVFB_START_TIMEOUT_S = 15.0
_TERM_GRACE_S = 2.0
_KILL_GRACE_S = 2.0
_TIMEOUT_EXIT_CODE = 124
_DEAD_STATES = frozenset(("Z", "X", "x"))

_SCREEN_RE = re.compile(r"\A([0-9]+)x([0-9]+)x([0-9]+)\Z", re.ASCII)
_UINT_RE = re.compile(r"\A[0-9]+\Z", re.ASCII)
_XVFB_USAGE = "usage:\n  smoke_run.py xvfb [--dir DIR] [--screen WxHxD] [--timeout S] -- CMD...\n"


class _CliError(Exception):
    """Invalid CLI invocation; exits 2 before any filesystem side effects."""


class _UserTimeoutError(Exception):
    """Caller-specified deadline expired before Xvfb finished starting."""


class _CancelState:
    def __init__(self) -> None:
        self.cancelled = False
        self.signal_num: int | None = None
        self.wake_r, self.wake_w = os.pipe()
        os.set_blocking(self.wake_r, False)
        os.set_blocking(self.wake_w, False)

    def on_signal(self, signum: int, _frame: object) -> None:
        if self.signal_num is None:
            self.signal_num = signum
        self.cancelled = True
        with suppress(OSError):
            os.write(self.wake_w, b"\x01")

    def close(self) -> None:
        for fd in (self.wake_r, self.wake_w):
            if fd >= 0:
                with suppress(OSError):
                    os.close(fd)
        self.wake_r = self.wake_w = -1


def _enable_subreaper() -> None:
    libc = ctypes.CDLL(None, use_errno=True)
    libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
    libc.prctl.restype = ctypes.c_int
    ctypes.set_errno(0)
    if libc.prctl(_PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0) != 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), "prctl(PR_SET_CHILD_SUBREAPER)")


def _iter_proc_stat() -> list[tuple[int, str, int, int]]:
    out: list[tuple[int, str, int, int]] = []
    with suppress(OSError):
        for name in os.listdir("/proc"):
            if name.isascii() and name.isdigit():
                with suppress(OSError, ValueError), open(f"/proc/{name}/stat", "rb") as f:
                    raw = f.read()
                    cols = raw[raw.rfind(b")") + 2 :].split() if b")" in raw else []
                    if len(cols) >= 3:
                        out.append((int(name), cols[0].decode("ascii", "replace"), int(cols[1]), int(cols[2])))
    return out


def _pgid_alive(pgid: int) -> bool:
    return any(pgrp == pgid and state not in _DEAD_STATES for _, state, _, pgrp in _iter_proc_stat())


def _leader_exited(pid: int) -> bool:
    """Keep the leader zombie pinned via WNOWAIT so its PGID cannot be reused mid-teardown."""
    try:
        return os.waitid(os.P_PID, pid, os.WEXITED | os.WNOWAIT | os.WNOHANG) is not None
    except ChildProcessError:
        return True


def _errno_exit_code(exc: OSError) -> int:
    return 127 if exc.errno == errno.ENOENT else (126 if exc.errno == errno.EACCES else 1)


def _teardown_pgid(
    proc: subprocess.Popen[bytes],
    *,
    terminate: bool,
    grace_s: float = _TERM_GRACE_S,
    kill_grace_s: float = _KILL_GRACE_S,
) -> int:
    if proc.returncode is not None:
        return (128 + (-proc.returncode)) if proc.returncode < 0 else proc.returncode
    pgid = proc.pid
    if terminate or _pgid_alive(pgid):
        for sig, dur, repeat in ((signal.SIGTERM, grace_s, False), (signal.SIGKILL, kill_grace_s, True)):
            deadline, sent = time.monotonic() + dur, False
            while not sent or (_pgid_alive(pgid) and time.monotonic() < deadline):
                if not sent or repeat:
                    for s in (signal.SIGCONT, sig):
                        with suppress(ProcessLookupError, PermissionError):
                            os.killpg(pgid, s)
                    sent = True
                if not _pgid_alive(pgid):
                    break
                rem = deadline - time.monotonic()
                if rem <= 0:
                    break
                time.sleep(min(0.02, rem))
            if not _pgid_alive(pgid):
                break
    reap_timeout = 0.0 if _pgid_alive(pgid) else max(0.0, kill_grace_s)
    try:
        rc = proc.wait(timeout=reap_timeout)
    except subprocess.TimeoutExpired:
        return 1
    return (128 + (-rc)) if rc < 0 else rc


def _drain_subreaper(grace_s: float = _TERM_GRACE_S) -> list[int]:
    """Reap reparented descendants until ECHILD so no orphan outlives the CLI."""
    my_pid, my_pgid = os.getpid(), os.getpgrp()

    def _reap_ready() -> bool:
        while True:
            try:
                if os.waitpid(-1, os.WNOHANG)[0] == 0:
                    return False
            except ChildProcessError:
                return True

    if _reap_ready():
        return []
    term_seen: set[int] = set()
    for sig, dur, seen in ((signal.SIGTERM, grace_s, term_seen), (signal.SIGKILL, _KILL_GRACE_S, None)):
        deadline, tried = time.monotonic() + dur, False
        while not tried or time.monotonic() < deadline:
            tried = True
            for pid, state, ppid, pgrp in _iter_proc_stat():
                if ppid != my_pid or state in _DEAD_STATES or (seen is not None and pid in seen):
                    continue
                if seen is not None:
                    seen.add(pid)
                for s in (signal.SIGCONT, sig):
                    if pgrp > 0 and pgrp != my_pgid:
                        with suppress(ProcessLookupError, PermissionError):
                            os.killpg(pgrp, s)
                    with suppress(ProcessLookupError, PermissionError):
                        os.kill(pid, s)
            if _reap_ready():
                return []
            if time.monotonic() < deadline:
                time.sleep(0.02)
    if _reap_ready():
        return []
    survivors = sorted(pid for pid, _, ppid, _ in _iter_proc_stat() if ppid == my_pid)
    return survivors if survivors else [-1]


def _run_managed(fn: Callable[[_CancelState], int]) -> int:
    cancel = _CancelState()
    old_int = signal.signal(signal.SIGINT, cancel.on_signal)
    old_term = signal.signal(signal.SIGTERM, cancel.on_signal)
    rc = 1
    survivors: list[int] = []
    try:
        rc = fn(cancel)
    finally:
        try:
            survivors = _drain_subreaper()
        finally:
            signal.signal(signal.SIGINT, old_int)
            signal.signal(signal.SIGTERM, old_term)
            cancel.close()
        if survivors:
            pids = ", ".join(str(p) for p in survivors if p > 0) or "unknown"
            sys.stderr.write(f"smoke_run: incomplete descendant cleanup; surviving child PIDs: {pids}\n")
            sys.stderr.flush()
    if cancel.signal_num is not None:
        return 128 + cancel.signal_num
    return (rc if rc != 0 else 1) if survivors else rc


def _wait_process(proc: subprocess.Popen[bytes], cancel: _CancelState, deadline: float | None) -> tuple[bool, bool]:
    while True:
        if _leader_exited(proc.pid):
            return True, False
        if cancel.cancelled:
            return False, False
        slice_s = 0.02
        if deadline is not None:
            if (rem := deadline - time.monotonic()) <= 0:
                return False, True
            slice_s = min(slice_s, rem)
        with suppress(InterruptedError):
            select.select([cancel.wake_r], [], [], slice_s)


def _open_dir_nofollow(target: str, *, dir_fd: int | None = None) -> int:
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    try:
        return os.open(target, flags, dir_fd=dir_fd)
    except PermissionError:
        st = os.lstat(target, dir_fd=dir_fd)
        if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
            raise OSError(errno.ELOOP, "refusing to remove symlink or non-directory", target) from None
        os.chmod(target, 0o700, dir_fd=dir_fd)
        return os.open(target, flags, dir_fd=dir_fd)


def _safe_rmtree_private(path: str) -> None:
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return
    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
        raise OSError(errno.ELOOP, "refusing to remove symlink or non-directory", path)

    def _clear(dfd: int) -> None:
        with suppress(OSError):
            os.fchmod(dfd, 0o700)
        for name in os.listdir(dfd):
            if stat.S_ISDIR(os.lstat(name, dir_fd=dfd).st_mode):
                sub = _open_dir_nofollow(name, dir_fd=dfd)
                try:
                    _clear(sub)
                finally:
                    os.close(sub)
                os.rmdir(name, dir_fd=dfd)
            else:
                os.unlink(name, dir_fd=dfd)

    dfd = _open_dir_nofollow(path)
    try:
        _clear(dfd)
    finally:
        os.close(dfd)
    os.rmdir(path)


def _read_err_tail(path: str, max_bytes: int = 4096) -> str:
    with suppress(OSError):
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
        try:
            st = os.fstat(fd)
            if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_size == 0:
                return ""
            os.set_blocking(fd, True)
            with os.fdopen(fd, "rb") as f:
                fd = -1
                if st.st_size > max_bytes:
                    f.seek(st.st_size - max_bytes)
                return f.read(max_bytes).decode("utf-8", errors="replace").strip()
        finally:
            if fd >= 0:
                os.close(fd)
    return ""


def _start_xvfb(
    parent_dir: str | None, screen: str, cancel: _CancelState, user_deadline: float | None
) -> tuple[str, str, str, subprocess.Popen[bytes]]:
    priv_dir = tempfile.mkdtemp(prefix="smoke-xvfb-", dir=parent_dir)
    xvfb_proc: subprocess.Popen[bytes] | None = None
    afd = r_fd = w_fd = err_fd = -1
    try:
        os.chmod(priv_dir, 0o700)
        st = os.lstat(priv_dir)
        if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode) or stat.S_IMODE(st.st_mode) != 0o700:
            raise RuntimeError(f"failed to enforce 0700 mode on private dir {priv_dir}")
        cookie, proto = secrets.token_bytes(16), b"MIT-MAGIC-COOKIE-1"
        payload = struct.pack(">HHHH", 0xFFFF, 0, 0, len(proto)) + proto + struct.pack(">H", len(cookie)) + cookie
        auth_path, err_path = os.path.join(priv_dir, "Xauthority"), os.path.join(priv_dir, "xvfb.log")
        afd = os.open(auth_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC, 0o600)
        os.fchmod(afd, 0o600)
        with os.fdopen(afd, "wb") as af:
            afd = -1
            af.write(payload)

        err_fd = os.open(err_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC, 0o600)
        os.fchmod(err_fd, 0o600)
        r_fd, w_fd = os.pipe()
        os.set_blocking(r_fd, False)
        if user_deadline is not None and time.monotonic() >= user_deadline:
            raise _UserTimeoutError("timed out while starting Xvfb")
        xvfb_proc = subprocess.Popen(
            ["Xvfb", "-displayfd", str(w_fd), "-auth", auth_path, "-nolisten", "tcp", "-noreset", "-screen", "0", screen],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=err_fd,
            pass_fds=(w_fd,),
            start_new_session=True,
            close_fds=True,
        )
        os.close(w_fd)
        w_fd = -1
        os.close(err_fd)
        err_fd = -1

        def _err(msg: str) -> RuntimeError:
            tail = _read_err_tail(err_path)
            return RuntimeError(f"{msg}: {tail}" if tail else msg)

        internal_deadline = time.monotonic() + _XVFB_START_TIMEOUT_S
        wait_deadline = min(internal_deadline, user_deadline) if user_deadline is not None else internal_deadline
        buf = bytearray()
        while b"\n" not in buf:
            if cancel.cancelled:
                raise RuntimeError("cancelled while waiting for Xvfb display")
            if (rem := wait_deadline - time.monotonic()) <= 0:
                if user_deadline is not None and time.monotonic() >= user_deadline:
                    raise _UserTimeoutError("timed out while starting Xvfb")
                raise _err(f"Xvfb did not report display within {_XVFB_START_TIMEOUT_S:.1f}s")
            try:
                ready, _, _ = select.select([r_fd, cancel.wake_r], [], [], min(0.05, rem))
            except InterruptedError:
                continue
            if cancel.cancelled:
                raise RuntimeError("cancelled while waiting for Xvfb display")
            if r_fd in ready:
                chunk: bytes | None = None
                with suppress(BlockingIOError):
                    chunk = os.read(r_fd, 64)
                if chunk == b"":
                    raise _err("Xvfb exited before reporting display")
                if chunk:
                    buf.extend(chunk)
                    if len(buf) > 64:
                        raise RuntimeError("Xvfb wrote unexpectedly long displayfd output")
            elif _leader_exited(xvfb_proc.pid):
                raise _err("Xvfb exited early before reporting display")

        disp = buf.split(b"\n", 1)[0].decode("ascii", "strict").strip()
        if not _UINT_RE.fullmatch(disp):
            raise RuntimeError(f"Xvfb returned invalid display number: {disp!r}")
        if _leader_exited(xvfb_proc.pid):
            raise _err(f"Xvfb exited immediately after reporting :{disp}")
        return priv_dir, auth_path, f":{disp}", xvfb_proc
    except BaseException:
        try:
            if xvfb_proc is not None:
                _teardown_pgid(xvfb_proc, terminate=True)
        finally:
            _safe_rmtree_private(priv_dir)
        raise
    finally:
        for fd in (afd, r_fd, w_fd, err_fd):
            if fd >= 0:
                with suppress(OSError):
                    os.close(fd)


def _run_cmd(
    cmd: list[str], *, env: dict[str, str], cancel: _CancelState, deadline: float | None
) -> tuple[int, bool, bool, str]:
    if cancel.cancelled:
        return 1, True, False, "cancelled"
    if deadline is not None and time.monotonic() >= deadline:
        return _TIMEOUT_EXIT_CODE, False, True, "timed out"
    proc: subprocess.Popen[bytes] | None = None
    torn_down = False
    try:
        proc = subprocess.Popen(cmd, env=env, start_new_session=True, close_fds=True)
        exited, timed_out = _wait_process(proc, cancel, deadline)
        was_cancelled = (not exited) and cancel.cancelled
        terminate = not exited
        exit_code = _teardown_pgid(proc, terminate=terminate)
        torn_down = terminate or (proc.returncode is not None)
        if was_cancelled:
            return exit_code, True, False, "cancelled"
        if timed_out:
            return _TIMEOUT_EXIT_CODE, False, True, "timed out"
        return exit_code, False, False, ""
    except OSError as exc:
        return _errno_exit_code(exc), False, False, f"failed to spawn command: {exc}"
    finally:
        if proc is not None and not torn_down and proc.returncode is None:
            _teardown_pgid(proc, terminate=True)


def _run_cmd_in_xvfb(
    cmd: list[str], *, parent_dir: str | None, screen: str, cancel: _CancelState, deadline: float | None
) -> tuple[int, bool, bool, str]:
    if deadline is not None and time.monotonic() >= deadline:
        return _TIMEOUT_EXIT_CODE, False, True, "timed out before Xvfb start"
    try:
        priv_dir, auth_path, display, xvfb_proc = _start_xvfb(parent_dir, screen, cancel, deadline)
    except _UserTimeoutError as exc:
        return _TIMEOUT_EXIT_CODE, False, True, str(exc)
    except Exception as exc:
        return (1, True, False, "cancelled") if cancel.cancelled else (1, False, False, str(exc))
    try:
        return _run_cmd(
            cmd, env={**os.environ, "DISPLAY": display, "XAUTHORITY": auth_path}, cancel=cancel, deadline=deadline
        )
    finally:
        try:
            _teardown_pgid(xvfb_proc, terminate=True)
        finally:
            _safe_rmtree_private(priv_dir)


def _req_str(val: object, label: str, *, allow_empty: bool = False) -> str:
    if not isinstance(val, str) or "\x00" in val or (not allow_empty and not val):
        raise _CliError(f"{label} must be a {'string' if allow_empty else 'non-empty string'} without NUL bytes")
    return val


def _validate_screen(raw: object, label: str = "--screen") -> str:
    s = _req_str(raw, label)
    m = _SCREEN_RE.fullmatch(s)
    if m is None or any(len(g) > 10 for g in m.groups()):
        raise _CliError(f"invalid {label} {s[:64]!r}: expected WxHxD with positive integers")
    try:
        dims = [int(g) for g in m.groups()]
    except ValueError as exc:
        raise _CliError(f"invalid {label} {s[:64]!r}: expected WxHxD with positive integers") from exc
    if any(d <= 0 for d in dims):
        raise _CliError(f"invalid {label} {s!r}: expected WxHxD with positive integers")
    return s


def _validate_timeout(raw: object, label: str = "--timeout") -> float:
    if isinstance(raw, bool) or not isinstance(raw, str):
        raise _CliError(f"{label} must be a positive finite number")
    s = _req_str(raw, label)
    if not s.isascii() or s != s.strip() or "_" in s or len(s) > 128:
        raise _CliError(f"invalid {label} {s[:64]!r}: expected positive finite number")
    try:
        val = float(s)
    except (ValueError, OverflowError) as exc:
        raise _CliError(f"invalid {label} {s[:64]!r}: expected positive finite number") from exc
    if not math.isfinite(val) or val <= 0:
        raise _CliError(f"invalid {label} {s!r}: must be positive and finite")
    return val


def _parse_opts(args: list[str], allowed: frozenset[str]) -> tuple[dict[str, str], list[str]]:
    opts: dict[str, str] = {}
    i = 0
    while i < len(args):
        tok = _req_str(args[i], "argument", allow_empty=True)
        if tok == "--":
            return opts, args[i + 1 :]
        if not tok.startswith("-"):
            raise _CliError("xvfb requires '--' before command")
        if "=" in tok:
            flag, val = tok.split("=", 1)
            i += 1
            if flag not in allowed or flag in opts:
                raise _CliError(f"{'duplicate' if flag in opts else 'unknown'} option for xvfb: {flag!r}")
        else:
            flag = tok
            if flag not in allowed or flag in opts:
                raise _CliError(f"{'duplicate' if flag in opts else 'unknown'} option for xvfb: {flag!r}")
            if i + 1 >= len(args):
                raise _CliError(f"missing value for {flag!r}")
            val = args[i + 1]
            i += 2
        opts[flag] = _req_str(val, flag, allow_empty=True)
    raise _CliError("xvfb requires '--' followed by a non-empty command")


def _parse_xvfb(args: list[str]) -> tuple[str | None, str, float | None, list[str]]:
    opts, rest = _parse_opts(args, frozenset(("--dir", "--screen", "--timeout")))
    parent_dir: str | None = None
    if "--dir" in opts:
        d = _req_str(opts["--dir"], "--dir")
        if not os.path.isdir(d):
            raise _CliError(f"--dir {d!r} must be an existing directory")
        parent_dir = os.path.realpath(d)
    screen = _validate_screen(opts["--screen"]) if "--screen" in opts else _DEFAULT_SCREEN
    timeout = _validate_timeout(opts["--timeout"]) if "--timeout" in opts else None
    cmd = [_req_str(a, "command argument", allow_empty=(idx > 0)) for idx, a in enumerate(rest)]
    if not cmd:
        raise _CliError("xvfb requires a non-empty command")
    return parent_dir, screen, timeout, cmd


def _cmd_xvfb(parent_dir: str | None, screen: str, timeout: float | None, cmd: list[str]) -> int:
    def _body(cancel: _CancelState) -> int:
        deadline = (time.monotonic() + timeout) if timeout is not None else None
        rc, was_cancelled, timed_out, err = _run_cmd_in_xvfb(
            cmd, parent_dir=parent_dir, screen=screen, cancel=cancel, deadline=deadline
        )
        if cancel.signal_num is not None:
            return 128 + cancel.signal_num
        if was_cancelled:
            return 1
        if timed_out:
            sys.stderr.write(f"smoke_run xvfb: timed out after {timeout}s\n")
            return _TIMEOUT_EXIT_CODE
        if err:
            sys.stderr.write(f"smoke_run xvfb: {err}\n")
        return rc

    return _run_managed(_body)


def main(argv: list[str] | None = None) -> int:
    if hasattr(signal, "SIGCHLD"):
        signal.signal(signal.SIGCHLD, signal.SIG_DFL)
    if sys.platform == "linux":
        try:
            _enable_subreaper()
        except OSError as exc:
            sys.stderr.write(f"smoke_run: failed to enable Linux subreaper: {exc}\n")
            return 1
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        for arg in args:
            _req_str(arg, "argument", allow_empty=True)
        if not args:
            raise _CliError("usage: smoke_run.py xvfb [--dir DIR] [--screen WxHxD] [--timeout S] -- CMD...")
        sub = _req_str(args[0], "subcommand")
        if sub in ("-h", "--help"):
            sys.stdout.write(_XVFB_USAGE)
            return 0
        if sub != "xvfb":
            raise _CliError(f"unknown subcommand: {sub!r}")
        parent_dir, screen, timeout, cmd = _parse_xvfb(args[1:])
    except _CliError as exc:
        sys.stderr.write(f"smoke_run: {exc}\n")
        return 2
    if sys.platform != "linux":
        sys.stderr.write("smoke_run: Linux is required (PR_SET_CHILD_SUBREAPER / Xvfb)\n")
        return 1
    return _cmd_xvfb(parent_dir, screen, timeout, cmd)


if __name__ == "__main__":
    raise SystemExit(main())
