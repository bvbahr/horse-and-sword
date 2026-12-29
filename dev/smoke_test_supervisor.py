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
from dataclasses import dataclass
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
_MAX_POSIX_PID = 0x7FFFFFFF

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


@dataclass
class _SweepParentAnchor:
    path: str
    fd: int | None
    dev_ino: tuple[int, int] | None
    error: str | None

    def close(self) -> None:
        if self.fd is not None:
            fd = self.fd
            self.fd = None
            try:
                os.close(fd)
            except OSError:
                pass


def _format_oserror(exc: OSError) -> str:
    code = errno.errorcode.get(exc.errno, str(exc.errno)) if exc.errno is not None else "unknown"
    return f"{type(exc).__name__} ({code}): {exc}"


def _format_error(exc: Exception) -> str:
    if isinstance(exc, OSError):
        return _format_oserror(exc)
    return f"{type(exc).__name__}: {exc}"


def _validate_fs_str(name: str, value: object, *, allow_empty: bool = False) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{name} must be a str, got {value!r}")
    if (not allow_empty and not value) or "\x00" in value:
        raise ValueError(f"{name} must be a non-empty string without NUL, got {value!r}")
    try:
        encoded = os.fsencode(value)
        value.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"{name} is not encodable as a UTF-8 filesystem string: {exc}") from exc
    if b"\x00" in encoded:
        raise ValueError(f"{name} contains an embedded NUL byte")
    return value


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


def _open_parent_dir_nofollow(path: str) -> tuple[int, str]:
    """Walk all ancestor components of `path` without following symlinks.

    Rejects root paths, `..` segments, trailing `.` segments, and any symlink
    ancestor component. Returns `(parent_dir_fd, leaf_name)`.
    """
    raw = _validate_fs_str("path", path)
    is_abs = raw.startswith("/")
    raw_parts = [seg for seg in raw.split("/") if seg]
    if not raw_parts or raw_parts[-1] == "." or any(seg == ".." for seg in raw_parts):
        raise ValueError(f"refusing root, '.', or '..' path: {raw!r}")
    parts = [seg for seg in raw_parts if seg != "."]
    if not parts:
        raise ValueError(f"refusing root or current directory path: {raw!r}")

    o_path = getattr(os, "O_PATH", 0)
    walk_flags = (o_path or os.O_RDONLY) | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    root_flags = (o_path or os.O_RDONLY) | os.O_DIRECTORY | os.O_CLOEXEC
    cur_fd = os.open("/" if is_abs else ".", root_flags)
    try:
        for comp in parts[:-1]:
            next_fd = os.open(comp, walk_flags, dir_fd=cur_fd)
            os.close(cur_fd)
            cur_fd = next_fd
        return cur_fd, parts[-1]
    except BaseException:
        os.close(cur_fd)
        raise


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
    root_st = os.stat("/")
    if (st.st_dev, st.st_ino) == (root_st.st_dev, root_st.st_ino):
        raise ValueError(f"refusing to delete root directory entry {name!r}")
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

    Validates UTF-8 filesystem encodability, rejects root `/`, `.`, `..`, and any
    intermediate symlink ancestor before modifying the filesystem, tolerates
    missing or concurrently disappearing entries, unlocks mode-restricted
    subdirectories owned by the caller, and raises OSError on real failures.
    """
    if not isinstance(path, (str, os.PathLike)):
        raise ValueError(f"path must be a path string, got {path!r}")
    raw = os.fspath(path)
    if not isinstance(raw, str):
        raise ValueError(f"path must be a str, got {path!r}")
    try:
        parent_fd, leaf = _open_parent_dir_nofollow(raw)
    except FileNotFoundError:
        return
    try:
        _rmtree_at_nofollow(leaf, dir_fd=parent_fd)
    finally:
        os.close(parent_fd)


def _anchor_sweep_parent(parent: str | None) -> _SweepParentAnchor | None:
    """Pin `sweep_xvfb_parent` before spawning the target without following symlinks."""
    if parent is None:
        return None
    try:
        parent_fd, leaf = _open_parent_dir_nofollow(parent)
    except (OSError, UnicodeError, ValueError) as exc:
        return _SweepParentAnchor(path=parent, fd=None, dev_ino=None, error=_format_error(exc))
    try:
        st = os.lstat(leaf, dir_fd=parent_fd)
        if stat.S_ISLNK(st.st_mode):
            return _SweepParentAnchor(
                path=parent,
                fd=None,
                dev_ino=None,
                error=f"NotADirectoryError (ENOTDIR): sweep_xvfb_parent is a symlink: {parent!r}",
            )
        o_path = getattr(os, "O_PATH", 0)
        flags = (o_path or os.O_RDONLY) | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
        anchor_fd = os.open(leaf, flags, dir_fd=parent_fd)
        try:
            fst = os.fstat(anchor_fd)
        except BaseException:
            os.close(anchor_fd)
            raise
        return _SweepParentAnchor(
            path=parent,
            fd=anchor_fd,
            dev_ino=(fst.st_dev, fst.st_ino),
            error=None,
        )
    except (OSError, UnicodeError, ValueError) as exc:
        return _SweepParentAnchor(path=parent, fd=None, dev_ino=None, error=_format_error(exc))
    finally:
        os.close(parent_fd)


def _open_verified_sweep_dir(anchor: _SweepParentAnchor) -> tuple[int | None, str | None]:
    """Verify the anchored path still points to the pinned directory and open it read-only."""
    if anchor.error is not None:
        return None, anchor.error
    if anchor.fd is None or anchor.dev_ino is None:
        return None, "sweep_xvfb_parent anchor is not open"
    try:
        parent_fd, leaf = _open_parent_dir_nofollow(anchor.path)
    except (OSError, UnicodeError, ValueError) as exc:
        return None, _format_error(exc)
    try:
        st = os.lstat(leaf, dir_fd=parent_fd)
    except (OSError, UnicodeError, ValueError) as exc:
        return None, _format_error(exc)
    finally:
        os.close(parent_fd)

    if stat.S_ISLNK(st.st_mode):
        return None, f"NotADirectoryError (ENOTDIR): sweep_xvfb_parent replaced by symlink: {anchor.path!r}"
    if not stat.S_ISDIR(st.st_mode):
        return None, f"NotADirectoryError (ENOTDIR): sweep_xvfb_parent replaced by non-directory: {anchor.path!r}"
    if (st.st_dev, st.st_ino) != anchor.dev_ino:
        return (
            None,
            f"ValueError: sweep_xvfb_parent replaced during execution "
            f"(expected {anchor.dev_ino}, got {(st.st_dev, st.st_ino)})",
        )

    o_path = getattr(os, "O_PATH", 0)
    try:
        if o_path:
            rfd = os.open(f"/proc/self/fd/{anchor.fd}", os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
        else:
            rfd = os.dup(anchor.fd)
    except OSError as exc:
        return None, _format_oserror(exc)
    return rfd, None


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


def _read_proc_stat(pid: int) -> tuple[int, str, int, int, int] | None:
    try:
        with open(f"/proc/{pid}/stat", "rb") as f:
            raw = f.read()
    except OSError:
        return None
    rparen = raw.rfind(b")")
    if rparen < 0:
        return None
    cols = raw[rparen + 2 :].split()
    if len(cols) >= 20:
        try:
            return (
                pid,
                cols[0].decode("ascii", "replace"),
                int(cols[1]),
                int(cols[2]),
                int(cols[19]),
            )
        except ValueError:
            return None
    return None


def _proc_table() -> tuple[list[tuple[int, str, int, int]], str | None]:
    out: list[tuple[int, str, int, int]] = []
    try:
        names = os.listdir("/proc")
    except OSError as exc:
        return out, _format_oserror(exc)
    for name in names:
        if not (name.isascii() and name.isdigit()):
            continue
        entry = _read_proc_stat(int(name))
        if entry is not None:
            out.append((entry[0], entry[1], entry[2], entry[3]))
    return out, None


def _direct_children_via_task_files(pid: int) -> list[int]:
    children: list[int] = []
    seen: set[int] = set()
    try:
        tids = os.listdir(f"/proc/{pid}/task")
    except OSError:
        return children
    for tid in tids:
        if not (tid.isascii() and tid.isdigit()):
            continue
        try:
            with open(f"/proc/{pid}/task/{tid}/children", "rb") as cf:
                raw = cf.read()
        except OSError:
            continue
        for tok in raw.split():
            if tok.isascii() and tok.isdigit():
                cpid = int(tok)
                if cpid != pid and cpid not in seen:
                    seen.add(cpid)
                    children.append(cpid)
    return children


def _children_of(pid: int) -> tuple[list[tuple[int, str, int]], str | None]:
    table, scan_err = _proc_table()
    if scan_err is None:
        return [(p, st, pg) for p, st, pp, pg in table if pp == pid and p != pid], None
    fallback: list[tuple[int, str, int]] = []
    for cpid in _direct_children_via_task_files(pid):
        info = _read_proc_stat(cpid)
        if info is not None:
            fallback.append((info[0], info[1], info[3]))
        else:
            fallback.append((cpid, "?", 0))
    return fallback, scan_err


def _descendant_tree_of(root_pids: Sequence[int]) -> tuple[list[tuple[int, str, int]], str | None]:
    """Collect all transitive descendants of `root_pids` (excluding roots unless reparented)."""
    table, scan_err = _proc_table()
    roots = set(root_pids)
    visited: set[int] = set(roots)
    result: list[tuple[int, str, int]] = []

    if scan_err is None:
        by_ppid: dict[int, list[tuple[int, str, int]]] = {}
        by_pid: dict[int, tuple[int, str, int]] = {}
        for p, st, pp, pg in table:
            by_pid[p] = (p, st, pg)
            by_ppid.setdefault(pp, []).append((p, st, pg))
        queue = list(roots)
        while queue:
            cur = queue.pop(0)
            for p, st, pg in by_ppid.get(cur, ()):
                if p not in visited:
                    visited.add(p)
                    result.append((p, st, pg))
                    queue.append(p)
        return result, None

    queue = list(roots)
    while queue:
        cur = queue.pop(0)
        for cpid in _direct_children_via_task_files(cur):
            if cpid not in visited:
                visited.add(cpid)
                info = _read_proc_stat(cpid)
                result.append((info[0], info[1], info[3]) if info is not None else (cpid, "?", 0))
                queue.append(cpid)
    return result, scan_err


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
    except (OSError, UnicodeError, ValueError):
        return False


def _snapshot_prefixed_dirs(
    parent: str | None,
    prefix: str,
    *,
    anchor: _SweepParentAnchor | None = None,
) -> tuple[list[str], str | None]:
    if parent is None:
        return [], None
    owned_anchor: _SweepParentAnchor | None = None
    try:
        active = anchor
        if active is None:
            owned_anchor = _anchor_sweep_parent(parent)
            active = owned_anchor
        assert active is not None
        rfd, err = _open_verified_sweep_dir(active)
        if err is not None or rfd is None:
            return [], err
        try:
            entries = sorted(e for e in os.listdir(rfd) if e.startswith(prefix))
        finally:
            os.close(rfd)
        return entries, None
    except (OSError, UnicodeError, ValueError) as exc:
        return [], _format_error(exc)
    finally:
        if owned_anchor is not None:
            owned_anchor.close()


def _cleanup_prefixed_dirs(
    parent: str | None,
    prefix: str,
    *,
    anchor: _SweepParentAnchor | None = None,
) -> tuple[list[str], str | None]:
    if parent is None:
        return [], None
    errors: list[str] = []
    owned_anchor: _SweepParentAnchor | None = None
    try:
        active = anchor
        if active is None:
            owned_anchor = _anchor_sweep_parent(parent)
            active = owned_anchor
        assert active is not None
        pfd, err = _open_verified_sweep_dir(active)
        if err is not None or pfd is None:
            return [], err
        try:
            try:
                entries = sorted(e for e in os.listdir(pfd) if e.startswith(prefix))
            except (OSError, UnicodeError, ValueError) as exc:
                return [], _format_error(exc)
            for entry in entries:
                try:
                    _rmtree_at_nofollow(entry, dir_fd=pfd)
                except (OSError, UnicodeError, ValueError) as exc:
                    errors.append(f"{entry}: {_format_error(exc)}")
            try:
                remaining = sorted(e for e in os.listdir(pfd) if e.startswith(prefix))
            except (OSError, UnicodeError, ValueError) as exc:
                errors.append(_format_error(exc))
                remaining = []
            return remaining, ("; ".join(errors) if errors else None)
        finally:
            os.close(pfd)
    except (OSError, UnicodeError, ValueError) as exc:
        return [], _format_error(exc)
    finally:
        if owned_anchor is not None:
            owned_anchor.close()


def _check_watched_pids(watch_pids_file: str | None) -> tuple[list[int], str | None]:
    if watch_pids_file is None:
        return [], None
    try:
        raw = _read_regular_file_bounded(watch_pids_file)
    except FileNotFoundError:
        return [], None
    except (OSError, UnicodeError, ValueError) as exc:
        return [], _format_error(exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [], f"UnicodeDecodeError: {exc}"

    table, scan_err = _proc_table()
    live = {p for p, _, _, _ in table}
    alive: list[int] = []
    errors: list[str] = []
    if scan_err is not None:
        errors.append(f"/proc enumeration failed: {scan_err}")
    for tok in text.split():
        if not (tok.isascii() and tok.isdigit()):
            continue
        if len(tok) > _MAX_PID_TOKEN_DIGITS:
            errors.append(f"oversized pid token ({len(tok)} digits)")
            continue
        pid = int(tok)
        if pid <= 0 or pid > _MAX_POSIX_PID:
            errors.append(f"out-of-range pid token ({pid})")
            continue
        if scan_err is None:
            if pid in live:
                alive.append(pid)
        else:
            if _read_proc_stat(pid) is not None:
                alive.append(pid)
            else:
                try:
                    os.kill(pid, 0)
                    alive.append(pid)
                except (ProcessLookupError, PermissionError, OSError, OverflowError):
                    pass
    return alive, ("; ".join(errors) if errors else None)


def _signal_pid_and_pgid(pid: int, pgid: int, sig: int, *, my_pid: int, my_pgid: int) -> None:
    for s in (signal.SIGCONT, sig):
        if pgid > 0 and pgid != my_pgid:
            try:
                os.killpg(pgid, s)
            except OSError:
                pass
        if pid > 0 and pid != my_pid:
            try:
                os.kill(pid, s)
            except OSError:
                pass


def _sweep_descendants(
    my_pid: int,
    my_pgid: int,
    sweep_grace_s: float,
    *,
    fallback_child_pid: int | None = None,
    fallback_pgids: Sequence[int] = (),
) -> tuple[list[tuple[int, str, int]], list[tuple[int, str, int]], bool, bool, float, str | None]:
    scan_errors: list[str] = []

    def _record_scan_err(err: str | None) -> None:
        if err is not None and err not in scan_errors:
            scan_errors.append(err)

    leaked_before, err_before = _children_of(my_pid)
    _record_scan_err(err_before)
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
        fallback_term_sent = False
        for sig, dur, seen in ((signal.SIGTERM, half, term_seen), (signal.SIGKILL, half, None)):
            dl = time.monotonic() + dur
            sent = False
            while (not sent or time.monotonic() < dl) and not echild:
                children, scan_err = _children_of(my_pid)
                _record_scan_err(scan_err)
                for p, st, pg in children:
                    if st in _DEAD_PROC_STATES or (seen is not None and p in seen):
                        continue
                    if seen is not None:
                        seen.add(p)
                    _signal_pid_and_pgid(p, pg, sig, my_pid=my_pid, my_pgid=my_pgid)
                if scan_err is not None and (seen is None or not fallback_term_sent):
                    if seen is not None:
                        fallback_term_sent = True
                    for pg in fallback_pgids:
                        _signal_pid_and_pgid(0, pg, sig, my_pid=my_pid, my_pgid=my_pgid)
                    if fallback_child_pid is not None:
                        _signal_pid_and_pgid(
                            fallback_child_pid,
                            0,
                            sig,
                            my_pid=my_pid,
                            my_pgid=my_pgid,
                        )
                sent = True
                _, echild = _reap_all()
                remaining = dl - time.monotonic()
                if not echild and remaining > 0.0:
                    time.sleep(min(0.02, remaining))
        if not echild:
            _, echild = _reap_all()
    sweep_elapsed_s = time.monotonic() - t0
    leaked_after, err_after = _children_of(my_pid)
    _record_scan_err(err_after)
    if not echild and not leaked_after:
        leaked_after.append((-1, "?", 0))
    proc_scan_error = "; ".join(scan_errors) if scan_errors else None
    return leaked_before, leaked_after, echild_before, echild, sweep_elapsed_s, proc_scan_error


def _read_state_entries(state_file: str | None) -> list[tuple[int, int]]:
    """Read verified `(pid, starttime)` pairs written by the helper upon spawning `proc`."""
    if state_file is None:
        return []
    try:
        raw = _read_regular_file_bounded(state_file, max_bytes=65536)
        text = raw.decode("utf-8", errors="replace")
    except OSError:
        return []
    entries: list[tuple[int, int]] = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) != 2:
            continue
        p_tok, st_tok = parts
        if (
            p_tok.isascii()
            and p_tok.isdigit()
            and len(p_tok) <= _MAX_PID_TOKEN_DIGITS
            and st_tok.isascii()
            and st_tok.isdigit()
            and len(st_tok) <= 24
        ):
            pid = int(p_tok)
            if 0 < pid <= _MAX_POSIX_PID:
                entries.append((pid, int(st_tok)))
    return entries


def _clear_state_file(state_file: str | None) -> None:
    if state_file is None:
        return
    try:
        os.unlink(state_file)
    except OSError:
        pass


def _wait_pid_stopped_or_dead(pid: int, *, timeout_s: float = 0.1) -> None:
    dl = time.monotonic() + timeout_s
    while True:
        info = _read_proc_stat(pid)
        if info is None or info[1] in _DEAD_PROC_STATES or info[1] in ("T", "t"):
            return
        remaining = dl - time.monotonic()
        if remaining <= 0.0:
            return
        time.sleep(min(0.005, remaining))


def _emergency_cleanup_helper(
    helper_proc: subprocess.Popen[str],
    *,
    state_file: str | None,
) -> tuple[str | None, str | None]:
    """Terminate all descendants of a wedged/timed-out helper BEFORE killing it.

    Pausing `helper_proc` first keeps it alive as PR_SET_CHILD_SUBREAPER so every
    direct child and detached descendant remains attached to its `/proc` subtree
    while we kill all distinct descendant process groups and PIDs with `SIGKILL`
    (without resuming stopped tasks via `SIGCONT`).
    """
    caller_pid = os.getpid()
    caller_pgid = os.getpgrp()
    helper_pid = helper_proc.pid
    helper_pgid = helper_pid

    try:
        os.kill(helper_pid, signal.SIGSTOP)
    except OSError:
        pass
    _wait_pid_stopped_or_dead(helper_pid, timeout_s=0.1)

    deadline = time.monotonic() + 2.0
    while True:
        helper_info = _read_proc_stat(helper_pid)
        helper_alive = helper_info is not None and helper_info[1] not in _DEAD_PROC_STATES
        verified_state_pids: list[int] = []
        for sp, expected_start in _read_state_entries(state_file):
            if sp == caller_pid or sp == helper_pid:
                continue
            info = _read_proc_stat(sp)
            if info is not None and info[4] == expected_start and (info[2] == helper_pid or not helper_alive):
                verified_state_pids.append(sp)

        roots = [helper_pid, *verified_state_pids]
        descendants, _ = _descendant_tree_of(roots)

        targets: dict[int, tuple[str, int]] = {}
        for p, st, pg in descendants:
            if p != caller_pid and p != helper_pid:
                targets[p] = (st, pg)
        for sp in verified_state_pids:
            if sp not in targets:
                info = _read_proc_stat(sp)
                if info is not None:
                    targets[sp] = (info[1], info[3])

        live_targets = {p: (st, pg) for p, (st, pg) in targets.items() if st not in _DEAD_PROC_STATES}
        # Freeze live targets briefly to close fork races, then re-scan once before SIGKILL.
        for p, (_, pg) in live_targets.items():
            if pg > 0 and pg != caller_pgid and pg != helper_pgid:
                try:
                    os.killpg(pg, signal.SIGSTOP)
                except OSError:
                    pass
            try:
                os.kill(p, signal.SIGSTOP)
            except OSError:
                pass

        extra_desc, _ = _descendant_tree_of(roots)
        for p, st, pg in extra_desc:
            if p != caller_pid and p != helper_pid and st not in _DEAD_PROC_STATES:
                live_targets[p] = (st, pg)

        if not live_targets:
            break

        for p, (_, pg) in live_targets.items():
            if pg > 0 and pg != caller_pgid and pg != helper_pgid:
                try:
                    os.killpg(pg, signal.SIGKILL)
                except OSError:
                    pass
            try:
                os.kill(p, signal.SIGKILL)
            except OSError:
                pass

        remaining = deadline - time.monotonic()
        if remaining <= 0.0:
            break
        time.sleep(min(0.02, remaining))

    try:
        os.kill(helper_pid, signal.SIGKILL)
    except OSError:
        pass

    out: str | None = None
    err: str | None = None
    try:
        out, err = helper_proc.communicate(timeout=2.0)
    except (subprocess.TimeoutExpired, OSError):
        pass
    finally:
        for stream in (helper_proc.stdin, helper_proc.stdout, helper_proc.stderr):
            if stream is not None:
                try:
                    stream.close()
                except OSError:
                    pass
        if helper_proc.returncode is None:
            try:
                helper_proc.wait(timeout=0.5)
            except (subprocess.TimeoutExpired, OSError):
                helper_proc.poll()
    return out, err


def _supervisor_main() -> int:
    _enable_subreaper()
    cfg = json.loads(sys.stdin.read())
    my_pid = os.getpid()
    my_pgid = os.getpgrp()

    preexec = (lambda: signal.signal(signal.SIGCHLD, signal.SIG_IGN)) if cfg.get("ignore_sigchld") else None
    proc: subprocess.Popen[bytes] | None = None
    child_pid: int | None = None
    exit_code: int | None = None
    timed_out_stage: str | None = None
    readiness_elapsed_s = 0.0
    exec_elapsed_s = 0.0
    sig_name: str | None = cfg.get("send_signal")
    sweep_grace_s = float(cfg["sweep_grace_s"])
    sweep_parent: str | None = cfg.get("sweep_xvfb_parent")
    xvfb_prefix: str = cfg["xvfb_dir_prefix"]

    # Anchor sweep_xvfb_parent BEFORE spawning the child so symlink replacement cannot redirect cleanup.
    sweep_anchor = _anchor_sweep_parent(sweep_parent)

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

        child_pid = proc.pid
        state_file: str | None = cfg.get("state_file")
        if state_file is not None:
            child_info = _read_proc_stat(child_pid)
            if child_info is not None:
                try:
                    with open(state_file, "w", encoding="utf-8") as sf:
                        sf.write(f"{child_pid} {child_info[4]}\n")
                except OSError:
                    pass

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
                _clear_state_file(state_file)
            except subprocess.TimeoutExpired:
                exec_elapsed_s = time.monotonic() - t1
                timed_out_stage = TIMEOUT_STAGE_EXEC
    finally:
        try:
            # Pre-sweep snapshot MUST precede any cleanup signal and MUST never abort teardown.
            leaked_xvfb_dirs_before, xvfb_dirs_before_error = _snapshot_prefixed_dirs(
                sweep_parent, xvfb_prefix, anchor=sweep_anchor
            )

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
                if proc.returncode is not None:
                    _clear_state_file(cfg.get("state_file"))

            if sig_name == "SIGKILL" or timed_out_stage is not None:
                settle_s = min(0.05, max(0.0, teardown_deadline - time.monotonic()))
                if settle_s > 0.0:
                    time.sleep(settle_s)

            remaining_sweep_s = max(0.0, teardown_deadline - time.monotonic())
            child_unreaped = proc is not None and proc.returncode is None
            fallback_pgids = (child_pid,) if child_pid is not None else ()
            (
                leaked_before,
                leaked_after,
                echild_before,
                echild_after,
                sweep_elapsed_s,
                proc_scan_error,
            ) = _sweep_descendants(
                my_pid,
                my_pgid,
                remaining_sweep_s,
                fallback_child_pid=(child_pid if child_unreaped else None),
                fallback_pgids=fallback_pgids,
            )
            leaked_xvfb_dirs_after, xvfb_dirs_cleanup_error = _cleanup_prefixed_dirs(
                sweep_parent, xvfb_prefix, anchor=sweep_anchor
            )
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
                "proc_scan_error": proc_scan_error,
            }
            with open(cfg["result_file"], "w", encoding="utf-8") as rf:
                json.dump(report, rf)
            if proc is not None and proc.returncode is None:
                # Ensure Popen observes ECHILD if proc was reaped by _sweep_descendants.
                proc.poll()
        finally:
            if sweep_anchor is not None:
                sweep_anchor.close()
    return 0


def _validate_optional_path(name: str, value: str | os.PathLike[str] | None) -> str | None:
    if value is None:
        return None
    if isinstance(value, (str, os.PathLike)):
        raw = os.fspath(value)
    else:
        raise ValueError(f"{name} must be a path string, got {value!r}")
    return _validate_fs_str(name, raw)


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
    argv_list = [
        _validate_fs_str(f"argv[{idx}]", arg, allow_empty=(idx > 0)) for idx, arg in enumerate(argv)
    ]

    if stdin_text is not None:
        if not isinstance(stdin_text, str):
            raise ValueError(f"stdin_text must be str or None, got {type(stdin_text).__name__}")
        try:
            stdin_text.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise ValueError(f"stdin_text must be UTF-8 encodable: {exc}") from exc

    if (ready_file is None) != (send_signal is None):
        raise ValueError("ready_file and send_signal must be provided together")
    ready_path = _validate_optional_path("ready_file", ready_file)
    if send_signal is not None and (not isinstance(send_signal, str) or send_signal not in SUPPORTED_SIGNALS):
        allowed = ", ".join(sorted(SUPPORTED_SIGNALS))
        raise ValueError(f"send_signal must be one of ({allowed}), got {send_signal!r}")

    xvfb_prefix = _validate_fs_str("xvfb_dir_prefix", xvfb_dir_prefix)
    if "/" in xvfb_prefix or xvfb_prefix in (".", ".."):
        raise ValueError(f"xvfb_dir_prefix must be a valid filename prefix, got {xvfb_dir_prefix!r}")
    validated_temp_prefix = _validate_fs_str("temp_prefix", temp_prefix)
    if "/" in validated_temp_prefix:
        raise ValueError(f"temp_prefix must not contain '/': {temp_prefix!r}")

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
        target_env = {}
        for k, v in env.items():
            vk = _validate_fs_str("env key", k)
            if "=" in vk:
                raise ValueError(f"env key must not contain '=': {vk!r}")
            vv = _validate_fs_str(f"env[{vk!r}]", v, allow_empty=True)
            target_env[vk] = vv

    sup_env = dict(os.environ)
    sup_env["PYTHONDONTWRITEBYTECODE"] = "1"
    if "PATH" in target_env:
        sup_env["PATH"] = target_env["PATH"]

    with tempfile.TemporaryDirectory(prefix=validated_temp_prefix) as sup_dir:
        out_file = os.path.join(sup_dir, "out")
        err_file = os.path.join(sup_dir, "err")
        res_file = os.path.join(sup_dir, "res.json")
        state_file = os.path.join(sup_dir, "state")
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
            "state_file": state_file,
            "ready_file": ready_path,
            "ready_timeout_s": float(effective_ready_timeout_s),
            "send_signal": send_signal,
            "exec_timeout_s": float(exec_timeout_s),
            "sweep_grace_s": float(sweep_grace_s),
            "sweep_xvfb_parent": sweep_parent_path,
            "xvfb_dir_prefix": xvfb_prefix,
            "watch_pids_file": watch_pids_path,
            "ignore_sigchld": bool(ignore_sigchld),
        }

        helper_cmd = [
            sys.executable,
            "-B",
            "-P",
            "-W",
            "error::ResourceWarning",
            os.path.abspath(__file__),
            _HELPER_FLAG,
        ]
        helper_proc = subprocess.Popen(
            helper_cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=sup_env,
            start_new_session=True,
        )
        try:
            stdout, stderr = helper_proc.communicate(input=json.dumps(cfg), timeout=outer_timeout_s)
        except subprocess.TimeoutExpired:
            out, err = _emergency_cleanup_helper(helper_proc, state_file=state_file)
            raise subprocess.TimeoutExpired(helper_cmd, outer_timeout_s, output=out, stderr=err) from None
        except BaseException:
            _emergency_cleanup_helper(helper_proc, state_file=state_file)
            raise

        if helper_proc.returncode != 0 or stdout or stderr:
            raise RuntimeError(
                f"supervisor helper failed (rc={helper_proc.returncode}): stdout={stdout!r} stderr={stderr!r}"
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
