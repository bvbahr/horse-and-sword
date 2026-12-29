# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""Isolated Linux PR_SET_CHILD_SUBREAPER test supervisor for smoke CLI tests.

Runs each supervised command inside a dedicated Python helper process with
PR_SET_CHILD_SUBREAPER enabled so leaked descendants and temporary directories
are observed before teardown and swept cleanly to confirmed ECHILD without
relying on external `ps`.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
import ctypes
import errno
import json
import math
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import tempfile
import time
from typing import Any

_PR_SET_CHILD_SUBREAPER = 36
_DEAD_PROC_STATES = frozenset(("Z", "X", "x"))
_HELPER_FLAG = "--supervisor-helper"
_MAX_META_FILE_BYTES = 1024 * 1024
_MAX_PID_TOKEN_DIGITS = 18

TIMEOUT_STAGE_READY = "ready"
TIMEOUT_STAGE_EXEC = "exec"

DEFAULT_READY_TIMEOUT_S = 15.0
DEFAULT_EXEC_TIMEOUT_S = 20.0
DEFAULT_SWEEP_GRACE_S = 1.5
DEFAULT_OUTER_MARGIN_S = 5.0
DEFAULT_XVFB_DIR_PREFIX = "smoke-xvfb-"
DEFAULT_TEMP_PREFIX = "smoke-supervisor-"

SUPPORTED_SIGNALS: dict[str, int] = {
    name: int(getattr(signal, name))
    for name in ("SIGINT", "SIGTERM", "SIGKILL")
    if hasattr(signal, name)
}


def _format_oserror(exc: OSError) -> str:
    code = errno.errorcode.get(exc.errno, str(exc.errno)) if exc.errno is not None else "unknown"
    return f"{type(exc).__name__} ({code}): {exc}"


def _validate_non_negative_seconds(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0.0:
        raise ValueError(f"{name} must be finite and >= 0, got {value!r}")
    return float(value)


def compute_outer_timeout(
    *,
    ready_timeout_s: float = 0.0,
    exec_timeout_s: float = DEFAULT_EXEC_TIMEOUT_S,
    sweep_grace_s: float = DEFAULT_SWEEP_GRACE_S,
    outer_margin_s: float = DEFAULT_OUTER_MARGIN_S,
) -> float:
    """Compute the additive outer timeout budget for a supervised test run."""
    ready = _validate_non_negative_seconds("ready_timeout_s", ready_timeout_s)
    exec_s = _validate_non_negative_seconds("exec_timeout_s", exec_timeout_s)
    sweep = _validate_non_negative_seconds("sweep_grace_s", sweep_grace_s)
    margin = _validate_non_negative_seconds("outer_margin_s", outer_margin_s)
    total = ready + exec_s + sweep + margin
    if not math.isfinite(total):
        raise ValueError(f"outer timeout overflowed to non-finite value: {total!r}")
    return total


def make_trap_ps_bin(
    parent_dir: str | os.PathLike[str],
    *,
    marker_file: str | os.PathLike[str] | None = None,
) -> str:
    """Create a directory containing a trap `ps` executable that exits 99 if invoked."""
    trap_bin = os.path.join(os.fspath(parent_dir), "trap-bin")
    os.mkdir(trap_bin, 0o755)
    ps_path = os.path.join(trap_bin, "ps")
    lines = ["#!/bin/sh\n"]
    if marker_file is not None:
        escaped = os.fspath(marker_file).replace("'", "'\\''")
        lines.append(f": > '{escaped}'\n")
    lines.append("echo 'TRAP: ps must not be invoked' >&2\n")
    lines.append("exit 99\n")
    Path(ps_path).write_text("".join(lines), encoding="utf-8")
    os.chmod(ps_path, 0o755)
    return trap_bin


def _open_dir_nofollow(target: str, *, dir_fd: int | None = None) -> int:
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    try:
        return os.open(target, flags, dir_fd=dir_fd)
    except PermissionError:
        o_path = getattr(os, "O_PATH", 0)
        if o_path:
            pfd = os.open(target, o_path | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=dir_fd)
            try:
                os.chmod(f"/proc/self/fd/{pfd}", 0o700)
            finally:
                os.close(pfd)
        else:
            st = os.lstat(target, dir_fd=dir_fd)
            if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
                raise
            if os.chmod in os.supports_follow_symlinks:
                os.chmod(target, 0o700, dir_fd=dir_fd, follow_symlinks=False)
            else:
                os.chmod(target, 0o700, dir_fd=dir_fd)
        return os.open(target, flags, dir_fd=dir_fd)


def _clear_dir_fd(root_dfd: int) -> None:
    """Iteratively remove all entries inside an opened directory fd without following symlinks."""
    stack: list[tuple[int, str | None, list[str]]] = []
    try:
        try:
            os.fchmod(root_dfd, 0o700)
        except OSError:
            pass
        stack.append((root_dfd, None, os.listdir(root_dfd)))
        while stack:
            dfd, dir_name, entries = stack[-1]
            if not entries:
                stack.pop()
                if dfd != root_dfd:
                    os.close(dfd)
                    parent_dfd = stack[-1][0]
                    assert dir_name is not None
                    try:
                        os.rmdir(dir_name, dir_fd=parent_dfd)
                    except FileNotFoundError:
                        pass
                continue
            name = entries.pop()
            try:
                st = os.lstat(name, dir_fd=dfd)
            except FileNotFoundError:
                continue
            if stat.S_ISDIR(st.st_mode):
                try:
                    sub = _open_dir_nofollow(name, dir_fd=dfd)
                except FileNotFoundError:
                    continue
                try:
                    try:
                        os.fchmod(sub, 0o700)
                    except OSError:
                        pass
                    sub_entries = os.listdir(sub)
                except BaseException:
                    os.close(sub)
                    raise
                stack.append((sub, name, sub_entries))
            else:
                try:
                    os.unlink(name, dir_fd=dfd)
                except FileNotFoundError:
                    pass
    finally:
        for dfd, _, _ in stack:
            if dfd != root_dfd:
                try:
                    os.close(dfd)
                except OSError:
                    pass


def _rmtree_at_nofollow(name: str, *, dir_fd: int) -> None:
    try:
        st = os.lstat(name, dir_fd=dir_fd)
    except FileNotFoundError:
        return
    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
        try:
            os.unlink(name, dir_fd=dir_fd)
        except FileNotFoundError:
            return
        return
    try:
        dfd = _open_dir_nofollow(name, dir_fd=dir_fd)
    except FileNotFoundError:
        return
    try:
        _clear_dir_fd(dfd)
    finally:
        os.close(dfd)
    try:
        os.rmdir(name, dir_fd=dir_fd)
    except FileNotFoundError:
        return


def rmtree_nofollow(path: str | os.PathLike[str]) -> None:
    """Recursively delete `path` without ever following symlinks.

    Tolerates missing or concurrently disappearing entries, unlocks mode-restricted
    subdirectories owned by the caller, refuses root `/`, and raises OSError on
    real deletion failures.
    """
    raw = os.fspath(path)
    if not raw or "\x00" in raw:
        raise ValueError(f"path must be a non-empty string without NUL, got {path!r}")
    clean = raw.rstrip("/") if len(raw) > 1 else raw
    if not clean or clean == "/":
        raise ValueError("refusing to delete root directory '/'")
    try:
        st = os.lstat(clean)
    except FileNotFoundError:
        return
    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
        try:
            os.unlink(clean)
        except FileNotFoundError:
            return
        return
    try:
        dfd = _open_dir_nofollow(clean)
    except FileNotFoundError:
        return
    try:
        _clear_dir_fd(dfd)
    finally:
        os.close(dfd)
    try:
        os.rmdir(clean)
    except FileNotFoundError:
        return


def _enable_subreaper() -> None:
    if hasattr(signal, "SIGCHLD"):
        signal.signal(signal.SIGCHLD, signal.SIG_DFL)
    libc = ctypes.CDLL(None, use_errno=True)
    libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
    libc.prctl.restype = ctypes.c_int
    ctypes.set_errno(0)
    if libc.prctl(_PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0) != 0:
        err = ctypes.get_errno()
        msg = os.strerror(err) if err else "prctl(PR_SET_CHILD_SUBREAPER) failed"
        raise OSError(err, msg)


def _proc_table() -> list[tuple[int, str, int, int]]:
    out: list[tuple[int, str, int, int]] = []
    try:
        names = os.listdir("/proc")
    except OSError:
        return out
    for name in names:
        if not (name.isascii() and name.isdigit()):
            continue
        try:
            with open(f"/proc/{name}/stat", "rb") as f:
                raw = f.read()
        except OSError:
            continue
        rparen = raw.rfind(b")")
        if rparen < 0:
            continue
        cols = raw[rparen + 2 :].split()
        if len(cols) >= 3:
            try:
                out.append((int(name), cols[0].decode("ascii", "replace"), int(cols[1]), int(cols[2])))
            except ValueError:
                pass
    return out


def _children_of(pid: int) -> list[tuple[int, str, int]]:
    return [(p, st, pg) for p, st, pp, pg in _proc_table() if pp == pid and p != pid]


def _reap_all() -> tuple[list[int], bool]:
    reaped: list[int] = []
    while True:
        try:
            pid, _ = os.waitpid(-1, os.WNOHANG)
        except ChildProcessError:
            return reaped, True
        except OSError:
            return reaped, False
        if pid == 0:
            return reaped, False
        reaped.append(pid)


def _normalize_returncode(rc: int) -> int:
    return (128 + (-rc)) if rc < 0 else rc


def _read_regular_file_bounded(path: str, *, max_bytes: int = _MAX_META_FILE_BYTES) -> bytes:
    """Open a regular file non-blockingly and read up to `max_bytes` bytes."""
    flags = os.O_RDONLY | os.O_CLOEXEC | getattr(os, "O_NONBLOCK", 0)
    fd = os.open(path, flags)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise OSError(errno.EINVAL, f"not a regular file (mode={oct(stat.S_IFMT(st.st_mode))})", path)
        chunks: list[bytes] = []
        total = 0
        while total < max_bytes:
            chunk = os.read(fd, min(65536, max_bytes - total))
            if not chunk:
                break
            chunks.append(chunk)
            total += len(chunk)
        return b"".join(chunks)
    finally:
        os.close(fd)


def _is_ready_file(path: str) -> bool:
    try:
        return b"\n" in _read_regular_file_bounded(path, max_bytes=65536)
    except OSError:
        return False


def _snapshot_prefixed_dirs(parent: str | None, prefix: str) -> tuple[list[str], str | None]:
    if parent is None:
        return [], None
    try:
        entries = sorted(e for e in os.listdir(parent) if e.startswith(prefix))
    except OSError as exc:
        return [], _format_oserror(exc)
    return entries, None


def _cleanup_prefixed_dirs(parent: str | None, prefix: str) -> tuple[list[str], str | None]:
    if parent is None:
        return [], None
    errors: list[str] = []
    try:
        pfd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
    except OSError as exc:
        return [], _format_oserror(exc)
    try:
        try:
            entries = sorted(e for e in os.listdir(pfd) if e.startswith(prefix))
        except OSError as exc:
            return [], _format_oserror(exc)
        for entry in entries:
            try:
                _rmtree_at_nofollow(entry, dir_fd=pfd)
            except OSError as exc:
                errors.append(f"{entry}: {_format_oserror(exc)}")
        try:
            remaining = sorted(e for e in os.listdir(pfd) if e.startswith(prefix))
        except OSError as exc:
            errors.append(_format_oserror(exc))
            remaining = []
        return remaining, ("; ".join(errors) if errors else None)
    finally:
        os.close(pfd)


def _check_watched_pids(watch_pids_file: str | None) -> tuple[list[int], str | None]:
    if watch_pids_file is None:
        return [], None
    try:
        raw = _read_regular_file_bounded(watch_pids_file)
    except FileNotFoundError:
        return [], None
    except OSError as exc:
        return [], _format_oserror(exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [], f"UnicodeDecodeError: {exc}"
    live = {p for p, _, _, _ in _proc_table()}
    alive: list[int] = []
    errors: list[str] = []
    for tok in text.split():
        if not (tok.isascii() and tok.isdigit()):
            continue
        if len(tok) > _MAX_PID_TOKEN_DIGITS:
            errors.append(f"oversized pid token ({len(tok)} digits)")
            continue
        pid = int(tok)
        if pid in live:
            alive.append(pid)
    return alive, ("; ".join(errors) if errors else None)


def _sweep_descendants(
    my_pid: int,
    my_pgid: int,
    sweep_grace_s: float,
) -> tuple[list[tuple[int, str, int]], list[tuple[int, str, int]], bool, bool, float]:
    leaked_before = _children_of(my_pid)
    reaped, echild = _reap_all()
    for rp in reaped:
        if not any(p == rp for p, _, _ in leaked_before):
            leaked_before.append((rp, "Z", 0))
    echild_before = echild and not reaped
    if not echild and not leaked_before:
        leaked_before.append((-1, "?", 0))

    t0 = time.monotonic()
    if not echild:
        half = max(0.0, sweep_grace_s) / 2.0
        term_seen: set[int] = set()
        for sig, dur, seen in ((signal.SIGTERM, half, term_seen), (signal.SIGKILL, half, None)):
            dl = time.monotonic() + dur
            sent = False
            while (not sent or time.monotonic() < dl) and not echild:
                for p, st, pg in _children_of(my_pid):
                    if st in _DEAD_PROC_STATES or (seen is not None and p in seen):
                        continue
                    if seen is not None:
                        seen.add(p)
                    for s in (signal.SIGCONT, sig):
                        if pg > 0 and pg != my_pgid:
                            try:
                                os.killpg(pg, s)
                            except OSError:
                                pass
                        try:
                            os.kill(p, s)
                        except OSError:
                            pass
                sent = True
                _, echild = _reap_all()
                remaining = dl - time.monotonic()
                if not echild and remaining > 0.0:
                    time.sleep(min(0.02, remaining))
        if not echild:
            _, echild = _reap_all()
    sweep_elapsed_s = time.monotonic() - t0
    leaked_after = _children_of(my_pid)
    return leaked_before, leaked_after, echild_before, echild, sweep_elapsed_s


def _supervisor_main() -> int:
    _enable_subreaper()
    cfg = json.loads(sys.stdin.read())
    my_pid = os.getpid()
    my_pgid = os.getpgrp()

    preexec = (lambda: signal.signal(signal.SIGCHLD, signal.SIG_IGN)) if cfg.get("ignore_sigchld") else None
    proc: subprocess.Popen[bytes] | None = None
    exit_code: int | None = None
    timed_out_stage: str | None = None
    readiness_elapsed_s = 0.0
    exec_elapsed_s = 0.0
    sig_name: str | None = cfg.get("send_signal")
    sweep_grace_s = float(cfg["sweep_grace_s"])
    sweep_parent: str | None = cfg.get("sweep_xvfb_parent")
    xvfb_prefix: str = cfg["xvfb_dir_prefix"]

    try:
        with open(cfg["out_file"], "wb") as fout, open(cfg["err_file"], "wb") as ferr:
            fin_file = open(cfg["stdin_file"], "rb") if cfg.get("stdin_file") else None
            try:
                proc = subprocess.Popen(
                    cfg["argv"],
                    stdin=fin_file if fin_file is not None else subprocess.DEVNULL,
                    stdout=fout,
                    stderr=ferr,
                    env=cfg["env"],
                    cwd=cfg.get("cwd"),
                    close_fds=True,
                    start_new_session=True,
                    preexec_fn=preexec,
                )
            finally:
                if fin_file is not None:
                    fin_file.close()

        if sig_name is not None:
            ready_file = str(cfg["ready_file"])
            t0 = time.monotonic()
            dl = t0 + float(cfg["ready_timeout_s"])
            ready = False
            while True:
                if _is_ready_file(ready_file):
                    ready = True
                    break
                if proc.poll() is not None:
                    break
                remaining = dl - time.monotonic()
                if remaining <= 0.0:
                    break
                time.sleep(min(0.02, remaining))
            readiness_elapsed_s = time.monotonic() - t0
            if not ready and proc.poll() is None:
                timed_out_stage = TIMEOUT_STAGE_READY
            elif proc.poll() is None:
                try:
                    os.kill(proc.pid, SUPPORTED_SIGNALS[sig_name])
                except ProcessLookupError:
                    pass

        if timed_out_stage is None:
            t1 = time.monotonic()
            try:
                rc = proc.wait(timeout=float(cfg["exec_timeout_s"]))
                exec_elapsed_s = time.monotonic() - t1
                exit_code = _normalize_returncode(rc)
            except subprocess.TimeoutExpired:
                exec_elapsed_s = time.monotonic() - t1
                timed_out_stage = TIMEOUT_STAGE_EXEC
    finally:
        # Pre-sweep snapshot MUST precede any cleanup signal and MUST never abort teardown.
        leaked_xvfb_dirs_before, xvfb_dirs_before_error = _snapshot_prefixed_dirs(sweep_parent, xvfb_prefix)

        teardown_deadline = time.monotonic() + sweep_grace_s
        if proc is not None:
            rc = proc.poll()
            if rc is None:
                try:
                    proc.kill()
                except OSError:
                    pass
                kill_wait_s = min(0.5, max(0.05, sweep_grace_s / 4.0))
                try:
                    rc = proc.wait(timeout=kill_wait_s)
                except (subprocess.TimeoutExpired, OSError):
                    rc = proc.poll()
            if exit_code is None and rc is not None:
                exit_code = _normalize_returncode(rc)

        if sig_name == "SIGKILL" or timed_out_stage is not None:
            settle_s = min(0.05, max(0.0, teardown_deadline - time.monotonic()))
            if settle_s > 0.0:
                time.sleep(settle_s)

        remaining_sweep_s = max(0.0, teardown_deadline - time.monotonic())
        leaked_before, leaked_after, echild_before, echild_after, sweep_elapsed_s = _sweep_descendants(
            my_pid, my_pgid, remaining_sweep_s
        )
        leaked_xvfb_dirs_after, xvfb_dirs_cleanup_error = _cleanup_prefixed_dirs(sweep_parent, xvfb_prefix)
        watched_alive_after, watch_pids_error = _check_watched_pids(cfg.get("watch_pids_file"))

        report = {
            "readiness_elapsed_s": readiness_elapsed_s,
            "exec_elapsed_s": exec_elapsed_s,
            "sweep_elapsed_s": sweep_elapsed_s,
            "exit_code": exit_code,
            "timed_out_stage": timed_out_stage,
            "leaked_before": leaked_before,
            "leaked_after": leaked_after,
            "echild_before": echild_before,
            "echild_after": echild_after,
            "leaked_xvfb_dirs_before": leaked_xvfb_dirs_before,
            "leaked_xvfb_dirs_after": leaked_xvfb_dirs_after,
            "xvfb_dirs_before_error": xvfb_dirs_before_error,
            "xvfb_dirs_cleanup_error": xvfb_dirs_cleanup_error,
            "watched_alive_after": watched_alive_after,
            "watch_pids_error": watch_pids_error,
        }
        with open(cfg["result_file"], "w", encoding="utf-8") as rf:
            json.dump(report, rf)
        if proc is not None and proc.returncode is None:
            # Ensure Popen observes ECHILD if proc was reaped by _sweep_descendants.
            proc.poll()
    return 0


def _validate_optional_path(name: str, value: str | os.PathLike[str] | None) -> str | None:
    if value is None:
        return None
    if isinstance(value, (str, os.PathLike)):
        raw = os.fspath(value)
    else:
        raise ValueError(f"{name} must be a path string, got {value!r}")
    if not isinstance(raw, str) or not raw or "\x00" in raw:
        raise ValueError(f"{name} must be a non-empty path without NUL, got {value!r}")
    return raw


def run_supervised(
    argv: Sequence[str],
    *,
    env: Mapping[str, str] | None = None,
    cwd: str | os.PathLike[str] | None = None,
    stdin_text: str | None = None,
    ready_file: str | os.PathLike[str] | None = None,
    ready_timeout_s: float | None = None,
    send_signal: str | None = None,
    exec_timeout_s: float = DEFAULT_EXEC_TIMEOUT_S,
    sweep_grace_s: float = DEFAULT_SWEEP_GRACE_S,
    outer_margin_s: float = DEFAULT_OUTER_MARGIN_S,
    sweep_xvfb_parent: str | os.PathLike[str] | None = None,
    xvfb_dir_prefix: str = DEFAULT_XVFB_DIR_PREFIX,
    watch_pids_file: str | os.PathLike[str] | None = None,
    ignore_sigchld: bool = False,
    temp_prefix: str = DEFAULT_TEMP_PREFIX,
) -> dict[str, Any]:
    """Run `argv` inside an isolated PR_SET_CHILD_SUBREAPER helper process.

    When `ready_file` and `send_signal` are given, readiness is satisfied once
    `ready_file` exists as a regular file containing a newline (`\\n`).
    `ready_timeout_s` defaults to `DEFAULT_READY_TIMEOUT_S` when `send_signal`
    is set and `0.0` otherwise.
    """
    if isinstance(argv, (str, bytes)) or not isinstance(argv, Sequence) or len(argv) == 0:
        raise ValueError("argv must be a non-empty sequence of strings")
    argv_list = list(argv)
    if not all(isinstance(arg, str) and "\x00" not in arg for arg in argv_list) or not argv_list[0]:
        raise ValueError("every element of argv must be a str without NUL and argv[0] must be non-empty")

    if stdin_text is not None and not isinstance(stdin_text, str):
        raise ValueError(f"stdin_text must be str or None, got {type(stdin_text).__name__}")

    if (ready_file is None) != (send_signal is None):
        raise ValueError("ready_file and send_signal must be provided together")
    ready_path = _validate_optional_path("ready_file", ready_file)
    if send_signal is not None and (not isinstance(send_signal, str) or send_signal not in SUPPORTED_SIGNALS):
        allowed = ", ".join(sorted(SUPPORTED_SIGNALS))
        raise ValueError(f"send_signal must be one of ({allowed}), got {send_signal!r}")

    if not isinstance(xvfb_dir_prefix, str) or not xvfb_dir_prefix or "/" in xvfb_dir_prefix or "\x00" in xvfb_dir_prefix:
        raise ValueError(f"xvfb_dir_prefix must be a non-empty filename prefix, got {xvfb_dir_prefix!r}")
    sweep_parent_path = _validate_optional_path("sweep_xvfb_parent", sweep_xvfb_parent)
    watch_pids_path = _validate_optional_path("watch_pids_file", watch_pids_file)
    cwd_path = _validate_optional_path("cwd", cwd)

    effective_ready_timeout_s = (
        (DEFAULT_READY_TIMEOUT_S if send_signal is not None else 0.0)
        if ready_timeout_s is None
        else ready_timeout_s
    )
    outer_timeout_s = compute_outer_timeout(
        ready_timeout_s=effective_ready_timeout_s,
        exec_timeout_s=exec_timeout_s,
        sweep_grace_s=sweep_grace_s,
        outer_margin_s=outer_margin_s,
    )

    if env is None:
        target_env = dict(os.environ)
        target_env["PYTHONDONTWRITEBYTECODE"] = "1"
    else:
        target_env = dict(env)
        if not all(
            isinstance(k, str)
            and isinstance(v, str)
            and k
            and "=" not in k
            and "\x00" not in k
            and "\x00" not in v
            for k, v in target_env.items()
        ):
            raise ValueError("env keys and values must be valid non-NUL strings without '=' in keys")

    sup_env = dict(os.environ)
    sup_env["PYTHONDONTWRITEBYTECODE"] = "1"
    if "PATH" in target_env:
        sup_env["PATH"] = target_env["PATH"]

    with tempfile.TemporaryDirectory(prefix=temp_prefix) as sup_dir:
        out_file = os.path.join(sup_dir, "out")
        err_file = os.path.join(sup_dir, "err")
        res_file = os.path.join(sup_dir, "res.json")
        stdin_file: str | None = None
        if stdin_text is not None:
            stdin_file = os.path.join(sup_dir, "in")
            Path(stdin_file).write_text(stdin_text, encoding="utf-8")

        cfg = {
            "argv": argv_list,
            "env": target_env,
            "cwd": cwd_path,
            "stdin_file": stdin_file,
            "out_file": out_file,
            "err_file": err_file,
            "result_file": res_file,
            "ready_file": ready_path,
            "ready_timeout_s": float(effective_ready_timeout_s),
            "send_signal": send_signal,
            "exec_timeout_s": float(exec_timeout_s),
            "sweep_grace_s": float(sweep_grace_s),
            "sweep_xvfb_parent": sweep_parent_path,
            "xvfb_dir_prefix": xvfb_dir_prefix,
            "watch_pids_file": watch_pids_path,
            "ignore_sigchld": bool(ignore_sigchld),
        }

        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                "-P",
                "-W",
                "error::ResourceWarning",
                os.path.abspath(__file__),
                _HELPER_FLAG,
            ],
            input=json.dumps(cfg),
            text=True,
            capture_output=True,
            env=sup_env,
            timeout=outer_timeout_s,
            check=False,
        )
        if proc.returncode != 0 or proc.stdout or proc.stderr:
            raise RuntimeError(
                f"supervisor helper failed (rc={proc.returncode}): stdout={proc.stdout!r} stderr={proc.stderr!r}"
            )
        report: dict[str, Any] = json.loads(Path(res_file).read_text(encoding="utf-8"))
        report["stdout"] = Path(out_file).read_text(encoding="utf-8", errors="replace")
        report["stderr"] = Path(err_file).read_text(encoding="utf-8", errors="replace")
        report["outer_timeout_s"] = outer_timeout_s
        return report


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == _HELPER_FLAG:
        raise SystemExit(_supervisor_main())
    sys.stderr.write("dev/smoke_test_supervisor.py is an internal test module, not a standalone CLI\n")
    raise SystemExit(2)
