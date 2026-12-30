# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""In-process subreaper test isolation for Python smoke CLI suites (D-RQ22FRPXTSJNXIVN).

Making the dedicated unittest process itself the single PR_SET_CHILD_SUBREAPER
keeps the subreaper alive across every timeout and exception, so PIDs remain
unreaped until direct SIGKILL and waitpid confirms ECHILD.
"""

from __future__ import annotations

import atexit
from collections.abc import Iterator, Mapping, Sequence
from contextlib import ExitStack, contextmanager, suppress
import ctypes
from dataclasses import dataclass
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
from typing import IO
import unittest

__all__ = [
    "CliResult",
    "FIND_XVFB_SNIPPET",
    "REPO_ROOT",
    "TEMP_PREFIX",
    "TestTerminated",
    "WAIT_STOPPED_SNIPPET",
    "X11_SOCKET_SNIPPET",
    "XLIB_OPEN_SNIPPET",
    "assert_socket_gone_or_replaced",
    "create_trap_ps_dir",
    "defer_termination",
    "direct_child_pids",
    "leaked_xvfb_dirs",
    "load_xlib",
    "read_temp",
    "reap_ready",
    "run_cli",
    "set_up_subreaper_module",
    "snapshot_and_drain_descendants",
    "stop_unreaped_proc",
    "tear_down_subreaper_module",
]

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMP_PREFIX = "smoke-test-"
_PR_SET_CHILD_SUBREAPER = 36


class TestTerminated(KeyboardInterrupt):
    """Raised on SIGTERM so cleanup unwinds and unittest aborts the suite."""

    def __init__(self, signum: int) -> None:
        super().__init__(f"terminated by signal {signum}")
        self.signum = signum


_prev_sigterm_handler: object | None = None
_prev_sigint_handler: object | None = None
_handlers_installed = False
_defer_depth = 0
_pending_signal: int | None = None


def _on_termination_signal(signum: int, _frame: object) -> None:
    global _pending_signal
    if _defer_depth > 0:
        if _pending_signal is None:
            _pending_signal = signum
        return
    _pending_signal = None
    if signum == signal.SIGINT:
        raise KeyboardInterrupt
    raise TestTerminated(signum)


@contextmanager
def defer_termination(*, reraise: bool = True) -> Iterator[None]:
    """Defer SIGTERM/SIGINT across teardown so descendant draining completes."""
    global _defer_depth, _pending_signal
    _defer_depth += 1
    try:
        yield
    finally:
        _defer_depth -= 1
        if _defer_depth == 0 and _pending_signal is not None:
            sig = _pending_signal
            _pending_signal = None
            if reraise:
                if sig == signal.SIGINT:
                    raise KeyboardInterrupt
                raise TestTerminated(sig)


def _restore_signal_handlers() -> None:
    global _handlers_installed, _prev_sigterm_handler, _prev_sigint_handler, _pending_signal
    if not _handlers_installed:
        return
    if _prev_sigterm_handler is not None:
        signal.signal(signal.SIGTERM, _prev_sigterm_handler)  # type: ignore[arg-type]
    if _prev_sigint_handler is not None:
        signal.signal(signal.SIGINT, _prev_sigint_handler)  # type: ignore[arg-type]
    _prev_sigterm_handler = None
    _prev_sigint_handler = None
    _handlers_installed = False
    _pending_signal = None


def _atexit_drain() -> None:
    try:
        with defer_termination(reraise=False):
            snapshot_and_drain_descendants()
    finally:
        _restore_signal_handlers()


def set_up_subreaper_module() -> None:
    global _handlers_installed, _prev_sigterm_handler, _prev_sigint_handler, _pending_signal
    if sys.platform != "linux":
        raise unittest.SkipTest("smoke tests require Linux PR_SET_CHILD_SUBREAPER")
    signal.signal(signal.SIGCHLD, signal.SIG_DFL)
    libc = ctypes.CDLL(None, use_errno=True)
    libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
    libc.prctl.restype = ctypes.c_int
    ctypes.set_errno(0)
    if libc.prctl(_PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0) != 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), "prctl(PR_SET_CHILD_SUBREAPER)")
    if not _handlers_installed:
        with defer_termination():
            _pending_signal = None
            prev_term = signal.signal(signal.SIGTERM, _on_termination_signal)
            try:
                prev_int = signal.signal(signal.SIGINT, _on_termination_signal)
                try:
                    _prev_sigterm_handler = prev_term
                    _prev_sigint_handler = prev_int
                    atexit.register(_atexit_drain)
                    _handlers_installed = True
                except BaseException:
                    atexit.unregister(_atexit_drain)
                    signal.signal(signal.SIGINT, prev_int)
                    raise
            except BaseException:
                _prev_sigterm_handler = None
                _prev_sigint_handler = None
                _handlers_installed = False
                signal.signal(signal.SIGTERM, prev_term)
                raise


def tear_down_subreaper_module() -> None:
    if sys.platform != "linux":
        return
    try:
        with defer_termination():
            snapshot_and_drain_descendants()
            atexit.unregister(_atexit_drain)
    finally:
        _restore_signal_handlers()


@dataclass(frozen=True)
class CliResult:
    returncode: int | None
    timed_out: bool
    stdout: str
    stderr: str
    leaked_pids: list[int]


def direct_child_pids() -> set[int]:
    try:
        tids = os.listdir("/proc/self/task")
        if not tids:
            raise OSError("empty /proc/self/task")
        pids: set[int] = set()
        for tid in tids:
            with open(f"/proc/self/task/{tid}/children", encoding="ascii") as f:
                pids.update(int(tok) for tok in f.read().split())
        return pids
    except (OSError, ValueError) as exc:
        raise RuntimeError(f"failed to read /proc/self/task/*/children: {exc}") from exc


def reap_ready() -> tuple[list[int], bool]:
    reaped: list[int] = []
    while True:
        try:
            pid, _ = os.waitpid(-1, os.WNOHANG)
        except ChildProcessError:
            return reaped, True
        if pid == 0:
            return reaped, False
        reaped.append(pid)


def stop_unreaped_proc(proc: subprocess.Popen[bytes]) -> None:
    """Stop and reap a direct start_new_session child strictly while unreaped."""
    if proc.poll() is not None:
        return
    for sig in (signal.SIGCONT, signal.SIGTERM):
        with suppress(ProcessLookupError, PermissionError):
            os.killpg(proc.pid, sig)
    try:
        proc.wait(timeout=0.5)
    except subprocess.TimeoutExpired:
        with suppress(ProcessLookupError, PermissionError):
            os.killpg(proc.pid, signal.SIGKILL)
        proc.wait(timeout=5.0)


def snapshot_and_drain_descendants(drain_timeout_s: float = 5.0) -> list[int]:
    """Snapshot leaked descendants before killing, then SIGKILL+reap to confirmed ECHILD."""
    reaped, echild = reap_ready()
    leaked = set(reaped) | direct_child_pids()
    if not echild and not leaked:
        leaked.add(-1)
    deadline = time.monotonic() + drain_timeout_s
    while not echild:
        for cpid in direct_child_pids():
            with suppress(ProcessLookupError):
                os.kill(cpid, signal.SIGKILL)
        _, echild = reap_ready()
        if echild:
            break
        rem = deadline - time.monotonic()
        if rem <= 0:
            _, echild = reap_ready()
            if echild:
                break
            raise RuntimeError(f"failed to reap leaked descendants: {sorted(direct_child_pids()) or ['unknown']}")
        time.sleep(min(0.01, rem))
    return sorted(leaked)


def read_temp(fh: IO[bytes]) -> str:
    fh.seek(0)
    return fh.read().decode("utf-8", errors="replace")


def run_cli(
    argv: Sequence[str],
    *,
    env: Mapping[str, str],
    cwd: str | os.PathLike[str] | None = None,
    timeout_s: float = 20.0,
    signal_on_ready: tuple[str, int] | None = None,
    ready_timeout_s: float = 5.0,
    pass_fds: Sequence[int] = (),
) -> CliResult:
    proc: subprocess.Popen[bytes] | None = None
    timed_out = False
    ready_error: str | None = None
    leaked_pids: list[int] = []
    run_cwd = str(REPO_ROOT if cwd is None else cwd)
    with ExitStack() as stack:
        out_f = stack.enter_context(tempfile.TemporaryFile())
        err_f = stack.enter_context(tempfile.TemporaryFile())
        try:
            with defer_termination():
                proc = subprocess.Popen(
                    argv,
                    stdin=subprocess.DEVNULL,
                    stdout=out_f,
                    stderr=err_f,
                    env=env,
                    cwd=run_cwd,
                    start_new_session=True,
                    pass_fds=pass_fds,
                )
            if signal_on_ready is not None:
                ready_path, sig = signal_on_ready
                ready_dl = time.monotonic() + ready_timeout_s
                while not Path(ready_path).exists() and proc.poll() is None:
                    rem = ready_dl - time.monotonic()
                    if rem <= 0:
                        break
                    time.sleep(min(0.01, rem))
                if Path(ready_path).exists():
                    if proc.poll() is not None:
                        ready_error = (
                            f"process exited with {proc.returncode} after ready_path {ready_path!r} "
                            f"appeared before signal {sig} could be delivered"
                        )
                    else:
                        try:
                            os.kill(proc.pid, sig)
                        except ProcessLookupError:
                            ready_error = (
                                f"process disappeared after ready_path {ready_path!r} "
                                f"appeared before signal {sig} could be delivered"
                            )
                elif proc.poll() is None:
                    ready_error = f"ready_path {ready_path!r} did not appear within {ready_timeout_s}s"
                else:
                    ready_error = f"process exited with {proc.returncode} before ready_path {ready_path!r} appeared"
            if ready_error is None:
                try:
                    proc.wait(timeout=timeout_s)
                except subprocess.TimeoutExpired:
                    timed_out = True
        finally:
            with defer_termination():
                try:
                    if proc is not None:
                        stop_unreaped_proc(proc)
                finally:
                    leaked_pids = snapshot_and_drain_descendants()
        stdout, stderr = read_temp(out_f), read_temp(err_f)
    if ready_error is not None:
        raise AssertionError(f"{ready_error}; leaked_pids={leaked_pids}, stdout={stdout!r}, stderr={stderr!r}")
    return CliResult(proc.returncode if proc is not None else None, timed_out, stdout, stderr, leaked_pids)


def load_xlib() -> ctypes.CDLL:
    x11 = ctypes.CDLL("libX11.so.6")
    x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
    x11.XOpenDisplay.restype = ctypes.c_void_p
    x11.XCloseDisplay.argtypes = [ctypes.c_void_p]
    x11.XCloseDisplay.restype = ctypes.c_int
    return x11


def assert_socket_gone_or_replaced(sock_path: str, old_dev: int, old_ino: int) -> None:
    try:
        st = os.lstat(sock_path)
    except FileNotFoundError:
        return
    if (st.st_dev, st.st_ino) == (old_dev, old_ino):
        raise AssertionError(f"stale X11 socket still present at {sock_path} (dev={old_dev}, ino={old_ino})")


def leaked_xvfb_dirs(parent: str) -> list[str]:
    return sorted(n for n in os.listdir(parent) if n.startswith("smoke-xvfb-"))


def create_trap_ps_dir(parent_dir: str) -> str:
    trap_bin = os.path.join(parent_dir, "trap-bin")
    os.makedirs(trap_bin, mode=0o755, exist_ok=True)
    os.chmod(trap_bin, 0o755)
    ps_path = os.path.join(trap_bin, "ps")
    Path(ps_path).write_text("#!/bin/sh\necho 'TRAP: ps must not be invoked' >&2\nexit 99\n", encoding="utf-8")
    os.chmod(ps_path, 0o755)
    return trap_bin


FIND_XVFB_SNIPPET = """
def find_xvfb_pid(xauth_bytes):
    for n in os.listdir("/proc"):
        if n.isascii() and n.isdigit():
            try:
                with open(f"/proc/{n}/cmdline", "rb") as f:
                    raw = f.read()
                argv = [a for a in raw.split(b"\\x00") if a]
                if argv and os.path.basename(argv[0]) == b"Xvfb" and xauth_bytes in argv:
                    return int(n), raw.decode("latin1", "replace")
            except OSError:
                pass
    return None, ""
"""

WAIT_STOPPED_SNIPPET = """
def wait_until_stopped(pid, timeout_s=5.0):
    dl = time.monotonic() + timeout_s
    while time.monotonic() < dl:
        try:
            with open(f"/proc/{pid}/stat", "rb") as f:
                raw = f.read()
            cols = raw[raw.rfind(b")") + 2 :].split() if b")" in raw else []
            if cols and cols[0] == b"T":
                return
        except OSError:
            pass
        time.sleep(0.01)
    raise AssertionError(f"pid {pid} never entered state T")
"""

# An Xvfb that ends can take the socket file of one that has just started on the same display number with it. Clients
# still reach that one, by its abstract socket, so a missing file is no fault: there is only none left to clean up.
X11_SOCKET_SNIPPET = """
def x11_socket(disp):
    path = f"/tmp/.X11-unix/X{disp.lstrip(':')}"
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return {"sock_path": path, "sock_dev": 0, "sock_ino": 0}
    return {"sock_path": path, "sock_dev": st.st_dev, "sock_ino": st.st_ino}
"""

XLIB_OPEN_SNIPPET = """
def load_xlib():
    x11 = ctypes.CDLL("libX11.so.6")
    x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
    x11.XOpenDisplay.restype = ctypes.c_void_p
    x11.XCloseDisplay.argtypes = [ctypes.c_void_p]
    x11.XCloseDisplay.restype = ctypes.c_int
    return x11
"""
