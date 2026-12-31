#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""Strictly CLI-only isolated-Xvfb and bounded parallel smoke runner (D-I6WPQ446W2MWBGAS).

Replaces Bash trap-eval deferral and procps/ps queries so concurrent smoke runs
cannot leak displays, auth cookies, ephemeral servers, or stopped/detached
descendants on failures, timeouts, or signals.
"""

from __future__ import annotations

from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from contextlib import suppress
import ctypes
import errno
import json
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
import threading
import time
from typing import TextIO

__all__: list[str] = []

_PR_SET_CHILD_SUBREAPER = 36
_DEFAULT_SCREEN = "1280x1024x24"
_XVFB_START_TIMEOUT_S = 15.0
_SERVER_START_TIMEOUT_S = 60.0
_TERM_GRACE_S = 2.0
_SERVER_TERM_GRACE_S = 5.0
_KILL_GRACE_S = 2.0
_DIAG_MAX_BYTES = 65536
_SERVER_LOG_CHUNK_BYTES = 8192
_SERVER_LOG_MAX_LINE_BYTES = 65536
_SERVER_LOG_CHUNKS_PER_POLL = 16
_MAX_JOBS = 1024
_TIMEOUT_EXIT_CODE = 124
_DEAD_STATES = frozenset(("Z", "X", "x"))

_SLUG_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z", re.ASCII)
_SCREEN_RE = re.compile(r"\A([0-9]+)x([0-9]+)x([0-9]+)\Z", re.ASCII)
_UINT_RE = re.compile(r"\A[0-9]+\Z", re.ASCII)
_SERVER_UP_RE = re.compile(r"server up: .* on [0-9.]+:([0-9]+)(?:[, \t\r]|$)")
# What an argument of a client command may be made from once its server is up, beside a string as it stands:
# "port_template", the text with {port} in it, and "printed_template", the first word the server printed on its standard
# output that begins with the text with {port} in it, which holds what only the server knows.
_ARG_TEMPLATES = ("port_template", "printed_template")
_PART_KEYS = frozenset({
    "name",
    "cmd",
    "server_cmd",
    "client_cmd",
    "xvfb",
    "screen",
    "env",
    "cwd",
    "expect_regex",
    "forbid_regex",
    "expect_server_regex",
    "fail_exit_code",
    "server_fail_exit_code",
    "timeout",
    "server_start_timeout",
})
_USAGE = (
    "usage:\n"
    "  smoke_run.py xvfb [--dir DIR] [--screen WxHxD] [--timeout S] -- CMD...\n"
    "  smoke_run.py exec [--timeout S] -- CMD...\n"
    "  smoke_run.py run --run-dir DIR [--jobs N] --manifest PATH|-\n"
)


class _CliError(Exception):
    """Invalid CLI invocation or manifest; exits 2 before any filesystem side effects."""


class _UserTimeoutError(Exception):
    """Caller-specified deadline expired before Xvfb finished starting."""


class _LogOpenError(OSError):
    """Failed to safely open or validate a log destination."""


class _Part:
    __slots__ = (
        "name",
        "cmd",
        "server_cmd",
        "client_cmd",
        "xvfb",
        "screen",
        "env",
        "cwd",
        "expect_regex",
        "forbid_regex",
        "expect_server_regex",
        "fail_exit_code",
        "server_fail_exit_code",
        "timeout",
        "server_start_timeout",
    )

    def __init__(
        self,
        *,
        name: str,
        cmd: tuple[str, ...] | None,
        server_cmd: tuple[str, ...] | None,
        client_cmd: tuple[tuple[str, str], ...] | None,
        xvfb: bool,
        screen: str,
        env: dict[str, str],
        cwd: str | None,
        expect_regex: re.Pattern[str] | None,
        forbid_regex: re.Pattern[str] | None,
        expect_server_regex: re.Pattern[str] | None,
        fail_exit_code: int | None,
        server_fail_exit_code: int | None,
        timeout: float | None,
        server_start_timeout: float,
    ) -> None:
        self.name = name
        self.cmd = cmd
        self.server_cmd = server_cmd
        self.client_cmd = client_cmd
        self.xvfb = xvfb
        self.screen = screen
        self.env = env
        self.cwd = cwd
        self.expect_regex = expect_regex
        self.forbid_regex = forbid_regex
        self.expect_server_regex = expect_server_regex
        self.fail_exit_code = fail_exit_code
        self.server_fail_exit_code = server_fail_exit_code
        self.timeout = timeout
        self.server_start_timeout = server_start_timeout


class _PartResult:
    __slots__ = ("name", "status", "exit_code", "reason", "duration_s", "log_path", "server_log_path", "started")

    def __init__(
        self,
        name: str,
        status: str,
        exit_code: int,
        reason: str,
        duration_s: float,
        log_path: str | None,
        server_log_path: str | None = None,
        *,
        started: bool = True,
    ) -> None:
        self.name = name
        self.status = status
        self.exit_code = exit_code
        self.reason = reason
        self.duration_s = duration_s
        self.log_path = log_path
        self.server_log_path = server_log_path
        self.started = started


class _CancelState:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.cancelled = False
        self.signal_num: int | None = None
        self.trigger_exit_code: int | None = None
        self.wake_r, self.wake_w = os.pipe()
        os.set_blocking(self.wake_r, False)
        os.set_blocking(self.wake_w, False)

    def _wake(self) -> None:
        with suppress(OSError):
            os.write(self.wake_w, b"\x01")

    def on_signal(self, signum: int, _frame: object) -> None:
        if self.signal_num is None:
            self.signal_num = signum
        self.cancelled = True
        self._wake()

    def fail(self, exit_code: int) -> None:
        with self._lock:
            if self.trigger_exit_code is None:
                self.trigger_exit_code = exit_code
            if not self.cancelled:
                self.cancelled = True
                self._wake()

    def close(self) -> None:
        for fd in (self.wake_r, self.wake_w):
            if fd >= 0:
                with suppress(OSError):
                    os.close(fd)
        self.wake_r = self.wake_w = -1


def _write_stream(stream: TextIO, msg: str) -> None:
    try:
        stream.write(msg)
    except UnicodeEncodeError:
        stream.write(msg.encode("utf-8", errors="backslashreplace").decode("utf-8"))


def _silence_broken_stream(stream: TextIO) -> None:
    """Redirect a broken stream's fd to /dev/null so interpreter shutdown flushes cleanly."""
    with suppress(OSError, ValueError, TypeError, AttributeError):
        fd = stream.fileno()
        if isinstance(fd, int) and fd >= 0:
            devnull = os.open(os.devnull, os.O_WRONLY | os.O_CLOEXEC)
            try:
                os.dup2(devnull, fd)
            finally:
                os.close(devnull)
            with suppress(OSError):
                stream.flush()


def _flush_stream_ignore_pipe(stream: TextIO) -> bool:
    try:
        stream.flush()
        return True
    except BrokenPipeError:
        _silence_broken_stream(stream)
        return False


def _write_err(msg: str) -> None:
    _write_stream(sys.stderr, msg)


def _enable_subreaper() -> None:
    libc = ctypes.CDLL(None, use_errno=True)
    libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
    libc.prctl.restype = ctypes.c_int
    ctypes.set_errno(0)
    if libc.prctl(_PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0) != 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), "prctl(PR_SET_CHILD_SUBREAPER)")


def _physical_core_count() -> int:
    allowed: set[int] | None = None
    with suppress(AttributeError, OSError):
        allowed = set(os.sched_getaffinity(0))

    def _txt(path: str) -> str:
        with suppress(OSError), open(path, encoding="ascii") as f:
            return f.read().strip()
        return ""

    sys_cpu = "/sys/devices/system/cpu"
    if os.path.isdir(sys_cpu):
        with suppress(OSError):
            cores = {
                (pkg, _txt(os.path.join(topo, "die_id")) or "0", core)
                for e in os.listdir(sys_cpu)
                if e.startswith("cpu")
                and e[3:].isascii()
                and e[3:].isdigit()
                and (allowed is None or int(e[3:]) in allowed)
                for topo in (os.path.join(sys_cpu, e, "topology"),)
                for pkg, core in (
                    (_txt(os.path.join(topo, "physical_package_id")), _txt(os.path.join(topo, "core_id"))),
                )
                if pkg and core
            }
            if cores:
                return len(cores)
    with suppress(OSError), open("/proc/cpuinfo", encoding="utf-8", errors="replace") as f:
        pairs: set[tuple[str, str]] = set()
        for blk in f.read().split("\n\n"):
            kv = {k.strip(): v.strip() for ln in blk.splitlines() if ":" in ln for k, v in (ln.split(":", 1),)}
            pid = (
                int(kv["processor"])
                if kv.get("processor", "").isascii() and kv.get("processor", "").isdigit()
                else None
            )
            if "physical id" in kv and "core id" in kv and (allowed is None or pid is None or pid in allowed):
                pairs.add((kv["physical id"], kv["core id"]))
        if pairs:
            return len(pairs)
    return len(allowed) if allowed else (os.cpu_count() or 1)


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
            try:
                sys.stderr.write(f"smoke_run: incomplete descendant cleanup; surviving child PIDs: {pids}\n")
                sys.stderr.flush()
            except BrokenPipeError:
                _silence_broken_stream(sys.stderr)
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


def _open_safe_log_fd(path: str) -> int:
    """Open a regular, single-link, non-symlink log destination without blocking on FIFOs."""
    try:
        try:
            return os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC, 0o644)
        except FileExistsError:
            pass
        fd = os.open(path, os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
        try:
            st = os.fstat(fd)
            if not stat.S_ISREG(st.st_mode):
                raise OSError(errno.EINVAL, "refusing non-regular log destination", path)
            if st.st_nlink != 1:
                raise OSError(errno.EMLINK, "refusing hard-linked log destination", path)
            os.ftruncate(fd, 0)
            os.set_blocking(fd, True)
            return fd
        except BaseException:
            os.close(fd)
            raise
    except OSError as exc:
        raise _LogOpenError(exc.errno, exc.strerror or str(exc), path) from exc


def _read_file_nofollow(path: str, max_bytes: int | None = None) -> tuple[str | None, bool]:
    fd = -1
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
            return None, False
        os.set_blocking(fd, True)
        size = st.st_size
        if size == 0:
            return "", False
        truncated = max_bytes is not None and size > max_bytes
        with os.fdopen(fd, "rb") as f:
            fd = -1
            if truncated and max_bytes is not None:
                f.seek(size - max_bytes)
            data = f.read(max_bytes) if max_bytes is not None else f.read()
            return data.decode("utf-8", errors="replace"), truncated
    except OSError:
        return None, False
    finally:
        if fd >= 0:
            with suppress(OSError):
                os.close(fd)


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
            tail = (_read_file_nofollow(err_path, 4096)[0] or "").strip()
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


def _spawn_session(
    cmd: list[str] | tuple[str, ...], *, env: dict[str, str], cwd: str | None, log_path: str, out_path: str | None = None
) -> subprocess.Popen[bytes]:
    """Spawns `cmd` with what it prints in `log_path`, but its standard output in `out_path` where one is given."""
    log_fd = _open_safe_log_fd(log_path)
    out_fd = -1
    try:
        if out_path is not None:
            out_fd = _open_safe_log_fd(out_path)
        return subprocess.Popen(
            list(cmd),
            stdin=subprocess.DEVNULL,
            stdout=log_fd if out_fd < 0 else out_fd,
            stderr=log_fd,
            env=env,
            cwd=cwd,
            start_new_session=True,
            close_fds=True,
        )
    finally:
        os.close(log_fd)
        if out_fd >= 0:
            os.close(out_fd)


def _run_cmd(
    cmd: list[str],
    *,
    env: dict[str, str],
    cancel: _CancelState,
    deadline: float | None,
    cwd: str | None = None,
    log_fd: int | None = None,
) -> tuple[int, bool, bool, str]:
    if cancel.cancelled:
        return 1, True, False, "cancelled"
    if deadline is not None and time.monotonic() >= deadline:
        return _TIMEOUT_EXIT_CODE, False, True, "timed out"
    proc: subprocess.Popen[bytes] | None = None
    torn_down = False
    try:
        if log_fd is not None:
            proc = subprocess.Popen(
                cmd,
                stdin=subprocess.DEVNULL,
                stdout=log_fd,
                stderr=log_fd,
                env=env,
                cwd=cwd,
                start_new_session=True,
                close_fds=True,
            )
        else:
            proc = subprocess.Popen(cmd, env=env, cwd=cwd, start_new_session=True, close_fds=True)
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
    cmd: list[str],
    *,
    parent_dir: str | None,
    screen: str,
    cancel: _CancelState,
    deadline: float | None,
    env: dict[str, str] | None = None,
    cwd: str | None = None,
    log_fd: int | None = None,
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
        base_env = os.environ if env is None else env
        return _run_cmd(
            cmd,
            # The command keeps the desktop's Wayland socket, by which a window would leave this display, so SDL is
            # told to draw on X11.
            env={**base_env, "DISPLAY": display, "XAUTHORITY": auth_path, "SDL_VIDEO_DRIVER": "x11"},
            cancel=cancel,
            deadline=deadline,
            cwd=cwd,
            log_fd=log_fd,
        )
    finally:
        try:
            _teardown_pgid(xvfb_proc, terminate=True)
        finally:
            _safe_rmtree_private(priv_dir)


def _wait_server_port(
    server_proc: subprocess.Popen[bytes], server_log_path: str, cancel: _CancelState, deadline: float
) -> tuple[int | None, str]:
    offset, pending = 0, bytearray()
    while True:
        if cancel.cancelled:
            return None, "cancelled"
        if time.monotonic() >= deadline:
            return None, "server readiness timed out"
        fd = -1
        try:
            fd = os.open(server_log_path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
        except OSError:
            fd = -1
        more_data = False
        if fd >= 0:
            try:
                st = os.fstat(fd)
                if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
                    return None, "server log is not a safe regular file"
                os.set_blocking(fd, True)
                with os.fdopen(fd, "rb") as f:
                    fd = -1
                    f.seek(offset)
                    for _ in range(_SERVER_LOG_CHUNKS_PER_POLL):
                        if cancel.cancelled:
                            return None, "cancelled"
                        if time.monotonic() >= deadline:
                            return None, "server readiness timed out"
                        chunk = f.read(_SERVER_LOG_CHUNK_BYTES)
                        if not chunk:
                            break
                        offset += len(chunk)
                        pending.extend(chunk)
                        while (nl := pending.find(b"\n")) >= 0:
                            if cancel.cancelled:
                                return None, "cancelled"
                            if time.monotonic() >= deadline:
                                return None, "server readiness timed out"
                            line = bytes(pending[:nl]).decode("utf-8", "replace")
                            del pending[: nl + 1]
                            m = _SERVER_UP_RE.search(line)
                            if m is not None and len(m.group(1)) <= 5 and 1 <= (port := int(m.group(1))) <= 65535:
                                if cancel.cancelled:
                                    return None, "cancelled"
                                if time.monotonic() >= deadline:
                                    return None, "server readiness timed out"
                                if _leader_exited(server_proc.pid):
                                    return None, "server exited right after reporting readiness"
                                return port, ""
                        if len(pending) > _SERVER_LOG_MAX_LINE_BYTES:
                            del pending[:-4096]
                        if len(chunk) < _SERVER_LOG_CHUNK_BYTES:
                            break
                    else:
                        more_data = True
            except OSError:
                pass
            finally:
                if fd >= 0:
                    os.close(fd)
        if cancel.cancelled:
            return None, "cancelled"
        if _leader_exited(server_proc.pid):
            return None, "server exited before reporting readiness"
        if (rem := deadline - time.monotonic()) <= 0:
            return None, "server readiness timed out"
        if not more_data:
            with suppress(InterruptedError):
                select.select([cancel.wake_r], [], [], min(0.02, rem))


def _wait_server_word(
    server_proc: subprocess.Popen[bytes], out_path: str, begins: str, cancel: _CancelState, deadline: float
) -> tuple[str | None, str]:
    """The first word that begins with `begins`, and goes on, of a whole line of what the server printed in `out_path`."""
    while True:
        if cancel.cancelled:
            return None, "cancelled"
        exited = _leader_exited(server_proc.pid)
        text, _ = _read_file_nofollow(out_path, _DIAG_MAX_BYTES)
        for line in (text or "").split("\n")[:-1]:
            for word in line.split():
                if word.startswith(begins) and len(word) > len(begins):
                    return word, ""
        if exited:
            return None, f"server exited before printing a word that begins with {begins!r}"
        if (rem := deadline - time.monotonic()) <= 0:
            return None, f"server printed no word that begins with {begins!r} in time"
        with suppress(InterruptedError):
            select.select([cancel.wake_r], [], [], min(0.02, rem))


def _execute_part(part: _Part, *, canonical_run_dir: str, lp_threads: int, cancel: _CancelState) -> _PartResult:
    start = time.monotonic()
    log_path = os.path.join(canonical_run_dir, f"{part.name}.log")
    state_dir = os.path.join(canonical_run_dir, f"{part.name}.state")
    srv_log = os.path.join(canonical_run_dir, f"{part.name}.server.log") if part.server_cmd else None
    # what the server prints for its players is kept apart from what it logs, and is shown by no failure
    srv_out = None
    if any(kind == "printed_template" for kind, _ in part.client_cmd or ()):
        srv_out = os.path.join(canonical_run_dir, f"{part.name}.server.out")
    if cancel.cancelled:
        return _PartResult(part.name, "CANCELLED", 0, "cancelled", 0.0, None, None, started=False)

    log_opened = False
    srv_log_opened = False

    def _fail(raw_code: int, reason: str, *, is_server: bool = False) -> _PartResult:
        if part.fail_exit_code is not None:
            eff = part.fail_exit_code
        elif is_server and part.server_fail_exit_code is not None:
            eff = part.server_fail_exit_code
        else:
            eff = raw_code or 1
        cancel.fail(eff)
        return _PartResult(
            part.name,
            "FAIL",
            eff,
            reason,
            time.monotonic() - start,
            log_path if log_opened else None,
            srv_log if srv_log_opened else None,
        )

    def _cancelled() -> _PartResult:
        return _PartResult(
            part.name,
            "CANCELLED",
            0,
            "cancelled",
            time.monotonic() - start,
            log_path if log_opened else None,
            srv_log if srv_log_opened else None,
        )

    try:
        _safe_rmtree_private(state_dir)
        os.mkdir(state_dir, 0o755)
    except OSError as exc:
        return _fail(1, f"failed to prepare state dir: {exc}")

    part_env = {**os.environ, "XDG_STATE_HOME": state_dir, "LP_NUM_THREADS": str(lp_threads), **part.env}
    deadline = (start + part.timeout) if part.timeout is not None else None
    server_proc: subprocess.Popen[bytes] | None = None
    server_torn_down = False
    try:
        if part.cmd is not None:
            target_cmd = list(part.cmd)
        else:
            if part.server_cmd is None or part.client_cmd is None or srv_log is None:
                raise RuntimeError(f"invalid server/client part configuration for {part.name!r}")
            try:
                server_proc = _spawn_session(
                    part.server_cmd, env=part_env, cwd=part.cwd, log_path=srv_log, out_path=srv_out
                )
            except _LogOpenError as exc:
                return _fail(1, f"failed to open server log: {exc}", is_server=True)
            except OSError as exc:
                srv_log_opened = True
                return _fail(_errno_exit_code(exc), f"failed to spawn server: {exc}", is_server=True)
            srv_log_opened = True
            srv_dl = (
                min(deadline, start + part.server_start_timeout)
                if deadline is not None
                else (start + part.server_start_timeout)
            )
            port, srv_err = _wait_server_port(server_proc, srv_log, cancel, srv_dl)
            if port is None:
                part_timed_out = (
                    srv_err == "server readiness timed out"
                    and deadline is not None
                    and time.monotonic() >= deadline
                )
                srv_rc = _teardown_pgid(server_proc, terminate=True)
                server_torn_down = True
                if srv_err == "cancelled" or cancel.cancelled:
                    return _cancelled()
                if part_timed_out:
                    return _fail(_TIMEOUT_EXIT_CODE, f"timed out after {part.timeout}s waiting for server readiness")
                return _fail(srv_rc or 1, f"{srv_err} (server exit {srv_rc})", is_server=True)
            target_cmd = []
            for kind, arg in part.client_cmd:
                if kind:
                    arg = arg.replace("{port}", str(port))
                if kind == "printed_template" and srv_out is not None:
                    word, word_err = _wait_server_word(server_proc, srv_out, arg, cancel, srv_dl)
                    if word is None:
                        srv_rc = _teardown_pgid(server_proc, terminate=True)
                        server_torn_down = True
                        if cancel.cancelled:
                            return _cancelled()
                        return _fail(srv_rc or 1, f"{word_err} (server exit {srv_rc})", is_server=True)
                    arg = word
                target_cmd.append(arg)

        if cancel.cancelled:
            return _cancelled()
        if deadline is not None and time.monotonic() >= deadline:
            return _fail(_TIMEOUT_EXIT_CODE, f"timed out after {part.timeout}s")

        log_fd = -1
        try:
            log_fd = _open_safe_log_fd(log_path)
            log_opened = True
        except _LogOpenError as exc:
            return _fail(1, f"failed to open log: {exc}")
        try:
            rc, was_cancelled, timed_out, err = (
                _run_cmd_in_xvfb(
                    target_cmd,
                    parent_dir=canonical_run_dir,
                    screen=part.screen,
                    env=part_env,
                    cwd=part.cwd,
                    cancel=cancel,
                    deadline=deadline,
                    log_fd=log_fd,
                )
                if part.xvfb
                else _run_cmd(
                    target_cmd,
                    env=part_env,
                    cwd=part.cwd,
                    cancel=cancel,
                    deadline=deadline,
                    log_fd=log_fd,
                )
            )
        finally:
            if log_fd >= 0:
                os.close(log_fd)

        if was_cancelled:
            return _cancelled()
        if timed_out or err or rc != 0:
            label = "client exit code" if server_proc is not None else "exit code"
            return _fail(rc, f"timed out after {part.timeout}s" if timed_out else (err or f"{label} {rc}"))
        if server_proc is not None:
            if _leader_exited(server_proc.pid):
                srv_rc = _teardown_pgid(server_proc, terminate=True)
                server_torn_down = True
                return _fail(srv_rc or 1, f"server exited before client finished (exit {srv_rc})", is_server=True)
            _teardown_pgid(server_proc, terminate=True, grace_s=_SERVER_TERM_GRACE_S)
            server_torn_down = True
            if cancel.cancelled:
                return _cancelled()

        if part.expect_regex is not None or part.forbid_regex is not None:
            log_text, _ = _read_file_nofollow(log_path)
            if log_text is None:
                return _fail(1, "failed to read log for regex check")
            if part.expect_regex is not None and part.expect_regex.search(log_text) is None:
                return _fail(1, f"expect_regex not matched: {part.expect_regex.pattern}")
            if part.forbid_regex is not None and part.forbid_regex.search(log_text) is not None:
                return _fail(1, f"forbid_regex matched: {part.forbid_regex.pattern}")
        if part.expect_server_regex is not None and srv_log is not None:
            srv_text, _ = _read_file_nofollow(srv_log)
            if srv_text is None:
                return _fail(1, "failed to read server log for regex check", is_server=True)
            if part.expect_server_regex.search(srv_text) is None:
                return _fail(1, f"expect_server_regex not matched: {part.expect_server_regex.pattern}", is_server=True)
        return _PartResult(part.name, "PASS", 0, "", time.monotonic() - start, log_path, srv_log)
    finally:
        if server_proc is not None and not server_torn_down and server_proc.returncode is None:
            _teardown_pgid(server_proc, terminate=True)


def _req_str(val: object, label: str, *, allow_empty: bool = False) -> str:
    if not isinstance(val, str) or "\x00" in val or (not allow_empty and not val):
        raise _CliError(f"{label} must be a {'string' if allow_empty else 'non-empty string'} without NUL bytes")
    return val


def _req_manifest_str(val: object, label: str, *, allow_empty: bool = False) -> str:
    s = _req_str(val, label, allow_empty=allow_empty)
    try:
        s.encode("utf-8")
        os.fsencode(s)
    except UnicodeEncodeError as exc:
        raise _CliError(f"{label} contains unencodable characters: {exc}") from exc
    return s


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


def _validate_pos_float(raw: object, label: str = "--timeout", *, allow_number: bool = False) -> float:
    if isinstance(raw, bool):
        raise _CliError(f"{label} must be a positive finite number")
    if isinstance(raw, str):
        s = _req_str(raw, label)
        if not s.isascii() or s != s.strip() or "_" in s or len(s) > 128:
            raise _CliError(f"invalid {label} {s[:64]!r}: expected positive finite number")
        try:
            val = float(s)
        except (ValueError, OverflowError) as exc:
            raise _CliError(f"invalid {label} {s[:64]!r}: expected positive finite number") from exc
    elif allow_number and isinstance(raw, (int, float)):
        try:
            val = float(raw)
        except (ValueError, OverflowError) as exc:
            raise _CliError(f"invalid {label}: expected positive finite number") from exc
    else:
        raise _CliError(f"{label} must be a positive finite number")
    if not math.isfinite(val) or val <= 0:
        raise _CliError(f"invalid {label}: must be positive and finite")
    return val


def _validate_jobs(raw: str, label: str) -> int:
    s = _req_str(raw, label)
    if not _UINT_RE.fullmatch(s) or len(s) > 16:
        raise _CliError(f"invalid {label} {s[:32]!r}: expected integer in 1..{_MAX_JOBS}")
    try:
        val = int(s)
    except ValueError as exc:
        raise _CliError(f"invalid {label} {s[:32]!r}: expected integer in 1..{_MAX_JOBS}") from exc
    if not (1 <= val <= _MAX_JOBS):
        raise _CliError(f"invalid {label} {s!r}: expected integer in 1..{_MAX_JOBS}")
    return val


def _validate_run_dir(raw: str) -> str:
    run_dir = _req_str(raw, "--run-dir")
    try:
        canonical = os.path.realpath(run_dir)
    except (OSError, ValueError) as exc:
        raise _CliError(f"invalid --run-dir {run_dir!r}: {exc}") from exc
    if os.path.lexists(canonical) and not os.path.isdir(canonical):
        raise _CliError(f"--run-dir {run_dir!r} resolves to a non-directory")
    cur = canonical
    while not os.path.lexists(cur):
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    if os.path.lexists(cur) and not os.path.isdir(cur):
        raise _CliError(f"--run-dir {run_dir!r} has non-directory ancestor {cur!r}")
    return canonical


def _no_dup_object_pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    obj: dict[str, object] = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError(f"duplicate JSON key: {k!r}")
        obj[k] = v
    return obj


def _reject_json_constant(tok: str) -> object:
    raise ValueError(f"invalid JSON constant: {tok!r}")


def _load_manifest(manifest_arg: str) -> list[_Part]:
    _req_str(manifest_arg, "--manifest")
    try:
        if manifest_arg == "-":
            stdin_buf = getattr(sys.stdin, "buffer", None)
            if stdin_buf is not None:
                raw_text = stdin_buf.read().decode("utf-8")
            else:
                raw_text = sys.stdin.read()
                raw_text.encode("utf-8")
        else:
            with open(manifest_arg, encoding="utf-8") as f:
                raw_text = f.read()
        data = json.loads(
            raw_text,
            object_pairs_hook=_no_dup_object_pairs,
            parse_constant=_reject_json_constant,
        )
    except (OSError, UnicodeError, ValueError, OverflowError, RecursionError, MemoryError) as exc:
        raise _CliError(f"cannot load manifest {manifest_arg!r}: {exc}") from exc
    if not isinstance(data, list) or not data:
        raise _CliError("manifest must be a non-empty JSON array of part objects")

    def _cmd_list(raw: object, label: str) -> tuple[str, ...]:
        if not isinstance(raw, list) or not raw:
            raise _CliError(f"{label} must be a non-empty list of strings")
        return tuple(_req_manifest_str(x, f"{label}[{i}]", allow_empty=(i > 0)) for i, x in enumerate(raw))

    def _client_cmd_list(raw: object, label: str) -> tuple[tuple[str, str], ...]:
        if not isinstance(raw, list) or not raw:
            raise _CliError(f"{label} must be a non-empty list of strings or template objects")
        out: list[tuple[str, str]] = []
        for i, x in enumerate(raw):
            if isinstance(x, str):
                out.append(("", _req_manifest_str(x, f"{label}[{i}]", allow_empty=(i > 0))))
            elif i > 0 and isinstance(x, dict) and len(x) == 1 and (kind := next(iter(x))) in _ARG_TEMPLATES:
                tmpl = _req_manifest_str(x[kind], f"{label}[{i}].{kind}", allow_empty=False)
                if "{port}" not in tmpl:
                    raise _CliError(f"{label}[{i}].{kind} must contain '{{port}}'")
                out.append((kind, tmpl))
            else:
                raise _CliError(
                    f"{label}[{i}] must be a {'string' if i == 0 else 'string or one of ' + ' or '.join(_ARG_TEMPLATES)}"
                )
        return tuple(out)

    def _opt_re(item: dict[str, object], key: str, pfx: str) -> re.Pattern[str] | None:
        if (pat := item.get(key)) is None:
            return None
        try:
            return re.compile(_req_manifest_str(pat, f"{pfx}.{key}", allow_empty=True), re.MULTILINE)
        except (re.error, OverflowError, MemoryError, ValueError, RecursionError) as exc:
            raise _CliError(f"{pfx}.{key} invalid regex: {exc}") from exc

    parts: list[_Part] = []
    seen: set[str] = set()
    seen_files: set[str] = set()
    for idx, item in enumerate(data):
        pfx = f"manifest[{idx}]"
        if not isinstance(item, dict):
            raise _CliError(f"{pfx} must be an object")
        if unknown := sorted(set(item) - _PART_KEYS):
            raise _CliError(f"{pfx} has unknown keys: {', '.join(unknown)}")
        name = _req_manifest_str(item.get("name"), f"{pfx}.name")
        if not _SLUG_RE.fullmatch(name) or name in seen:
            raise _CliError(f"{pfx}.name {name!r} invalid or duplicate slug")
        seen.add(name)

        has_cmd, has_srv, has_cli = "cmd" in item, "server_cmd" in item, "client_cmd" in item
        if has_cmd == (has_srv or has_cli) or has_srv != has_cli:
            raise _CliError(f"{pfx} ({name}) must specify either 'cmd' or both 'server_cmd' and 'client_cmd'")
        if has_cmd and (
            "expect_server_regex" in item
            or "server_start_timeout" in item
            or "server_fail_exit_code" in item
        ):
            raise _CliError(f"{pfx} ({name}) server-only options require 'server_cmd'")
        dests = (f"{name}.log", f"{name}.state")
        if has_srv:
            dests += (f"{name}.server.log", f"{name}.server.out")
        for dest in dests:
            if dest in seen_files:
                raise _CliError(f"{pfx} ({name}) derived destination {dest!r} collides with another part")
            seen_files.add(dest)
        if type(xvfb_raw := item.get("xvfb", False)) is not bool:
            raise _CliError(f"{pfx}.xvfb must be a boolean")
        if not isinstance(env_raw := item.get("env", {}), dict):
            raise _CliError(f"{pfx}.env must be an object")
        env: dict[str, str] = {}
        for k, v in env_raw.items():
            ks = _req_manifest_str(k, f"{pfx}.env key")
            if "=" in ks:
                raise _CliError(f"{pfx}.env key {ks!r} must not contain '='")
            env[ks] = _req_manifest_str(v, f"{pfx}.env[{ks!r}]", allow_empty=True)
        cwd: str | None = None
        if item.get("cwd") is not None:
            cwd = _req_manifest_str(item["cwd"], f"{pfx}.cwd")
            if not os.path.isdir(cwd):
                raise _CliError(f"{pfx}.cwd {cwd!r} must be an existing directory")
        fc = item.get("fail_exit_code")
        if fc is not None and (type(fc) is not int or not (1 <= fc <= 255)):
            raise _CliError(f"{pfx}.fail_exit_code must be an integer in 1..255")
        sfc = item.get("server_fail_exit_code")
        if sfc is not None and (type(sfc) is not int or not (1 <= sfc <= 255)):
            raise _CliError(f"{pfx}.server_fail_exit_code must be an integer in 1..255")

        parts.append(
            _Part(
                name=name,
                cmd=_cmd_list(item["cmd"], f"{pfx}.cmd") if has_cmd else None,
                server_cmd=_cmd_list(item["server_cmd"], f"{pfx}.server_cmd") if has_srv else None,
                client_cmd=_client_cmd_list(item["client_cmd"], f"{pfx}.client_cmd") if has_cli else None,
                xvfb=xvfb_raw,
                screen=_validate_screen(
                    _req_manifest_str(item.get("screen", _DEFAULT_SCREEN), f"{pfx}.screen"), f"{pfx}.screen"
                ),
                env=env,
                cwd=cwd,
                expect_regex=_opt_re(item, "expect_regex", pfx),
                forbid_regex=_opt_re(item, "forbid_regex", pfx),
                expect_server_regex=_opt_re(item, "expect_server_regex", pfx),
                fail_exit_code=fc,
                server_fail_exit_code=sfc,
                timeout=(
                    _validate_pos_float(item["timeout"], f"{pfx}.timeout", allow_number=True)
                    if item.get("timeout") is not None
                    else None
                ),
                server_start_timeout=(
                    _validate_pos_float(
                        item["server_start_timeout"], f"{pfx}.server_start_timeout", allow_number=True
                    )
                    if item.get("server_start_timeout") is not None
                    else _SERVER_START_TIMEOUT_S
                ),
            )
        )
    return parts


def _parse_opts(
    args: list[str], allowed: frozenset[str], *, require_dash_dash: bool, sub: str
) -> tuple[dict[str, str], list[str]]:
    opts: dict[str, str] = {}
    i = 0
    while i < len(args):
        tok = _req_str(args[i], "argument", allow_empty=True)
        if tok == "--":
            if require_dash_dash:
                return opts, args[i + 1 :]
            raise _CliError(f"unexpected positional argument for {sub}: {tok!r}")
        if not tok.startswith("-"):
            if require_dash_dash:
                raise _CliError(f"{sub} requires '--' before command")
            raise _CliError(f"unexpected positional argument for {sub}: {tok!r}")
        if "=" in tok:
            flag, val = tok.split("=", 1)
            i += 1
            if flag not in allowed or flag in opts:
                raise _CliError(f"{'duplicate' if flag in opts else 'unknown'} option for {sub}: {flag!r}")
        else:
            flag = tok
            if flag not in allowed or flag in opts:
                raise _CliError(f"{'duplicate' if flag in opts else 'unknown'} option for {sub}: {flag!r}")
            if i + 1 >= len(args):
                raise _CliError(f"missing value for {flag!r}")
            val = args[i + 1]
            i += 2
        opts[flag] = _req_str(val, flag, allow_empty=True)
    if require_dash_dash:
        raise _CliError(f"{sub} requires '--' followed by a non-empty command")
    return opts, []


def _parse_xvfb(args: list[str]) -> tuple[str | None, str, float | None, list[str]]:
    opts, rest = _parse_opts(args, frozenset(("--dir", "--screen", "--timeout")), require_dash_dash=True, sub="xvfb")
    parent_dir: str | None = None
    if "--dir" in opts:
        d = _req_str(opts["--dir"], "--dir")
        if not os.path.isdir(d):
            raise _CliError(f"--dir {d!r} must be an existing directory")
        parent_dir = os.path.realpath(d)
    screen = _validate_screen(opts["--screen"]) if "--screen" in opts else _DEFAULT_SCREEN
    timeout = _validate_pos_float(opts["--timeout"], "--timeout") if "--timeout" in opts else None
    cmd = [_req_str(a, "command argument", allow_empty=(idx > 0)) for idx, a in enumerate(rest)]
    if not cmd:
        raise _CliError("xvfb requires a non-empty command")
    return parent_dir, screen, timeout, cmd


def _parse_exec(args: list[str]) -> tuple[float | None, list[str]]:
    opts, rest = _parse_opts(args, frozenset(("--timeout",)), require_dash_dash=True, sub="exec")
    timeout = _validate_pos_float(opts["--timeout"], "--timeout") if "--timeout" in opts else None
    cmd = [_req_str(a, "command argument", allow_empty=(idx > 0)) for idx, a in enumerate(rest)]
    if not cmd:
        raise _CliError("exec requires a non-empty command")
    return timeout, cmd


def _parse_run(args: list[str]) -> tuple[str, int, list[_Part]]:
    opts, _ = _parse_opts(args, frozenset(("--run-dir", "--jobs", "--manifest")), require_dash_dash=False, sub="run")
    if "--run-dir" not in opts or "--manifest" not in opts:
        raise _CliError("run requires --run-dir <dir> and --manifest <path|->")
    canonical_run_dir = _validate_run_dir(opts["--run-dir"])
    if "--jobs" in opts:
        jobs = _validate_jobs(opts["--jobs"], "--jobs")
    else:
        env_jobs = os.environ.get("SMOKE_JOBS")
        jobs = (
            _validate_jobs(env_jobs, "SMOKE_JOBS")
            if (env_jobs is not None and env_jobs != "")
            else min(4, max(1, _physical_core_count()))
        )
    return canonical_run_dir, jobs, _load_manifest(_req_str(opts["--manifest"], "--manifest"))


def _dump_section(stream: TextIO, header: str, path: str) -> bool:
    text, truncated = _read_file_nofollow(path, _DIAG_MAX_BYTES)
    if not text:
        return True
    try:
        _write_stream(stream, f"{header}\n")
        if truncated:
            _write_stream(stream, f"... (truncated to last {_DIAG_MAX_BYTES} bytes; full log: {path}) ...\n")
        _write_stream(stream, text + ("" if text.endswith("\n") else "\n"))
        return True
    except BrokenPipeError:
        _silence_broken_stream(stream)
        return False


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
            _write_err(f"smoke_run xvfb: timed out after {timeout}s\n")
            return _TIMEOUT_EXIT_CODE
        if err:
            _write_err(f"smoke_run xvfb: {err}\n")
        return rc

    return _run_managed(_body)


def _cmd_exec(timeout: float | None, cmd: list[str]) -> int:
    def _body(cancel: _CancelState) -> int:
        deadline = (time.monotonic() + timeout) if timeout is not None else None
        rc, was_cancelled, timed_out, err = _run_cmd(
            cmd, env=dict(os.environ), cancel=cancel, deadline=deadline
        )
        if cancel.signal_num is not None:
            return 128 + cancel.signal_num
        if was_cancelled:
            return 1
        if timed_out:
            _write_err(f"smoke_run exec: timed out after {timeout}s\n")
            return _TIMEOUT_EXIT_CODE
        if err:
            _write_err(f"smoke_run exec: {err}\n")
        return rc

    return _run_managed(_body)


def _cmd_run(canonical_run_dir: str, jobs: int, parts: list[_Part]) -> int:
    try:
        os.makedirs(canonical_run_dir, exist_ok=True)
    except OSError as exc:
        _write_err(f"smoke_run run: failed to create --run-dir {canonical_run_dir!r}: {exc}\n")
        return 1
    lp_threads = max(1, _physical_core_count() // jobs)
    results: dict[str, _PartResult] = {}

    def _emit(res: _PartResult) -> None:
        stream = sys.stdout if res.status == "PASS" else sys.stderr
        suffix = f": {res.reason}" if res.status == "FAIL" else ""
        try:
            _write_stream(stream, f"{res.status} {res.name} ({res.duration_s:.2f}s){suffix}\n")
            stream.flush()
        except BrokenPipeError:
            _silence_broken_stream(stream)
            raise

    def _body(cancel: _CancelState) -> int:
        pool_err: BaseException | None = None
        broken_pipe = False
        with ThreadPoolExecutor(max_workers=min(jobs, len(parts))) as pool:
            futs: dict[Future[_PartResult], _Part] = {}
            pending: set[Future[_PartResult]] = set()
            try:
                for p in parts:
                    if cancel.cancelled:
                        res = _PartResult(p.name, "CANCELLED", 0, "cancelled", 0.0, None, None, started=False)
                        results[p.name] = res
                        _emit(res)
                        continue
                    fut = pool.submit(
                        _execute_part,
                        p,
                        canonical_run_dir=canonical_run_dir,
                        lp_threads=lp_threads,
                        cancel=cancel,
                    )
                    futs[fut] = p
                    pending.add(fut)
                while pending:
                    if cancel.cancelled:
                        for fut in list(pending):
                            if fut.cancel():
                                pending.discard(fut)
                                p = futs[fut]
                                res = _PartResult(
                                    p.name, "CANCELLED", 0, "cancelled", 0.0, None, None, started=False
                                )
                                results[p.name] = res
                                _emit(res)
                    if not pending:
                        break
                    done, pending = wait(pending, timeout=0.05, return_when=FIRST_COMPLETED)
                    for fut in done:
                        p = futs[fut]
                        try:
                            res = fut.result()
                        except Exception as exc:
                            eff = p.fail_exit_code if p.fail_exit_code is not None else 1
                            cancel.fail(eff)
                            res = _PartResult(p.name, "FAIL", eff, f"internal error: {exc}", 0.0, None, None)
                        results[p.name] = res
                        _emit(res)
            except BaseException as exc:
                cancel.fail(1)
                for fut in list(futs):
                    fut.cancel()
                pool.shutdown(wait=False, cancel_futures=True)
                pool_err = exc

        if pool_err is not None:
            if isinstance(pool_err, BrokenPipeError):
                broken_pipe = True
            elif isinstance(pool_err, Exception):
                try:
                    _write_err(f"smoke_run run: {pool_err}\n")
                    sys.stderr.flush()
                except BrokenPipeError:
                    _silence_broken_stream(sys.stderr)
                    broken_pipe = True
            else:
                raise pool_err

        stderr_broken = False
        for status, tag in (("FAIL", None), ("CANCELLED", "(nonempty log)")):
            if stderr_broken:
                break
            for p in parts:
                res = results.get(p.name)
                if res is None or res.status != status or (status == "CANCELLED" and not res.started):
                    continue
                hdr = (
                    f"=== FAIL {res.name}: {res.reason} ==="
                    if tag is None
                    else f"=== CANCELLED {res.name} {tag} ==="
                )
                if res.log_path is not None and not _dump_section(sys.stderr, hdr, res.log_path):
                    stderr_broken = broken_pipe = True
                    break
                if res.server_log_path is not None and not _dump_section(
                    sys.stderr, f"--- {status} {res.name} server log ---", res.server_log_path
                ):
                    stderr_broken = broken_pipe = True
                    break

        if not _flush_stream_ignore_pipe(sys.stdout):
            broken_pipe = True
        if not _flush_stream_ignore_pipe(sys.stderr):
            broken_pipe = True

        if cancel.signal_num is not None:
            return 128 + cancel.signal_num
        if cancel.trigger_exit_code is not None:
            return cancel.trigger_exit_code
        if broken_pipe:
            return 1
        if len(results) != len(parts) or any(r.status != "PASS" for r in results.values()):
            try:
                _write_err("smoke_run run: incomplete part results\n")
                sys.stderr.flush()
            except BrokenPipeError:
                _silence_broken_stream(sys.stderr)
            return 1
        return 0

    return _run_managed(_body)


def main(argv: list[str] | None = None) -> int:
    if hasattr(signal, "SIGCHLD"):
        signal.signal(signal.SIGCHLD, signal.SIG_DFL)
    if sys.platform == "linux":
        try:
            _enable_subreaper()
        except OSError as exc:
            _write_err(f"smoke_run: failed to enable Linux subreaper: {exc}\n")
            return 1
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        for arg in args:
            _req_str(arg, "argument", allow_empty=True)
        if not args:
            raise _CliError("usage: smoke_run.py <xvfb|exec|run> [options]")
        sub = _req_str(args[0], "subcommand")
        if sub in ("-h", "--help"):
            sys.stdout.write(_USAGE)
            return 0
        xvfb_args = None
        exec_args = None
        run_args = None
        if sub == "xvfb":
            xvfb_args = _parse_xvfb(args[1:])
        elif sub == "exec":
            exec_args = _parse_exec(args[1:])
        elif sub == "run":
            run_args = _parse_run(args[1:])
        else:
            raise _CliError(f"unknown subcommand: {sub!r}")
    except _CliError as exc:
        _write_err(f"smoke_run: {exc}\n")
        return 2
    if sys.platform != "linux":
        _write_err("smoke_run: Linux is required (PR_SET_CHILD_SUBREAPER / Xvfb)\n")
        return 1
    if xvfb_args is not None:
        return _cmd_xvfb(*xvfb_args)
    if exec_args is not None:
        return _cmd_exec(*exec_args)
    if run_args is None:
        raise RuntimeError("unreachable")
    return _cmd_run(*run_args)


if __name__ == "__main__":
    raise SystemExit(main())
