#!/usr/bin/env python3
# SPDX-FileCopyrightText: Björn Roberg
# SPDX-License-Identifier: EUPL-1.2
"""In-process subreaper CLI test suite for dev/smoke_run.py run (D-RQ22FRPXTSJNXIVN).

Uses the shared in-process subreaper harness (dev/smoke_test_harness.py) so every
test proves zero leaked descendants to confirmed ECHILD and zero leaked
smoke-xvfb-* directories inside per-test TemporaryDirectory() roots.
"""

from __future__ import annotations

from contextlib import ExitStack, suppress
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import random
import re
import shlex
import shutil
import signal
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
    REPO_ROOT,
    TEMP_PREFIX,
    WAIT_STOPPED_SNIPPET,
    X11_SOCKET_SNIPPET,
    XLIB_OPEN_SNIPPET,
    assert_socket_gone_or_replaced,
    create_trap_ps_dir,
    defer_termination,
    leaked_xvfb_dirs,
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
SMOKE_TASK = str(REPO_ROOT / "mise-tasks" / "smoke")
SMOKE_RESUME = str(REPO_ROOT / "dev" / "smoke-resume.sh")

_STDIN_EXEC_WRAPPER = (
    "import os, sys; "
    "fd = os.open(sys.argv[1], os.O_RDONLY); "
    "os.dup2(fd, 0); "
    "os.close(fd); "
    "os.execv(sys.executable, [sys.executable, '-B', *sys.argv[2:]])"
)

_SIGCHLD_IGN_EXEC_WRAPPER = (
    "import os, signal, sys; "
    "signal.signal(signal.SIGCHLD, signal.SIG_IGN); "
    "os.execv(sys.executable, [sys.executable, '-B', *sys.argv[1:]])"
)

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

_TEST_SERVER_CODE = textwrap.dedent("""
    import os, signal, socket, sys, time
    mode = sys.argv[1]
    if mode == "early-die":
        print("server: fatal init error", flush=True)
        raise SystemExit(3)
    if mode == "early-die-23":
        print("server: fatal init error 23", flush=True)
        raise SystemExit(23)
    if mode == "never-ready":
        print("server: hanging before readiness", flush=True)
        while True:
            time.sleep(1)
    pid_file = os.environ.get("TEST_SERVER_PID_FILE")
    if pid_file:
        tmp = pid_file + ".tmp"
        with open(tmp, "w", encoding="ascii") as pf:
            pf.write(f"{os.getpid()}\\n")
        os.replace(tmp, pid_file)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        s.listen(4)
        print(f"Horse & Sword server up: test on 127.0.0.1:{s.getsockname()[1]}, 1 seats", flush=True)
        stop = False
        def _on_term(_sig, _f):
            global stop
            stop = True
        signal.signal(signal.SIGTERM, _on_term)
        s.settimeout(0.05)
        while not stop:
            try:
                conn, _ = s.accept()
            except TimeoutError:
                continue
            with conn:
                conn.sendall(b"PONG\\n")
            if mode == "die-after-accept":
                print("server: dying before client finishes", flush=True)
                raise SystemExit(0)
            if mode == "die23-after-accept":
                print("server: dying 23 before client finishes", flush=True)
                raise SystemExit(23)
    if mode != "silent-shutdown":
        print("server: clean shutdown", flush=True)
""")

# Says it is up on its standard error, as the game's server does, and prints on its standard output a whole line with a
# word for its client, a line that never ends, or nothing before it ends.
_TEST_PRINTING_SERVER_CODE = textwrap.dedent("""
    import sys, time
    mode = sys.argv[1]
    print("server up: test on 127.0.0.1:43210, 1 seats", file=sys.stderr, flush=True)
    if mode == "line":
        print("join with 127.0.0.1:43210/letters9 now", flush=True)
    elif mode == "half":
        print("join with 127.0.0.1:43210/lett", end="", flush=True)
    time.sleep(2.0 if mode == "exit" else 60.0)
""")


_TEST_CLIENT_CODE = XLIB_OPEN_SNIPPET + X11_SOCKET_SNIPPET + textwrap.dedent("""
    import ctypes, json, os, socket, sys, time
    host, port_s = sys.argv[1].split(":")
    delay_s = float(sys.argv[2])
    exit_rc = int(sys.argv[3])
    expect_xvfb = sys.argv[4] == "1"
    sock_out = sys.argv[5]
    if expect_xvfb:
        disp = os.environ.get("DISPLAY")
        xauth = os.environ.get("XAUTHORITY")
        if not disp or not xauth:
            raise SystemExit(f"expected Xvfb DISPLAY and XAUTHORITY, got DISPLAY={disp!r} XAUTHORITY={xauth!r}")
        x11 = load_xlib()
        dpy = x11.XOpenDisplay(None)
        if not dpy:
            raise SystemExit("client failed to open Xvfb display")
        if sock_out:
            with open(sock_out, "w", encoding="utf-8") as sf:
                json.dump(x11_socket(disp), sf)
        x11.XCloseDisplay(dpy)
    with socket.create_connection((host, int(port_s)), timeout=5.0) as c:
        if c.recv(64).decode("utf-8", "replace").strip() != "PONG":
            raise SystemExit("unexpected server reply")
    wait_pid_file = os.environ.get("TEST_WAIT_SERVER_PID_FILE")
    if wait_pid_file:
        dl = time.monotonic() + 5.0
        while not os.path.isfile(wait_pid_file) and time.monotonic() < dl:
            time.sleep(0.01)
        if os.path.isfile(wait_pid_file):
            with open(wait_pid_file, encoding="ascii") as pf:
                srv_pid = int(pf.read().strip())
            while time.monotonic() < dl:
                try:
                    with open(f"/proc/{srv_pid}/stat", "rb") as sf:
                        raw = sf.read()
                    cols = raw[raw.rfind(b")") + 2 :].split() if b")" in raw else []
                    if not cols or cols[0] in (b"Z", b"X", b"x"):
                        break
                except OSError:
                    break
                time.sleep(0.01)
    if delay_s > 0:
        time.sleep(delay_s)
    if len(sys.argv) > 6:
        print(f"client: literal={sys.argv[6]}", flush=True)
    print(f"client: connected to {port_s} ok", flush=True)
    if exit_rc != 0:
        raise SystemExit(exit_rc)
""")

_STUB_SERVER_CODE = textwrap.dedent("""
    import json, os, signal, socket, sys, time, uuid

    args = sys.argv[1:]

    def _opt(flag):
        return args[args.index(flag) + 1] if flag in args else None

    port_arg = _opt("--port")
    hosting = _opt("--hosting") or "default"
    save_path = _opt("--save")
    resume_path = _opt("--resume")
    internet = _opt("--internet")

    # only the server started again where it was, for the client that stayed, names a port
    if port_arg != "0" and not (resume_path is not None and hosting == "strike_apart"):
        print(f"stub-server: expected --port 0, got {port_arg!r}", file=sys.stderr, flush=True)
        raise SystemExit(11)
    # one opened to the internet draws the code of its battle or goes on with the one kept beside the save it resumes
    code = ""
    if internet is not None:
        if resume_path is not None:
            with open(f"{resume_path}.code", "r", encoding="ascii") as cf:
                code = cf.read().strip()
        else:
            code = "c0de" + uuid.uuid4().hex[:26]
        if save_path is not None:
            with open(f"{save_path}.code", "w", encoding="ascii") as cf:
                cf.write(f"{code}\\n")
    expected_key = None
    saved_key = None
    if resume_path is not None:
        if not (os.path.isfile(resume_path) and os.path.getsize(resume_path) > 0):
            print(f"stub-server: missing or empty --resume {resume_path!r}", file=sys.stderr, flush=True)
            raise SystemExit(12)
        with open(resume_path, "r", encoding="ascii") as rf:
            expected_key = rf.read().strip()
        if not expected_key:
            print(f"stub-server: blank key in --resume {resume_path!r}", file=sys.stderr, flush=True)
            raise SystemExit(12)
        saved_key = expected_key

    rec_dir = os.environ.get("STUB_RECORD_DIR")
    if rec_dir:
        rec = {
            "kind": "server",
            "argv0": os.environ.get("STUB_ARGV0"),
            "argv": args,
            "port_arg": port_arg,
            "hosting": hosting,
            "save": save_path,
            "resume": resume_path,
            "xdg": os.environ.get("XDG_STATE_HOME"),
            "lp": os.environ.get("LP_NUM_THREADS"),
            "mise_task_name": os.environ.get("MISE_TASK_NAME"),
            "mise_task_file": os.environ.get("MISE_TASK_FILE"),
        }
        tmp = os.path.join(rec_dir, f"srv-{os.getpid()}-{uuid.uuid4().hex}.tmp")
        dst = tmp[:-4] + ".json"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(rec, f)
        os.replace(tmp, dst)

    is_join_server = hosting == "default" and save_path is None and resume_path is None and internet is None
    join_srv_mode = os.environ.get("STUB_JOIN_SERVER_MODE", "")
    join_srv_pid_file = os.environ.get("STUB_JOIN_SERVER_PID_FILE")
    if is_join_server and join_srv_mode == "early_exit23":
        print("stub-server: join server early exit 23", file=sys.stderr, flush=True)
        raise SystemExit(23)

    if os.environ.get("STUB_BAD_PORT") == "1":
        print("Horse & Sword server up: broken line without valid port", file=sys.stderr, flush=True)
        time.sleep(10)
        raise SystemExit(0)

    is_resume_server1 = bool(save_path and save_path.endswith("battle.save") and resume_path is None)
    stop = False
    stood_still = False

    def _on_term(_sig, _frame):
        global stop
        stop = True

    def _on_cont(_sig, _frame):
        global stood_still
        stood_still = True

    if is_resume_server1 and os.environ.get("STUB_SERVER1_IGNORE_SIGTERM") == "1":
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
    else:
        signal.signal(signal.SIGTERM, _on_term)
    signal.signal(signal.SIGCONT, _on_cont)

    early_ready = os.environ.get("STUB_SERVER1_EARLY_READY_FILE")
    if early_ready and is_resume_server1:
        resume_dir = os.path.dirname(save_path)
        if not os.path.isdir(resume_dir):
            raise SystemExit(f"stub-server: missing resume dir {resume_dir!r}")
        tmp = early_ready + ".tmp"
        with open(tmp, "w", encoding="ascii") as ef:
            ef.write(f"{os.getpid()} {resume_dir} {time.monotonic():.6f}\\n")
        os.replace(tmp, early_ready)
        dl = time.monotonic() + 30.0
        while not stop and time.monotonic() < dl:
            time.sleep(0.02)
        raise SystemExit(0)

    def _recv_line(sock):
        sock.settimeout(5.0)
        buf = bytearray()
        while b"\\n" not in buf and len(buf) < 4096:
            chunk = sock.recv(256)
            if not chunk:
                break
            buf.extend(chunk)
        return bytes(buf).split(b"\\n", 1)[0].decode("ascii", "replace").strip()

    conns = []
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(("127.0.0.1", int(port_arg)))
            s.listen(8)
            port = s.getsockname()[1]
            pid_file = os.environ.get("STUB_SERVER1_PID_FILE")
            if pid_file and save_path and save_path.endswith("battle.save") and resume_path is None:
                tmp = pid_file + ".tmp"
                with open(tmp, "w", encoding="ascii") as pf:
                    pf.write(f"{os.getpid()}\\n")
                os.replace(tmp, pid_file)
            if is_join_server and join_srv_pid_file:
                tmp = join_srv_pid_file + ".tmp"
                with open(tmp, "w", encoding="ascii") as pf:
                    pf.write(f"{os.getpid()}\\n")
                os.replace(tmp, join_srv_pid_file)
            if resume_path is not None:
                print(f"host: resumed from {resume_path}", file=sys.stderr, flush=True)
            print(f"Horse & Sword server up: {hosting} on 127.0.0.1:{port}, 1 seats", file=sys.stderr, flush=True)
            if internet is not None:
                print(f"{internet}:{port}/{code}", flush=True)
                print("stub-server: what is printed above holds the battle's code", file=sys.stderr, flush=True)
            s.settimeout(0.05)
            reported_still = False
            while not stop:
                if stood_still and not reported_still:
                    print("host: stood still", file=sys.stderr, flush=True)
                    reported_still = True
                try:
                    conn, _ = s.accept()
                except TimeoutError:
                    continue
                except OSError:
                    break
                try:
                    req = _recv_line(conn)
                    words = req[4:].split() if req.startswith("KEY ") else []
                    # a key, and after it the code where this server asks for one
                    if not words or words[1:] != ([code] if code else []):
                        conn.sendall(b"ERR_KEY\\n")
                        conn.close()
                        continue
                    client_key = words[0]
                    if resume_path is None:
                        saved_key = client_key
                        conn.sendall(b"PONG\\n")
                        if is_join_server and join_srv_mode == "exit23_after_accept":
                            conns.append(conn)
                            print("stub-server: join server exiting 23 after accept", file=sys.stderr, flush=True)
                            raise SystemExit(23)
                    elif client_key == expected_key:
                        print("host: seat taken again by its key", file=sys.stderr, flush=True)
                        conn.sendall(b"PONG\\n")
                    else:
                        print(
                            f"host: key mismatch got={client_key!r} expected={expected_key!r}",
                            file=sys.stderr,
                            flush=True,
                        )
                        conn.sendall(b"ERR_KEY\\n")
                    conns.append(conn)
                except OSError:
                    conn.close()
    finally:
        for c in conns:
            try:
                c.close()
            except OSError:
                pass
    if save_path is not None and saved_key:
        with open(save_path, "w", encoding="ascii") as sf:
            sf.write(f"{saved_key}\\n")
        print("host: saved tick", file=sys.stderr, flush=True)
    raise SystemExit(0)
""")

_STUB_CLIENT_CODE = XLIB_OPEN_SNIPPET + X11_SOCKET_SNIPPET + WAIT_STOPPED_SNIPPET + textwrap.dedent("""
    import ctypes, json, os, socket, sys, time, uuid

    args = sys.argv[1:]

    def _opt(flag):
        return args[args.index(flag) + 1] if flag in args else None

    scenario = _opt("--scenario") or ""
    join_addr = _opt("--join")
    key_file = _opt("--key-file")
    frames = _opt("--frames")

    disp = os.environ.get("DISPLAY")
    xauth = os.environ.get("XAUTHORITY")
    if not disp or not xauth:
        raise SystemExit(f"stub-client: missing DISPLAY/XAUTHORITY ({disp!r}, {xauth!r})")
    x11 = load_xlib()
    dpy = x11.XOpenDisplay(None)
    if not dpy:
        raise SystemExit("stub-client: XOpenDisplay failed")
    sock_info = x11_socket(disp)
    x11.XCloseDisplay(dpy)

    key_token = None
    join_code = ""
    if join_addr:
        returning = False
        if not key_file:
            # where a client keeps its key without --key-file: under its state folder
            key_file = os.path.join(os.environ["XDG_STATE_HOME"], "kept.key")
            returning = os.path.isfile(key_file)
        join_addr_bare, _, join_code = join_addr.partition("/")
        if returning:
            with open(key_file, "r", encoding="ascii") as kf:
                key_token = kf.read().strip()
            if not key_token:
                raise SystemExit(f"stub-client: empty key file {key_file!r}")
        else:
            if os.path.exists(key_file):
                raise SystemExit(f"stub-client: expected fresh key file {key_file!r}")
            key_token = f"key-{os.getpid()}-{uuid.uuid4().hex}"
            with open(key_file, "x", encoding="ascii") as kf:
                kf.write(f"{key_token}\\n")
    elif key_file:
        raise SystemExit(f"stub-client: unexpected --key-file for local scenario {scenario!r}")

    rec_dir = os.environ.get("STUB_RECORD_DIR")
    if rec_dir:
        rec = {
            "kind": "client",
            "argv0": os.environ.get("STUB_ARGV0"),
            "scenario": scenario,
            "argv": args,
            "join": join_addr,
            "key_file": key_file,
            "key_token": key_token,
            "frames": frames,
            "xdg": os.environ.get("XDG_STATE_HOME"),
            "lp": os.environ.get("LP_NUM_THREADS"),
            "display": disp,
            "xauth": xauth,
            "sock": sock_info,
            "mise_task_name": os.environ.get("MISE_TASK_NAME"),
            "mise_task_file": os.environ.get("MISE_TASK_FILE"),
        }
        tmp = os.path.join(rec_dir, f"cli-{os.getpid()}-{uuid.uuid4().hex}.tmp")
        dst = tmp[:-4] + ".json"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(rec, f)
        os.replace(tmp, dst)

    conn = None
    if join_addr:
        host, port_s = join_addr_bare.split(":")
        conn = socket.create_connection((host, int(port_s)), timeout=5.0)
        try:
            conn.settimeout(5.0)
            conn.sendall(f"KEY {key_token} {join_code}\\n".encode("ascii"))
            reply_buf = bytearray()
            while b"\\n" not in reply_buf and len(reply_buf) < 256:
                chunk = conn.recv(64)
                if not chunk:
                    break
                reply_buf.extend(chunk)
            reply = bytes(reply_buf).split(b"\\n", 1)[0].decode("utf-8", "replace").strip()
            if reply != "PONG":
                raise SystemExit(f"stub-client: unexpected server reply {reply!r}")
        except BaseException:
            conn.close()
            raise

    try:
        ready_file = os.environ.get("STUB_SIGNAL_READY_FILE")
        if key_file and os.path.basename(key_file) == "strike.key":
            # the client that stays while its server is ended and started again where it was
            print("client: first snapshot", flush=True)
            conn.settimeout(15.0)
            try:
                while conn.recv(64):
                    pass
            except ConnectionResetError:
                pass
            conn.close()
            dl = time.monotonic() + 15.0
            while True:
                try:
                    conn = socket.create_connection((host, int(port_s)), timeout=5.0)
                    break
                except ConnectionRefusedError:
                    if time.monotonic() > dl:
                        raise
                    time.sleep(0.02)
            conn.sendall(f"KEY {key_token} {join_code}\\n".encode("ascii"))
            if conn.recv(64) != b"PONG\\n":
                raise SystemExit("stub-client: the server started again did not take the key")
            print("client: the host has started again, and is asked for the player's place anew", flush=True)
            print("client: first snapshot", flush=True)
            print("battle-render bench: stub", flush=True)
            print("every frame: stub", flush=True)
            raise SystemExit(0)

        if frames == "100000":
            print("client: first snapshot", flush=True)
            pid_file = os.environ.get("STUB_SERVER1_PID_FILE")
            sock_out = os.environ.get("STUB_SOCK_JSON")
            if ready_file and pid_file:
                dl = time.monotonic() + 10.0
                while not os.path.isfile(pid_file) and time.monotonic() < dl:
                    time.sleep(0.01)
                with open(pid_file, encoding="ascii") as pf:
                    srv_pid = int(pf.read().strip())
                wait_until_stopped(srv_pid, timeout_s=10.0)
                if sock_out:
                    tmp = sock_out + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as sf:
                        json.dump(sock_info, sf)
                    os.replace(tmp, sock_out)
                tmp = ready_file + ".tmp"
                with open(tmp, "w", encoding="ascii") as rf:
                    rf.write(f"{os.getpid()} {srv_pid}\\n")
                os.replace(tmp, ready_file)
                time.sleep(60)
            elif conn is not None:
                conn.settimeout(15.0)
                while conn.recv(64):
                    pass
            raise SystemExit(0)

        if ready_file and scenario == "render_gate_strike":
            time.sleep(60)
            raise SystemExit(0)

        is_join_client = bool(key_file and os.path.basename(key_file) == "render_gate_join.key")
        if is_join_client and os.environ.get("STUB_JOIN_CLIENT_WAIT_SERVER_EXIT") == "1" and conn is not None:
            conn.settimeout(10.0)
            try:
                while conn.recv(64):
                    pass
            except ConnectionResetError:
                pass
            join_srv_pid_file = os.environ.get("STUB_JOIN_SERVER_PID_FILE")
            if join_srv_pid_file:
                dl = time.monotonic() + 5.0
                while not os.path.isfile(join_srv_pid_file) and time.monotonic() < dl:
                    time.sleep(0.01)
                if os.path.isfile(join_srv_pid_file):
                    with open(join_srv_pid_file, encoding="ascii") as pf:
                        srv_pid = int(pf.read().strip())
                    while time.monotonic() < dl:
                        try:
                            with open(f"/proc/{srv_pid}/stat", "rb") as sf:
                                raw = sf.read()
                            cols = raw[raw.rfind(b")") + 2 :].split() if b")" in raw else []
                            if not cols or cols[0] in (b"Z", b"X", b"x"):
                                break
                        except OSError:
                            break
                        time.sleep(0.01)
            raise SystemExit(0)

        fail_scen = os.environ.get("STUB_FAIL_SCENARIO", "")
        fail_mode = os.environ.get("STUB_FAIL_MODE", "")
        fail_matches = bool(fail_scen) and (
            is_join_client if fail_scen == "render_gate_join" else (scenario == fail_scen and not is_join_client)
        )
        if fail_matches:
            wait_file = os.environ.get("STUB_FAIL_WAIT_FILE")
            if wait_file:
                dl = time.monotonic() + 15.0
                while not os.path.isfile(wait_file) and time.monotonic() < dl:
                    time.sleep(0.01)
                if not os.path.isfile(wait_file):
                    raise SystemExit(f"stub-client: wait file {wait_file!r} never appeared")
            if fail_mode == "exit42":
                print(f"stub-client: {scenario} failing with 42", file=sys.stderr, flush=True)
                raise SystemExit(42)
            if fail_mode == "exit23":
                print(f"stub-client: {scenario} failing with 23", file=sys.stderr, flush=True)
                raise SystemExit(23)
            if fail_mode == "no_blows":
                print(
                    "client: 0 blows struck: 0 hit, 0 stopped, 0 missed, 0 verdicts before their blow landed; "
                    "0 blows at the avatar, 0 stopped",
                    file=sys.stderr,
                    flush=True,
                )
                raise SystemExit(0)
            if fail_mode == "no_ruled":
                print(
                    "client: 2 blows struck: 0 hit, 0 stopped, 0 missed, 0 verdicts before their blow landed; "
                    "0 blows at the avatar, 0 stopped",
                    file=sys.stderr,
                    flush=True,
                )
                raise SystemExit(0)
            if fail_mode == "empty_map":
                print("shadow maps: blocks\\n  map 1: 7 / 9\\n  map 2: 8 / 9\\n  map 3: 0 / 0", flush=True)
                raise SystemExit(0)
            if fail_mode == "map_too_many":
                print("shadow maps: blocks\\n  map 1: 7 / 9\\n  map 2: 8 / 9\\nmost blocks: 9", flush=True)
                raise SystemExit(0)

        if args == ["--frames=1"]:
            print("client: first snapshot", flush=True)
        elif scenario == "render_gate_command":
            print("shadow maps: blocks\\n  map 1: 7 / 9\\n  map 2: 8 / 9\\n  map 3: 1 / 9\\nmost blocks: 9", flush=True)
        elif scenario == "render_gate_spectate":
            print("shadow maps: blocks\\n  map 1: 7 / 9\\nmost blocks: 9", flush=True)
        elif scenario == "render_gate_melee":
            print(
                "client: 3 blows struck: 2 hit, 1 stopped, 0 missed, 0 verdicts before their blow landed; "
                "1 blows at the avatar, 0 stopped",
                file=sys.stderr,
                flush=True,
            )
        elif scenario == "render_gate_strike":
            print(
                "client: 2 blows struck: 0 hit, 0 stopped, 2 missed, 0 verdicts before their blow landed; "
                "0 blows at the avatar, 0 stopped",
                file=sys.stderr,
                flush=True,
            )
    finally:
        if conn is not None:
            conn.close()
    raise SystemExit(0)
""")


def _load_smoke_run_module() -> object:
    spec = importlib.util.spec_from_file_location("_smoke_run_module_under_test", SMOKE_RUN)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"failed to create module spec for {SMOKE_RUN}")
    mod = importlib.util.module_from_spec(spec)
    with mock.patch.object(sys, "dont_write_bytecode", True):
        spec.loader.exec_module(mod)
    return mod


@unittest.skipUnless(sys.platform == "linux", "dev/smoke_run.py requires Linux PR_SET_CHILD_SUBREAPER and Xvfb")
class SmokeRunCliTests(unittest.TestCase):
    _trap_tmp: tempfile.TemporaryDirectory[str]
    _trap_bin: str

    @classmethod
    def setUpClass(cls) -> None:
        cls._trap_tmp = tempfile.TemporaryDirectory(prefix=TEMP_PREFIX)
        cls._trap_bin = create_trap_ps_dir(cls._trap_tmp.name)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._trap_tmp.cleanup()

    def _env(
        self,
        extra: dict[str, str] | None = None,
        *,
        drop: tuple[str, ...] = (),
    ) -> dict[str, str]:
        env = {k: v for k, v in os.environ.items() if not k.startswith("STUB_")}
        env.pop("DISPLAY", None)
        env.pop("XAUTHORITY", None)
        env.pop("MISE_TASK_NAME", None)
        env.pop("MISE_TASK_FILE", None)
        for key in drop:
            env.pop(key, None)
        env["PATH"] = f"{self._trap_bin}:{env.get('PATH', '')}"
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if extra:
            env.update(extra)
        return env

    def _run_smoke(
        self,
        *cli_args: str,
        env: dict[str, str] | None = None,
        timeout_s: float = 20.0,
        signal_on_ready: tuple[str, int] | None = None,
        ready_timeout_s: float = 10.0,
    ) -> CliResult:
        return run_cli(
            [sys.executable, "-B", SMOKE_RUN, *cli_args],
            env=self._env() if env is None else env,
            timeout_s=timeout_s,
            signal_on_ready=signal_on_ready,
            ready_timeout_s=ready_timeout_s,
        )

    def _run_smoke_stdin(
        self,
        manifest_path: str,
        *cli_args: str,
        env: dict[str, str] | None = None,
        timeout_s: float = 20.0,
        signal_on_ready: tuple[str, int] | None = None,
        ready_timeout_s: float = 10.0,
    ) -> CliResult:
        return run_cli(
            [sys.executable, "-B", "-c", _STDIN_EXEC_WRAPPER, manifest_path, SMOKE_RUN, *cli_args],
            env=self._env() if env is None else env,
            timeout_s=timeout_s,
            signal_on_ready=signal_on_ready,
            ready_timeout_s=ready_timeout_s,
        )

    def _write_manifest(self, td: str, name: str, payload: object) -> str:
        path = os.path.join(td, name)
        text = payload if isinstance(payload, str) else json.dumps(payload)
        Path(path).write_text(text, encoding="utf-8")
        return path

    def test_trap_ps_is_armed(self) -> None:
        res = run_cli(["ps"], env=self._env(), timeout_s=5.0)
        self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (99, False, []), res)
        self.assertIn("TRAP", res.stderr)

    def test_help_and_cli_validation_exit_2_no_side_effects(self) -> None:
        for flag in ("-h", "--help"):
            with self.subTest(help_flag=flag):
                res = self._run_smoke(flag, timeout_s=10.0)
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
                self.assertIn("xvfb", res.stdout)
                self.assertIn("exec", res.stdout)
                self.assertIn("run", res.stdout)
                self.assertIn("--run-dir", res.stdout)
                self.assertIn("--jobs", res.stdout)
                self.assertIn("--manifest", res.stdout)
                self.assertEqual(res.stderr, "")

        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_dir = os.path.join(td, "should-not-exist")
            reg_file = os.path.join(td, "a-file")
            sym_file = os.path.join(td, "sym-to-file")
            sym_loop = os.path.join(td, "sym-loop")
            bad_utf8 = os.path.join(td, "bad-utf8.json")
            Path(reg_file).write_text("x", encoding="utf-8")
            os.symlink(reg_file, sym_file)
            os.symlink(sym_loop, sym_loop)
            Path(bad_utf8).write_bytes(b"\xff\xfe\xfd")
            ok_manifest = self._write_manifest(td, "ok.json", [{"name": "ok", "cmd": ["true"]}])

            bad_jobs = ("", "0", "-1", "1025", "abc", "\u0662", "1_0", " 1", "1\n", "9" * 5000)
            bad_cli: list[tuple[list[str], dict[str, str] | None]] = [
                (["run"], None),
                (["run", "--run-dir", run_dir], None),
                (["run", "--manifest", ok_manifest], None),
                (["run", "--run-dir", "", "--manifest", ok_manifest], None),
                (["run", "--run-dir=", "--manifest", ok_manifest], None),
                (["run", "--run-dir", reg_file, "--manifest", ok_manifest], None),
                (["run", "--run-dir", sym_file, "--manifest", ok_manifest], None),
                (["run", "--run-dir", sym_loop, "--manifest", ok_manifest], None),
                (["run", "--run-dir", os.path.join(reg_file, "sub"), "--manifest", ok_manifest], None),
                (["run", "--run-dir", run_dir, "--manifest", ""], None),
                (["run", "--run-dir", run_dir, "--manifest", "-"], None),
                (["run", "--run-dir", run_dir, "--manifest", td], None),
                (["run", "--run-dir", run_dir, "--manifest", bad_utf8], None),
                (["run", "--run-dir", run_dir, "--manifest", os.path.join(td, "missing.json")], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, "--jobs"], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, "--extra", "1"], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, "--extra=1"], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, os.fsdecode(b"--\xff"), "1"], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, os.fsdecode(b"--\xff=1")], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, "pos"], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, "--"], None),
                (["run", "--run-dir", run_dir, "--jobs", "1", "--jobs=2", "--manifest", ok_manifest], None),
                (["run", "--run-dir", run_dir, "--run-dir", run_dir, "--manifest", ok_manifest], None),
                (["run", "--run-dir", run_dir, "--manifest", ok_manifest, "--manifest", ok_manifest], None),
                *((["run", "--run-dir", run_dir, "--manifest", ok_manifest, "--jobs", j], None) for j in bad_jobs),
                *(
                    (["run", "--run-dir", run_dir, "--manifest", ok_manifest], {"SMOKE_JOBS": j})
                    for j in bad_jobs
                    if j != ""
                ),
            ]
            for args, extra_env in bad_cli:
                with self.subTest(args=args, extra_env=extra_env):
                    res = self._run_smoke(*args, env=self._env(extra_env, drop=("SMOKE_JOBS",)), timeout_s=10.0)
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertFalse(os.path.exists(run_dir))

            huge_repeat = "a{" + ("9" * 5000) + "}"
            deep_re = ("(" * 5000) + "a" + (")" * 5000)
            bad_manifests: list[tuple[str, str]] = [
                ("malformed_json", "{not json"),
                ("empty_array", "[]"),
                ("top_object", "{}"),
                ("non_object_item", "[1]"),
                ("dup_json_key", '[{"name":"a","cmd":["true"],"cmd":["false"]}]'),
                ("json_nan", '[{"name":"a","cmd":["true"],"timeout":NaN}]'),
                ("json_inf", '[{"name":"a","cmd":["true"],"timeout":Infinity}]'),
                ("deep_json", ("[" * 5000) + ("]" * 5000)),
                ("unknown_key", json.dumps([{"name": "u", "cmd": ["true"], "bogus": 1}])),
                ("slug_escape", json.dumps([{"name": "../escape", "cmd": ["true"]}])),
                ("slug_slash", json.dumps([{"name": "a/b", "cmd": ["true"]}])),
                ("slug_hidden", json.dumps([{"name": ".hidden", "cmd": ["true"]}])),
                ("slug_long", json.dumps([{"name": "a" * 65, "cmd": ["true"]}])),
                ("slug_newline", json.dumps([{"name": "ok\n", "cmd": ["true"]}])),
                ("slug_dup", json.dumps([{"name": "dup", "cmd": ["true"]}, {"name": "dup", "cmd": ["true"]}])),
                (
                    "collision_srv_first",
                    json.dumps([
                        {"name": "a", "server_cmd": ["true"], "client_cmd": ["true"]},
                        {"name": "a.server", "cmd": ["true"]},
                    ]),
                ),
                (
                    "collision_cmd_first",
                    json.dumps([
                        {"name": "a.server", "cmd": ["true"]},
                        {"name": "a", "server_cmd": ["true"], "client_cmd": ["true"]},
                    ]),
                ),
                ("missing_cmds", json.dumps([{"name": "none"}])),
                ("half_srv", json.dumps([{"name": "halfsrv", "server_cmd": ["true"]}])),
                ("half_cli", json.dumps([{"name": "halfcli", "client_cmd": ["true"]}])),
                ("both_modes", json.dumps([{"name": "both", "cmd": ["true"], "server_cmd": ["true"], "client_cmd": ["true"]}])),
                ("srv_only_re_on_cmd", json.dumps([{"name": "s1", "cmd": ["true"], "expect_server_regex": "ok"}])),
                ("srv_only_null_on_cmd", json.dumps([{"name": "s2", "cmd": ["true"], "expect_server_regex": None}])),
                ("srv_only_to_on_cmd", json.dumps([{"name": "s3", "cmd": ["true"], "server_start_timeout": 5}])),
                ("srv_only_fc_on_cmd", json.dumps([{"name": "s4", "cmd": ["true"], "server_fail_exit_code": 1}])),
                ("srv_only_fc_null_on_cmd", json.dumps([{"name": "s5", "cmd": ["true"], "server_fail_exit_code": None}])),
                ("sfc_true", json.dumps([{"name": "sfc1", "server_cmd": ["true"], "client_cmd": ["true"], "server_fail_exit_code": True}])),
                ("sfc_false", json.dumps([{"name": "sfc2", "server_cmd": ["true"], "client_cmd": ["true"], "server_fail_exit_code": False}])),
                ("sfc_zero", json.dumps([{"name": "sfc3", "server_cmd": ["true"], "client_cmd": ["true"], "server_fail_exit_code": 0}])),
                ("sfc_high", json.dumps([{"name": "sfc4", "server_cmd": ["true"], "client_cmd": ["true"], "server_fail_exit_code": 256}])),
                ("sfc_float", json.dumps([{"name": "sfc5", "server_cmd": ["true"], "client_cmd": ["true"], "server_fail_exit_code": 1.5}])),
                ("sfc_str", json.dumps([{"name": "sfc6", "server_cmd": ["true"], "client_cmd": ["true"], "server_fail_exit_code": "1"}])),
                ("pt_index0", json.dumps([{"name": "pt0", "server_cmd": ["true"], "client_cmd": [{"port_template": "bin-{port}"}]}])),
                ("pt_missing_ph", json.dumps([{"name": "pt1", "server_cmd": ["true"], "client_cmd": ["true", {"port_template": "127.0.0.1:8080"}]}])),
                ("pt_empty", json.dumps([{"name": "pt2", "server_cmd": ["true"], "client_cmd": ["true", {"port_template": ""}]}])),
                ("pt_int", json.dumps([{"name": "pt3", "server_cmd": ["true"], "client_cmd": ["true", {"port_template": 123}]}])),
                ("pt_null", json.dumps([{"name": "pt4", "server_cmd": ["true"], "client_cmd": ["true", {"port_template": None}]}])),
                ("pt_extra_key", json.dumps([{"name": "pt5", "server_cmd": ["true"], "client_cmd": ["true", {"port_template": "127.0.0.1:{port}", "extra": 1}]}])),
                ("pt_unknown_key", json.dumps([{"name": "pt6", "server_cmd": ["true"], "client_cmd": ["true", {"other": "{port}"}]}])),
                ("pt_empty_dict", json.dumps([{"name": "pt7", "server_cmd": ["true"], "client_cmd": ["true", {}]}])),
                ("pt_nul", json.dumps([{"name": "pt8", "server_cmd": ["true"], "client_cmd": ["true", {"port_template": "127.0.0.1:{port}\u0000x"}]}])),
                ("pt_in_cmd", json.dumps([{"name": "pt9", "cmd": ["echo", {"port_template": "127.0.0.1:{port}"}]}])),
                ("pt_in_server_cmd", json.dumps([{"name": "pt10", "server_cmd": ["echo", {"port_template": "127.0.0.1:{port}"}], "client_cmd": ["true"]}])),
                ("pt_non_str_arg", json.dumps([{"name": "pt11", "server_cmd": ["true"], "client_cmd": ["true", 123]}])),
                ("pr_index0", json.dumps([{"name": "pr0", "server_cmd": ["true"], "client_cmd": [{"printed_template": "bin-{port}"}]}])),
                ("pr_missing_ph", json.dumps([{"name": "pr1", "server_cmd": ["true"], "client_cmd": ["true", {"printed_template": "127.0.0.1:"}]}])),
                ("pr_and_pt", json.dumps([{"name": "pr2", "server_cmd": ["true"], "client_cmd": ["true", {"printed_template": "{port}", "port_template": "{port}"}]}])),
                ("empty_cmd", json.dumps([{"name": "ec", "cmd": []}])),
                ("empty_argv0", json.dumps([{"name": "e0", "cmd": [""]}])),
                ("nul_name", json.dumps([{"name": "nul\u0000name", "cmd": ["true"]}])),
                ("nul_cmd", json.dumps([{"name": "nulcmd", "cmd": ["echo", "a\u0000b"]}])),
                ("nul_env", json.dumps([{"name": "nulenv", "cmd": ["true"], "env": {"K": "a\u0000b"}}])),
                ("env_eq_key", json.dumps([{"name": "eq", "cmd": ["true"], "env": {"A=B": "1"}}])),
                ("env_empty_key", json.dumps([{"name": "ek", "cmd": ["true"], "env": {"": "1"}}])),
                ("env_not_dict", json.dumps([{"name": "ed", "cmd": ["true"], "env": []}])),
                ("xvfb_not_bool", json.dumps([{"name": "xb", "cmd": ["true"], "xvfb": "true"}])),
                ("cwd_missing", json.dumps([{"name": "cm", "cmd": ["true"], "cwd": os.path.join(td, "no-cwd")}])),
                ("cwd_file", json.dumps([{"name": "cf", "cmd": ["true"], "cwd": reg_file}])),
                ("fc_bool", json.dumps([{"name": "fc1", "cmd": ["true"], "fail_exit_code": True}])),
                ("fc_zero", json.dumps([{"name": "fc2", "cmd": ["true"], "fail_exit_code": 0}])),
                ("fc_high", json.dumps([{"name": "fc3", "cmd": ["true"], "fail_exit_code": 256}])),
                ("fc_float", json.dumps([{"name": "fc4", "cmd": ["true"], "fail_exit_code": 1.5}])),
                ("bad_screen", json.dumps([{"name": "sc1", "cmd": ["true"], "screen": "0x10x24"}])),
                ("big_screen", json.dumps([{"name": "sc2", "cmd": ["true"], "screen": f"{'9' * 5000}x10x24"}])),
                ("to_zero", json.dumps([{"name": "t1", "cmd": ["true"], "timeout": 0}])),
                ("to_bool", json.dumps([{"name": "t2", "cmd": ["true"], "timeout": True}])),
                ("to_underscore", json.dumps([{"name": "t3", "cmd": ["true"], "timeout": "1_0"}])),
                ("to_space", json.dumps([{"name": "t4", "cmd": ["true"], "timeout": " 1.0"}])),
                ("to_str_inf", json.dumps([{"name": "t5", "cmd": ["true"], "timeout": "1e500"}])),
                ("to_big_int", '[{"name":"t6","cmd":["true"],"timeout":' + ("9" * 5000) + "}]"),
                ("to_ovf_int", '[{"name":"t7","cmd":["true"],"timeout":' + ("1" + "0" * 400) + "}]"),
                ("srv_to_neg", json.dumps([{"name": "st1", "server_cmd": ["true"], "client_cmd": ["true"], "server_start_timeout": -1}])),
                ("re_syntax", json.dumps([{"name": "r1", "cmd": ["true"], "expect_regex": "[unclosed"}])),
                ("re_overflow", json.dumps([{"name": "r2", "cmd": ["true"], "expect_regex": "a{4294967296}"}])),
                ("re_digit_limit_valueerror", json.dumps([{"name": "r3", "cmd": ["true"], "expect_regex": huge_repeat}])),
                ("re_deep", json.dumps([{"name": "r4", "cmd": ["true"], "expect_regex": deep_re}])),
                ("forbid_syntax", json.dumps([{"name": "f1", "cmd": ["true"], "forbid_regex": "("}])),
                ("forbid_digit_limit_valueerror", json.dumps([{"name": "f2", "cmd": ["true"], "forbid_regex": huge_repeat}])),
                ("srv_re_syntax", json.dumps([{"name": "sr1", "server_cmd": ["true"], "client_cmd": ["true"], "expect_server_regex": "("}])),
                ("srv_re_overflow", json.dumps([{"name": "sr2", "server_cmd": ["true"], "client_cmd": ["true"], "expect_server_regex": "a{4294967296}"}])),
                ("srv_re_digit_limit_valueerror", json.dumps([{"name": "sr3", "server_cmd": ["true"], "client_cmd": ["true"], "expect_server_regex": huge_repeat}])),
            ]
            for label, mtext in bad_manifests:
                mpath = self._write_manifest(td, f"bad-{label}.json", mtext)
                with self.subTest(manifest=label, via="file"):
                    res = self._run_smoke("run", "--run-dir", run_dir, "--manifest", mpath, timeout_s=10.0)
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertFalse(os.path.exists(run_dir))

            # Verify stdin manifest validation normalization as well (including 5,000-digit regex ValueError).
            for label in ("malformed_json", "re_digit_limit_valueerror", "forbid_digit_limit_valueerror", "collision_srv_first"):
                mpath = os.path.join(td, f"bad-{label}.json")
                with self.subTest(manifest=label, via="stdin"):
                    res = self._run_smoke_stdin(mpath, "run", "--run-dir", run_dir, "--manifest", "-", timeout_s=10.0)
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertFalse(os.path.exists(run_dir))

            if os.geteuid() != 0:
                with self.subTest(case="unwritable_run_dir_parent"):
                    ro_dir = os.path.join(td, "readonly")
                    os.mkdir(ro_dir, 0o700)
                    try:
                        os.chmod(ro_dir, 0o500)
                        res = self._run_smoke(
                            "run", "--run-dir", os.path.join(ro_dir, "child"), "--manifest", ok_manifest, timeout_s=10.0
                        )
                        self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
                        self.assertTrue(res.stderr.strip(), res)
                        self.assertNotIn("Traceback", res.stderr)
                    finally:
                        os.chmod(ro_dir, 0o700)

    def test_exec_subcommand_validation_timeout_signals_and_subreaper(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            bad_exec = (
                ["exec"],
                ["exec", "--"],
                ["exec", "true"],
                ["exec", "--", ""],
                ["exec", "--timeout"],
                ["exec", "--timeout", "0", "--", "true"],
                ["exec", "--timeout", "-1", "--", "true"],
                ["exec", "--timeout", "abc", "--", "true"],
                ["exec", "--timeout", "5", "--timeout=5", "--", "true"],
                ["exec", "--unknown", "1", "--", "true"],
                ["exec", "--dir", td, "--", "true"],
            )
            for args in bad_exec:
                with self.subTest(bad_exec=args):
                    res = self._run_smoke(*args, timeout_s=10.0)
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)

            with self.subTest(case="exit_codes_and_streaming"):
                r_ok = self._run_smoke(
                    "exec",
                    "--",
                    sys.executable,
                    "-B",
                    "-c",
                    "import sys; print('OUT:' + repr(sys.argv[1])); print('ERR:ok', file=sys.stderr)",
                    "",
                )
                self.assertEqual((r_ok.returncode, r_ok.timed_out, r_ok.leaked_pids), (0, False, []), r_ok)
                self.assertEqual(r_ok.stdout.strip(), "OUT:''")
                self.assertEqual(r_ok.stderr.strip(), "ERR:ok")

                r_42 = self._run_smoke("exec", "--", sys.executable, "-B", "-c", "raise SystemExit(42)")
                self.assertEqual((r_42.returncode, r_42.timed_out, r_42.leaked_pids), (42, False, []), r_42)

                r_127 = self._run_smoke("exec", "--", os.path.join(td, "no-such-binary"))
                self.assertEqual((r_127.returncode, r_127.timed_out, r_127.leaked_pids), (127, False, []), r_127)
                self.assertIn("smoke_run exec:", r_127.stderr)

                non_exec = os.path.join(td, "non-exec")
                Path(non_exec).write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
                os.chmod(non_exec, 0o644)
                r_126 = self._run_smoke("exec", "--", non_exec)
                self.assertEqual((r_126.returncode, r_126.timed_out, r_126.leaked_pids), (126, False, []), r_126)
                self.assertIn("smoke_run exec:", r_126.stderr)

            with self.subTest(case="timeout_124"):
                r_to = self._run_smoke(
                    "exec", "--timeout", "0.5", "--", sys.executable, "-B", "-c", "import time; time.sleep(60)"
                )
                self.assertEqual((r_to.returncode, r_to.timed_out, r_to.leaked_pids), (124, False, []), r_to)
                self.assertIn("timed out", r_to.stderr)

            spawn_code = WAIT_STOPPED_SNIPPET + textwrap.dedent("""
                import os, signal, subprocess, sys, time
                det_ign_code, ign_ready, term_seen, ready_f, mode = sys.argv[1:6]
                _pg_child = subprocess.Popen(
                    [sys.executable, "-B", "-c", "import time; time.sleep(60)"],
                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                )
                devnull = dict(
                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True
                )
                _det_ign = subprocess.Popen([sys.executable, "-B", "-c", det_ign_code, ign_ready, term_seen], **devnull)
                _det_stop = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(60)"], **devnull)
                dl = time.monotonic() + 10.0
                while not os.path.isfile(ign_ready) and time.monotonic() < dl:
                    time.sleep(0.01)
                if not os.path.isfile(ign_ready):
                    raise SystemExit("det_ign never armed SIGTERM handler")
                os.kill(_det_stop.pid, signal.SIGSTOP)
                wait_until_stopped(_det_stop.pid)
                if mode == "exit7":
                    os._exit(7)
                tmp = ready_f + ".tmp"
                with open(tmp, "w", encoding="ascii") as rf:
                    rf.write(f"{os.getpid()} {_pg_child.pid} {_det_ign.pid} {_det_stop.pid}\\n")
                os.replace(tmp, ready_f)
                time.sleep(60)
            """)
            with self.subTest(case="sigterm_with_live_and_sigstop_detached_grandchildren"):
                ign_ready = os.path.join(td, "exec-sig-ign-ready")
                term_seen = os.path.join(td, "exec-sig-term-seen")
                ready_f = os.path.join(td, "exec-sig-ready")
                r_sig = self._run_smoke(
                    "exec",
                    "--",
                    sys.executable,
                    "-B",
                    "-c",
                    spawn_code,
                    _IDEMPOTENT_TERM_MARKER_CODE,
                    ign_ready,
                    term_seen,
                    ready_f,
                    "wait",
                    timeout_s=20.0,
                    signal_on_ready=(ready_f, signal.SIGTERM),
                    ready_timeout_s=10.0,
                )
                self.assertEqual((r_sig.returncode, r_sig.timed_out, r_sig.leaked_pids), (143, False, []), r_sig)
                self.assertTrue(os.path.isfile(ign_ready) and os.path.isfile(term_seen))

            with self.subTest(case="normal_exit_drains_lingering_and_detached_children"):
                ign_ready = os.path.join(td, "exec-exit-ign-ready")
                term_seen = os.path.join(td, "exec-exit-term-seen")
                ready_f = os.path.join(td, "exec-exit-ready")
                r_ex = self._run_smoke(
                    "exec",
                    "--",
                    sys.executable,
                    "-B",
                    "-c",
                    spawn_code,
                    _IDEMPOTENT_TERM_MARKER_CODE,
                    ign_ready,
                    term_seen,
                    ready_f,
                    "exit7",
                    timeout_s=20.0,
                )
                self.assertEqual((r_ex.returncode, r_ex.timed_out, r_ex.leaked_pids), (7, False, []), r_ex)
                self.assertTrue(os.path.isfile(ign_ready) and os.path.isfile(term_seen))

    def test_log_and_state_path_safety_nofollow_hardlink_fifo(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_dir = os.path.join(td, "run")
            os.mkdir(run_dir)
            secret_target = os.path.join(td, "secret.txt")
            secret_text = "DO_NOT_LEAK_OR_CLOBBER\n"
            Path(secret_target).write_text(secret_text, encoding="utf-8")

            secret_dir = os.path.join(td, "secret-dir")
            os.mkdir(secret_dir)
            secret_dir_sentinel = os.path.join(secret_dir, "keep.txt")
            Path(secret_dir_sentinel).write_text("KEEP_ME\n", encoding="utf-8")

            # Symlink at log and server.log.
            os.symlink(secret_target, os.path.join(run_dir, "sym.log"))
            m_sym = self._write_manifest(td, "sym.json", [{"name": "sym", "cmd": ["echo", "CLOBBER"]}])
            r_sym = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_sym, timeout_s=10.0)
            self.assertEqual((r_sym.timed_out, r_sym.leaked_pids), (False, []), r_sym)
            self.assertNotEqual(r_sym.returncode, 0, r_sym)
            self.assertNotIn("DO_NOT_LEAK_OR_CLOBBER", r_sym.stderr)
            self.assertEqual(Path(secret_target).read_text(encoding="utf-8"), secret_text)

            os.symlink(secret_target, os.path.join(run_dir, "symsrv.server.log"))
            m_symsrv = self._write_manifest(
                td, "symsrv.json", [{"name": "symsrv", "server_cmd": ["echo", "CLOBBER"], "client_cmd": ["true"]}]
            )
            r_symsrv = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_symsrv, timeout_s=10.0)
            self.assertEqual((r_symsrv.timed_out, r_symsrv.leaked_pids), (False, []), r_symsrv)
            self.assertNotEqual(r_symsrv.returncode, 0, r_symsrv)
            self.assertNotIn("DO_NOT_LEAK_OR_CLOBBER", r_symsrv.stderr)
            self.assertEqual(Path(secret_target).read_text(encoding="utf-8"), secret_text)

            # Hard link (st_nlink == 2) at log and server.log.
            os.link(secret_target, os.path.join(run_dir, "hlink.log"))
            m_hl = self._write_manifest(td, "hl.json", [{"name": "hlink", "cmd": ["echo", "CLOBBER"]}])
            r_hl = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_hl, timeout_s=10.0)
            self.assertEqual((r_hl.timed_out, r_hl.leaked_pids), (False, []), r_hl)
            self.assertNotEqual(r_hl.returncode, 0, r_hl)
            self.assertNotIn("DO_NOT_LEAK_OR_CLOBBER", r_hl.stderr)
            self.assertEqual(Path(secret_target).read_text(encoding="utf-8"), secret_text)

            os.link(secret_target, os.path.join(run_dir, "hlinksrv.server.log"))
            m_hlsrv = self._write_manifest(
                td, "hlsrv.json", [{"name": "hlinksrv", "server_cmd": ["echo", "CLOBBER"], "client_cmd": ["true"]}]
            )
            r_hlsrv = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_hlsrv, timeout_s=10.0)
            self.assertEqual((r_hlsrv.timed_out, r_hlsrv.leaked_pids), (False, []), r_hlsrv)
            self.assertNotEqual(r_hlsrv.returncode, 0, r_hlsrv)
            self.assertNotIn("DO_NOT_LEAK_OR_CLOBBER", r_hlsrv.stderr)
            self.assertEqual(Path(secret_target).read_text(encoding="utf-8"), secret_text)

            # Symlink at state dir must never delete target directory.
            os.symlink(secret_dir, os.path.join(run_dir, "symstate.state"))
            m_ss = self._write_manifest(td, "ss.json", [{"name": "symstate", "cmd": ["true"]}])
            r_ss = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_ss, timeout_s=10.0)
            self.assertEqual((r_ss.timed_out, r_ss.leaked_pids), (False, []), r_ss)
            self.assertNotEqual(r_ss.returncode, 0, r_ss)
            self.assertEqual(Path(secret_dir_sentinel).read_text(encoding="utf-8"), "KEEP_ME\n")

            # Readerless FIFO and FIFO with active reader on both log and server.log must fail promptly without writing.
            os.mkfifo(os.path.join(run_dir, "fifo_nr.log"))
            m_fnr = self._write_manifest(td, "fnr.json", [{"name": "fifo_nr", "cmd": ["echo", "NO_BLOCK"]}])
            r_fnr = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_fnr, timeout_s=5.0)
            self.assertEqual((r_fnr.timed_out, r_fnr.leaked_pids), (False, []), r_fnr)
            self.assertNotEqual(r_fnr.returncode, 0, r_fnr)

            for part_name, filename, part_obj in (
                ("fifo_r", "fifo_r.log", {"name": "fifo_r", "cmd": ["echo", "NO_BLOCK"]}),
                (
                    "fifo_srv",
                    "fifo_srv.server.log",
                    {"name": "fifo_srv", "server_cmd": ["echo", "NO_BLOCK"], "client_cmd": ["true"]},
                ),
            ):
                with self.subTest(fifo=part_name):
                    fifo_path = os.path.join(run_dir, filename)
                    os.mkfifo(fifo_path)
                    m_fifo = self._write_manifest(td, f"{part_name}.json", [part_obj])
                    rfd = os.open(fifo_path, os.O_RDONLY | os.O_NONBLOCK)
                    try:
                        r_fifo = self._run_smoke(
                            "run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_fifo, timeout_s=5.0
                        )
                        self.assertEqual((r_fifo.timed_out, r_fifo.leaked_pids), (False, []), r_fifo)
                        self.assertNotEqual(r_fifo.returncode, 0, r_fifo)
                        try:
                            fifo_data = os.read(rfd, 64)
                        except BlockingIOError:
                            fifo_data = b""
                        self.assertEqual(fifo_data, b"")
                    finally:
                        os.close(rfd)

            # Re-running over an existing single-link log + state dir (with locked 000 subdir) succeeds cleanly.
            reuse_state = os.path.join(run_dir, "reuse.state")
            locked_sub = os.path.join(reuse_state, "locked")
            os.makedirs(locked_sub, mode=0o700)
            os.chmod(locked_sub, 0o000)
            Path(run_dir, "reuse.log").write_text("OLD_STALE_CONTENT\n", encoding="utf-8")
            m_reuse = self._write_manifest(
                td,
                "reuse.json",
                [{
                    "name": "reuse",
                    "cmd": [sys.executable, "-B", "-c", "print('FRESH_CONTENT')"],
                    "expect_regex": r"^FRESH_CONTENT$",
                    "forbid_regex": r"OLD_STALE_CONTENT",
                }],
            )
            r_reuse = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", m_reuse, timeout_s=10.0)
            self.assertEqual((r_reuse.returncode, r_reuse.timed_out, r_reuse.leaked_pids), (0, False, []), r_reuse)
            self.assertEqual(Path(run_dir, "reuse.log").read_text(encoding="utf-8").strip(), "FRESH_CONTENT")

    def test_parallel_execution_isolation_lp_threads_xvfb_and_regex_checks(self) -> None:
        mod = _load_smoke_run_module()
        expected_phys = mod._physical_core_count()  # type: ignore[attr-defined]
        self.assertGreaterEqual(expected_phys, 1)

        # Verify physical-core topology counting ignores SMT siblings and honors sched_getaffinity.
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as fake_sys:
            for cpu_idx, (pkg, die, core) in enumerate([(0, 0, 0), (0, 0, 0), (0, 0, 1), (0, 0, 1)]):
                topo = Path(fake_sys, f"cpu{cpu_idx}", "topology")
                topo.mkdir(parents=True)
                (topo / "physical_package_id").write_text(f"{pkg}\n", encoding="ascii")
                (topo / "die_id").write_text(f"{die}\n", encoding="ascii")
                (topo / "core_id").write_text(f"{core}\n", encoding="ascii")
            real_isdir = os.path.isdir
            real_listdir = os.listdir
            real_open = open

            def _fake_isdir(p: str) -> bool:
                return True if p == "/sys/devices/system/cpu" else real_isdir(p)

            def _fake_listdir(p: str) -> list[str]:
                return real_listdir(fake_sys) if p == "/sys/devices/system/cpu" else real_listdir(p)

            def _fake_open(p: object, *args: object, **kwargs: object) -> object:
                if isinstance(p, str) and p.startswith("/sys/devices/system/cpu/"):
                    p = os.path.join(fake_sys, p.removeprefix("/sys/devices/system/cpu/"))
                return real_open(p, *args, **kwargs)  # type: ignore[call-overload]

            with (
                mock.patch.object(mod.os, "sched_getaffinity", return_value={0, 1, 2, 3}),  # type: ignore[attr-defined]
                mock.patch.object(mod.os.path, "isdir", side_effect=_fake_isdir),  # type: ignore[attr-defined]
                mock.patch.object(mod.os, "listdir", side_effect=_fake_listdir),  # type: ignore[attr-defined]
                mock.patch("builtins.open", side_effect=_fake_open),
            ):
                self.assertEqual(mod._physical_core_count(), 2)  # type: ignore[attr-defined]
            with (
                mock.patch.object(mod.os, "sched_getaffinity", return_value={0, 1}),  # type: ignore[attr-defined]
                mock.patch.object(mod.os.path, "isdir", side_effect=_fake_isdir),  # type: ignore[attr-defined]
                mock.patch.object(mod.os, "listdir", side_effect=_fake_listdir),  # type: ignore[attr-defined]
                mock.patch("builtins.open", side_effect=_fake_open),
            ):
                self.assertEqual(mod._physical_core_count(), 1)  # type: ignore[attr-defined]

        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            real_run, link_run, active_dir, seen_dir, part_cwd = (
                os.path.join(td, n) for n in ("real-run", "link-run", "active", "seen", "part-cwd")
            )
            for d in (real_run, active_dir, seen_dir, part_cwd):
                os.mkdir(d)
            os.symlink(real_run, link_run)
            xvfb_sock_json = os.path.join(td, "xvfb-part-sock.json")

            par_code = textwrap.dedent("""
                import json, os, sys, time
                adir, sdir, name, barrier = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] == "1"
                marker = os.path.join(adir, name)
                with open(marker, "w", encoding="ascii"):
                    pass
                peak = len(os.listdir(adir))
                if barrier:
                    dl = time.monotonic() + 5.0
                    while len(os.listdir(adir)) < 2 and time.monotonic() < dl:
                        time.sleep(0.01)
                    peak = max(peak, len(os.listdir(adir)))
                    with open(os.path.join(sdir, name), "w", encoding="ascii"):
                        pass
                    while len(os.listdir(sdir)) < 2 and time.monotonic() < dl:
                        time.sleep(0.01)
                else:
                    peak = max(peak, len(os.listdir(adir)))
                os.unlink(marker)
                print(json.dumps({
                    "peak": peak,
                    "xdg": os.environ["XDG_STATE_HOME"],
                    "lp": int(os.environ["LP_NUM_THREADS"]),
                    "cwd": os.getcwd(),
                }))
            """)
            xvfb_part_code = XLIB_OPEN_SNIPPET + X11_SOCKET_SNIPPET + textwrap.dedent("""
                import ctypes, json, os, sys
                x11 = load_xlib()
                dpy = x11.XOpenDisplay(None)
                if not dpy:
                    raise SystemExit("XOpenDisplay failed")
                with open(sys.argv[1], "w", encoding="utf-8") as sf:
                    json.dump(x11_socket(os.environ["DISPLAY"]), sf)
                x11.XCloseDisplay(dpy)
                print("XVFB_PART_OK")
            """)
            biglog_code = "print('EARLY_MARKER_LINE_ONE')\nfor _ in range(140):\n    print('x' * 1024)\n"
            manifest = [
                {"name": "p1", "cwd": part_cwd, "cmd": [sys.executable, "-B", "-c", par_code, active_dir, seen_dir, "p1", "1"]},
                {
                    "name": "p2",
                    "cmd": [sys.executable, "-B", "-c", par_code, active_dir, seen_dir, "p2", "1"],
                    "env": {"LP_NUM_THREADS": "7"},
                },
                {"name": "p3", "cmd": [sys.executable, "-B", "-c", par_code, active_dir, seen_dir, "p3", "0"]},
                {
                    "name": "xvfb_ok",
                    "xvfb": True,
                    "screen": "320x240x24",
                    "cmd": [sys.executable, "-B", "-c", xvfb_part_code, xvfb_sock_json],
                    "expect_regex": r"^XVFB_PART_OK$",
                    "forbid_regex": r"SHOULD_NOT_APPEAR",
                },
                {
                    "name": "biglog",
                    "cmd": [sys.executable, "-B", "-c", biglog_code],
                    "expect_regex": r"^EARLY_MARKER_LINE_ONE$",
                    "forbid_regex": r"^FORBIDDEN_ABSENT$",
                },
            ]
            m_par = self._write_manifest(td, "par.json", manifest)
            # Exercise --manifest - via stdin wrapper AND SMOKE_JOBS=2 + oversized inherited LP_NUM_THREADS=999.
            res = self._run_smoke_stdin(
                m_par,
                "run",
                "--run-dir",
                link_run,
                "--manifest",
                "-",
                env=self._env({"SMOKE_JOBS": "2", "LP_NUM_THREADS": "999"}),
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
            canon = os.path.realpath(real_run)
            self.assertEqual(leaked_xvfb_dirs(canon), [])
            sinfo = json.loads(Path(xvfb_sock_json).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])
            for name in ("p1", "p2", "p3", "xvfb_ok", "biglog"):
                self.assertIn(f"PASS {name}", res.stdout)
                self.assertTrue(os.path.isfile(os.path.join(canon, f"{name}.log")))
                self.assertTrue(os.path.isdir(os.path.join(canon, f"{name}.state")))
            infos = [json.loads(Path(canon, f"{n}.log").read_text(encoding="utf-8")) for n in ("p1", "p2", "p3")]
            self.assertEqual(
                (infos[0]["xdg"], infos[1]["xdg"], infos[0]["cwd"], infos[1]["lp"]),
                (os.path.join(canon, "p1.state"), os.path.join(canon, "p2.state"), os.path.realpath(part_cwd), 7),
            )
            self.assertEqual(infos[0]["lp"], max(1, expected_phys // 2))
            self.assertEqual(max(x["peak"] for x in infos), 2)

            # Full-log (>64KB) expect_regex miss and forbid_regex hit both fail with bounded diagnostic tail.
            m_miss = self._write_manifest(
                td, "miss.json", [{"name": "miss", "cmd": [sys.executable, "-B", "-c", biglog_code], "expect_regex": r"^NOT_PRESENT$"}]
            )
            r_miss = self._run_smoke("run", "--run-dir", link_run, "--jobs", "1", "--manifest", m_miss)
            self.assertEqual((r_miss.returncode, r_miss.timed_out, r_miss.leaked_pids), (1, False, []), r_miss)
            self.assertIn("expect_regex not matched", r_miss.stderr)
            self.assertIn("truncated to last", r_miss.stderr)

            m_forbid = self._write_manifest(
                td,
                "forbid.json",
                [{
                    "name": "forbid_hit",
                    "cmd": [sys.executable, "-B", "-c", biglog_code],
                    "forbid_regex": r"^EARLY_MARKER_LINE_ONE$",
                    "fail_exit_code": 9,
                }],
            )
            r_forbid = self._run_smoke("run", "--run-dir", link_run, "--jobs", "1", "--manifest", m_forbid)
            self.assertEqual((r_forbid.returncode, r_forbid.timed_out, r_forbid.leaked_pids), (9, False, []), r_forbid)
            self.assertIn("forbid_regex matched", r_forbid.stderr)
            self.assertIn("truncated to last", r_forbid.stderr)

            # Upper --jobs bound (1024) is accepted and clamps LP_NUM_THREADS to >= 1.
            m_maxj = self._write_manifest(
                td,
                "maxjobs.json",
                [{
                    "name": "maxj",
                    "cmd": [sys.executable, "-B", "-c", "import os; print(os.environ['LP_NUM_THREADS'])"],
                    "expect_regex": r"^1$",
                }],
            )
            r_maxj = self._run_smoke("run", "--run-dir", link_run, "--jobs", "1024", "--manifest", m_maxj)
            self.assertEqual((r_maxj.returncode, r_maxj.timed_out, r_maxj.leaked_pids), (0, False, []), r_maxj)

    def test_server_client_port_substitution_liveness_and_failures(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            sock_json = os.path.join(td, "srv-ok-sock.json")
            r1 = os.path.join(td, "r1")
            m_ok = self._write_manifest(
                td,
                "srv-ok.json",
                [{
                    "name": "srv_ok",
                    "xvfb": True,
                    "screen": "320x240x24",
                    "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "normal"],
                    "client_cmd": [
                        sys.executable,
                        "-B",
                        "-c",
                        _TEST_CLIENT_CODE,
                        {"port_template": "127.0.0.1:{port}"},
                        "0",
                        "0",
                        "1",
                        sock_json,
                        "literal-{port}",
                    ],
                    "expect_regex": r"^client: literal=literal-\{port\}\nclient: connected to [0-9]+ ok$",
                    "forbid_regex": r"ERROR",
                    "expect_server_regex": r"^server: clean shutdown$",
                }],
            )
            r_ok = self._run_smoke("run", "--run-dir", r1, "--jobs", "1", "--manifest", m_ok)
            self.assertEqual((r_ok.returncode, r_ok.timed_out, r_ok.leaked_pids), (0, False, []), r_ok)
            self.assertIn("PASS srv_ok", r_ok.stdout)
            self.assertEqual(leaked_xvfb_dirs(r1), [])
            self.assertTrue(os.path.isfile(os.path.join(r1, "srv_ok.log")))
            self.assertTrue(os.path.isfile(os.path.join(r1, "srv_ok.server.log")))
            sinfo = json.loads(Path(sock_json).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

            # Non-Xvfb server/client ignores bogus DISPLAY/XAUTHORITY in inherited environment.
            with self.subTest(case="non_xvfb_ignores_bogus_display"):
                m_nonx = self._write_manifest(
                    td,
                    "srv-nonx.json",
                    [{
                        "name": "srv_nonx",
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "normal"],
                        "client_cmd": [
                            sys.executable,
                            "-B",
                            "-c",
                            _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"},
                            "0",
                            "0",
                            "0",
                            "",
                        ],
                        "expect_regex": r"^client: connected to [0-9]+ ok$",
                        "expect_server_regex": r"^server: clean shutdown$",
                    }],
                )
                r_nonx = self._run_smoke(
                    "run",
                    "--run-dir",
                    os.path.join(td, "r1-nonx"),
                    "--jobs",
                    "1",
                    "--manifest",
                    m_nonx,
                    env=self._env({"DISPLAY": ":999", "XAUTHORITY": "/nonexistent"}),
                )
                self.assertEqual((r_nonx.returncode, r_nonx.timed_out, r_nonx.leaked_pids), (0, False, []), r_nonx)
                self.assertIn("PASS srv_nonx", r_nonx.stdout)

            # Early server exit before readiness fails promptly with server exit code.
            t0 = time.monotonic()
            m_early = self._write_manifest(
                td,
                "srv-early.json",
                [{
                    "name": "srv_early",
                    "server_start_timeout": 15.0,
                    "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "early-die"],
                    "client_cmd": [
                        sys.executable,
                        "-B",
                        "-c",
                        _TEST_CLIENT_CODE,
                        {"port_template": "127.0.0.1:{port}"},
                        "0",
                        "0",
                        "0",
                        "",
                    ],
                }],
            )
            r_early = self._run_smoke("run", "--run-dir", os.path.join(td, "r2"), "--jobs", "1", "--manifest", m_early)
            self.assertLess(time.monotonic() - t0, 5.0)
            self.assertEqual((r_early.returncode, r_early.timed_out, r_early.leaked_pids), (3, False, []), r_early)
            self.assertIn("server: fatal init error", r_early.stderr)

            # Server crashes before client finishes -> fails post-client liveness check.
            m_dead = self._write_manifest(
                td,
                "srv-dead.json",
                [{
                    "name": "srv_dead",
                    "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "die-after-accept"],
                    "client_cmd": [
                        sys.executable,
                        "-B",
                        "-c",
                        _TEST_CLIENT_CODE,
                        {"port_template": "127.0.0.1:{port}"},
                        "0.25",
                        "0",
                        "0",
                        "",
                    ],
                }],
            )
            r_dead = self._run_smoke("run", "--run-dir", os.path.join(td, "r3"), "--jobs", "1", "--manifest", m_dead)
            self.assertEqual((r_dead.returncode, r_dead.timed_out, r_dead.leaked_pids), (1, False, []), r_dead)
            self.assertIn("server exited before client finished", r_dead.stderr)

            # Server startup timeout (server never prints readiness line).
            t0 = time.monotonic()
            m_sto = self._write_manifest(
                td,
                "srv-sto.json",
                [{
                    "name": "srv_sto",
                    # Long enough for the server to say that it hangs, on a busy host too.
                    "server_start_timeout": 3.0,
                    "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "never-ready"],
                    "client_cmd": [
                        sys.executable,
                        "-B",
                        "-c",
                        _TEST_CLIENT_CODE,
                        {"port_template": "127.0.0.1:{port}"},
                        "0",
                        "0",
                        "0",
                        "",
                    ],
                }],
            )
            r_sto = self._run_smoke("run", "--run-dir", os.path.join(td, "r4"), "--jobs", "1", "--manifest", m_sto)
            self.assertLess(time.monotonic() - t0, 13.0)
            self.assertEqual((r_sto.timed_out, r_sto.leaked_pids), (False, []), r_sto)
            self.assertNotEqual(r_sto.returncode, 0, r_sto)
            self.assertIn("server readiness timed out", r_sto.stderr)
            self.assertIn("server: hanging before readiness", r_sto.stderr)

            # Part timeout expiring during server startup maps to exit 124.
            m_pto = self._write_manifest(
                td,
                "srv-pto.json",
                [{
                    "name": "srv_pto",
                    "timeout": 0.4,
                    "server_start_timeout": 15.0,
                    "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "never-ready"],
                    "client_cmd": [
                        sys.executable,
                        "-B",
                        "-c",
                        _TEST_CLIENT_CODE,
                        {"port_template": "127.0.0.1:{port}"},
                        "0",
                        "0",
                        "0",
                        "",
                    ],
                }],
            )
            r_pto = self._run_smoke("run", "--run-dir", os.path.join(td, "r5"), "--jobs", "1", "--manifest", m_pto)
            self.assertEqual((r_pto.returncode, r_pto.timed_out, r_pto.leaked_pids), (124, False, []), r_pto)
            self.assertIn("timed out", r_pto.stderr)

            # Client non-zero exit code preservation (raw and with fail_exit_code override).
            for fc, expected_rc in ((None, 23), (1, 1)):
                with self.subTest(client_fail_exit_code=fc):
                    part: dict[str, object] = {
                        "name": "cli_fail",
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "normal"],
                        "client_cmd": [
                            sys.executable,
                            "-B",
                            "-c",
                            _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"},
                            "0",
                            "23",
                            "0",
                            "",
                        ],
                    }
                    if fc is not None:
                        part["fail_exit_code"] = fc
                    m_cf = self._write_manifest(td, f"cf-{fc}.json", [part])
                    r_cf = self._run_smoke("run", "--run-dir", os.path.join(td, f"r6-{fc}"), "--jobs", "1", "--manifest", m_cf)
                    self.assertEqual((r_cf.returncode, r_cf.timed_out, r_cf.leaked_pids), (expected_rc, False, []), r_cf)
                    self.assertIn("client exit code 23", r_cf.stderr)

            # server_fail_exit_code=1 maps server failures to 1, preserves client exit codes and part.timeout (124),
            # and defers to fail_exit_code when both are set.
            srv_pid_f = os.path.join(td, "sfc-srv.pid")
            sfc_cases: list[tuple[str, dict[str, object], int, str]] = [
                (
                    "client_exit_23_preserved",
                    {
                        "name": "sfc_cli23",
                        "server_fail_exit_code": 1,
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "normal"],
                        "client_cmd": [
                            sys.executable, "-B", "-c", _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"}, "0", "23", "0", "",
                        ],
                    },
                    23,
                    "client exit code 23",
                ),
                (
                    "early_server_exit_23_mapped_to_1",
                    {
                        "name": "sfc_early23",
                        "server_fail_exit_code": 1,
                        "server_start_timeout": 15.0,
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "early-die-23"],
                        "client_cmd": [
                            sys.executable, "-B", "-c", _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"}, "0", "0", "0", "",
                        ],
                    },
                    1,
                    "server exit 23",
                ),
                (
                    "server_exit_23_after_accept_mapped_to_1",
                    {
                        "name": "sfc_dead23",
                        "server_fail_exit_code": 1,
                        "env": {"TEST_SERVER_PID_FILE": srv_pid_f, "TEST_WAIT_SERVER_PID_FILE": srv_pid_f},
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "die23-after-accept"],
                        "client_cmd": [
                            sys.executable, "-B", "-c", _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"}, "0", "0", "0", "",
                        ],
                    },
                    1,
                    "server exited before client finished (exit 23)",
                ),
                (
                    "part_timeout_during_server_startup_still_124",
                    {
                        "name": "sfc_pto",
                        "server_fail_exit_code": 1,
                        "timeout": 0.4,
                        "server_start_timeout": 15.0,
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "never-ready"],
                        "client_cmd": [
                            sys.executable, "-B", "-c", _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"}, "0", "0", "0", "",
                        ],
                    },
                    124,
                    "timed out",
                ),
                (
                    "fail_exit_code_overrides_server_fail_exit_code",
                    {
                        "name": "sfc_override",
                        "fail_exit_code": 9,
                        "server_fail_exit_code": 1,
                        "server_start_timeout": 15.0,
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "early-die-23"],
                        "client_cmd": [
                            sys.executable, "-B", "-c", _TEST_CLIENT_CODE,
                            {"port_template": "127.0.0.1:{port}"}, "0", "0", "0", "",
                        ],
                    },
                    9,
                    "server exit 23",
                ),
            ]
            for sfc_label, sfc_part, exp_rc, exp_err in sfc_cases:
                with self.subTest(server_fail_exit_code_case=sfc_label):
                    if os.path.exists(srv_pid_f):
                        os.unlink(srv_pid_f)
                    m_sfc = self._write_manifest(td, f"sfc-{sfc_label}.json", [sfc_part])
                    r_sfc = self._run_smoke(
                        "run", "--run-dir", os.path.join(td, f"r-sfc-{sfc_label}"), "--jobs", "1", "--manifest", m_sfc
                    )
                    self.assertEqual((r_sfc.returncode, r_sfc.timed_out, r_sfc.leaked_pids), (exp_rc, False, []), r_sfc)
                    self.assertIn(exp_err, r_sfc.stderr)

            # expect_server_regex mismatch fails with server log dump.
            m_sre = self._write_manifest(
                td,
                "srv-sre.json",
                [{
                    "name": "srv_sre",
                    "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "silent-shutdown"],
                    "client_cmd": [
                        sys.executable,
                        "-B",
                        "-c",
                        _TEST_CLIENT_CODE,
                        {"port_template": "127.0.0.1:{port}"},
                        "0",
                        "0",
                        "0",
                        "",
                    ],
                    "expect_server_regex": r"^server: clean shutdown$",
                }],
            )
            r_sre = self._run_smoke("run", "--run-dir", os.path.join(td, "r7"), "--jobs", "1", "--manifest", m_sre)
            self.assertEqual((r_sre.returncode, r_sre.timed_out, r_sre.leaked_pids), (1, False, []), r_sre)
            self.assertIn("expect_server_regex not matched", r_sre.stderr)
            self.assertIn("--- FAIL srv_sre server log ---", r_sre.stderr)

    def test_a_client_is_given_a_word_its_server_printed_which_no_log_of_the_server_holds(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            def run(mode: str) -> tuple[object, str]:
                run_dir = os.path.join(td, f"r-{mode}")
                manifest = self._write_manifest(
                    td,
                    f"printed-{mode}.json",
                    [{
                        "name": "printed",
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_PRINTING_SERVER_CODE, mode],
                        "client_cmd": [
                            sys.executable,
                            "-B",
                            "-c",
                            "import sys; print('client: given ' + sys.argv[1])",
                            {"printed_template": "127.0.0.1:{port}/"},
                        ],
                        "server_start_timeout": 20.0 if mode != "half" else 3.0,
                        "expect_regex": r"^client: given 127\.0\.0\.1:43210/letters9$",
                    }],
                )
                return self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", manifest), run_dir

            res, run_dir = run("line")
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
            log = Path(run_dir, "printed.server.log").read_text(encoding="utf-8")
            self.assertIn("server up", log)
            self.assertNotIn("letters9", log)
            self.assertIn("letters9", Path(run_dir, "printed.server.out").read_text(encoding="utf-8"))

            # A word is taken from a whole line only, as what a line ends in is not yet told.
            res, _ = run("half")
            # the runner ends a server it gives up on, and says by what
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (128 + signal.SIGTERM, False, []), res)
            self.assertIn("server printed no word that begins with", res.stderr)
            self.assertNotIn("/lett", res.stderr + res.stdout)

            res, _ = run("exit")
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
            self.assertIn("server exited before printing", res.stderr)

    def test_fail_fast_sibling_cancellation_exit_codes_and_sigstop(self) -> None:
        sib_code = X11_SOCKET_SNIPPET + WAIT_STOPPED_SNIPPET + textwrap.dedent("""
            import json, os, signal, subprocess, sys, time
            print("SIBLING_PARTIAL_DIAGNOSTIC_LINE", flush=True)
            with open(sys.argv[2], "w", encoding="utf-8") as sf:
                json.dump(x11_socket(os.environ["DISPLAY"]), sf)
            _gc = subprocess.Popen(
                [sys.executable, "-B", "-c", "import time; time.sleep(60)"],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            os.kill(_gc.pid, signal.SIGSTOP)
            wait_until_stopped(_gc.pid)
            tmp = sys.argv[1] + ".tmp"
            with open(tmp, "w", encoding="utf-8") as rf:
                rf.write(f"{os.getpid()} {_gc.pid}\\n")
            os.replace(tmp, sys.argv[1])
            time.sleep(60)
        """)
        fail_code = textwrap.dedent("""
            import os, sys, time
            dl = time.monotonic() + 10.0
            while not os.path.isfile(sys.argv[1]) and time.monotonic() < dl:
                time.sleep(0.01)
            if not os.path.isfile(sys.argv[1]):
                raise SystemExit("sibling never signaled ready")
            print(f"FAILING_WITH_{sys.argv[2]}", flush=True)
            raise SystemExit(int(sys.argv[2]))
        """)
        for raw_code, fail_exit_code, expected in ((7, None, 7), (42, 1, 1)):
            with self.subTest(raw=raw_code, fail_exit_code=fail_exit_code), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
                run_dir, ready_f, sock_f, q_mark = (
                    os.path.join(td, n) for n in ("run", "ready", "sock.json", "queued-ran")
                )
                trig: dict[str, object] = {
                    "name": "trigger",
                    "cmd": [sys.executable, "-B", "-c", fail_code, ready_f, str(raw_code)],
                }
                if fail_exit_code is not None:
                    trig["fail_exit_code"] = fail_exit_code
                manifest = [
                    {
                        "name": "sibling",
                        "xvfb": True,
                        "screen": "320x240x24",
                        "cmd": [sys.executable, "-B", "-c", sib_code, ready_f, sock_f],
                    },
                    trig,
                    {"name": "queued", "cmd": [sys.executable, "-B", "-c", f"open({q_mark!r}, 'w').close()"]},
                ]
                mpath = self._write_manifest(td, "failfast.json", manifest)
                res = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "2", "--manifest", mpath)
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (expected, False, []), res)
                for needle in (
                    "FAIL trigger",
                    "CANCELLED sibling",
                    "CANCELLED queued",
                    "=== CANCELLED sibling (nonempty log) ===",
                    "SIBLING_PARTIAL_DIAGNOSTIC_LINE",
                    f"FAILING_WITH_{raw_code}",
                ):
                    self.assertIn(needle, res.stderr)
                self.assertNotIn("FAIL sibling", res.stderr)
                self.assertFalse(os.path.exists(q_mark))
                self.assertEqual(leaked_xvfb_dirs(run_dir), [])
                sinfo = json.loads(Path(sock_f).read_text(encoding="utf-8"))
                assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

    def test_sigint_and_sigterm_during_parallel_run_with_sigstop_and_xvfb(self) -> None:
        xvfb_part_code = X11_SOCKET_SNIPPET + WAIT_STOPPED_SNIPPET + textwrap.dedent("""
            import json, os, signal, subprocess, sys, time
            det_ign_code, ign_ready, term_seen, peer_ready, ready_f, sock_f = sys.argv[1:7]
            with open(sock_f, "w", encoding="utf-8") as sf:
                json.dump(x11_socket(os.environ["DISPLAY"]), sf)
            devnull = dict(
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True
            )
            _det_ign = subprocess.Popen([sys.executable, "-B", "-c", det_ign_code, ign_ready, term_seen], **devnull)
            _det_stop = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(60)"], **devnull)
            dl = time.monotonic() + 10.0
            while not os.path.isfile(ign_ready) and time.monotonic() < dl:
                time.sleep(0.01)
            if not os.path.isfile(ign_ready):
                raise SystemExit("det_ign never armed SIGTERM handler")
            os.kill(_det_stop.pid, signal.SIGSTOP)
            wait_until_stopped(_det_stop.pid)
            while not os.path.isfile(peer_ready) and time.monotonic() < dl:
                time.sleep(0.01)
            if not os.path.isfile(peer_ready):
                raise SystemExit("peer server-client part never became ready")
            tmp = ready_f + ".tmp"
            with open(tmp, "w", encoding="utf-8") as rf:
                rf.write(f"{os.getpid()} {_det_ign.pid} {_det_stop.pid}\\n")
            os.replace(tmp, ready_f)
            time.sleep(60)
        """)
        peer_client_code = textwrap.dedent("""
            import os, socket, sys, time
            host, port_s = sys.argv[1].split(":")
            peer_ready = sys.argv[2]
            with socket.create_connection((host, int(port_s)), timeout=5.0) as c:
                if c.recv(64).decode("utf-8", "replace").strip() != "PONG":
                    raise SystemExit("unexpected server reply")
            tmp = peer_ready + ".tmp"
            with open(tmp, "w", encoding="utf-8") as pf:
                pf.write("ready\\n")
            os.replace(tmp, peer_ready)
            time.sleep(60)
        """)
        for label, sig in (("SIGINT", signal.SIGINT), ("SIGTERM", signal.SIGTERM)):
            with self.subTest(signal=label), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
                run_dir, ign_ready, term_seen, peer_ready, ready_f, sock_f = (
                    os.path.join(td, n)
                    for n in ("run", "ign-ready", "term-seen", "peer-ready", "ready", "sock.json")
                )
                manifest = [
                    {
                        "name": "xvfb_part",
                        "xvfb": True,
                        "screen": "320x240x24",
                        "cmd": [
                            sys.executable,
                            "-B",
                            "-c",
                            xvfb_part_code,
                            _IDEMPOTENT_TERM_MARKER_CODE,
                            ign_ready,
                            term_seen,
                            peer_ready,
                            ready_f,
                            sock_f,
                        ],
                    },
                    {
                        "name": "srv_part",
                        "server_cmd": [sys.executable, "-B", "-c", _TEST_SERVER_CODE, "normal"],
                        "client_cmd": [
                            sys.executable,
                            "-B",
                            "-c",
                            peer_client_code,
                            {"port_template": "127.0.0.1:{port}"},
                            peer_ready,
                        ],
                    },
                ]
                mpath = self._write_manifest(td, "sig.json", manifest)
                res = self._run_smoke(
                    "run",
                    "--run-dir",
                    run_dir,
                    "--jobs",
                    "2",
                    "--manifest",
                    mpath,
                    timeout_s=20.0,
                    signal_on_ready=(ready_f, sig),
                    ready_timeout_s=10.0,
                )
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (128 + sig, False, []), res)
                self.assertTrue(os.path.isfile(ign_ready) and os.path.isfile(term_seen))
                self.assertEqual(leaked_xvfb_dirs(run_dir), [])
                sinfo = json.loads(Path(sock_f).read_text(encoding="utf-8"))
                assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

    def test_inherited_sigchld_sig_ign_and_detached_grandchildren_on_normal_exit(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_42 = os.path.join(td, "run-42")
            m_42 = self._write_manifest(
                td, "exit42.json", [{"name": "exit42", "cmd": [sys.executable, "-B", "-c", "raise SystemExit(42)"]}]
            )
            r_42 = run_cli(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    _SIGCHLD_IGN_EXEC_WRAPPER,
                    SMOKE_RUN,
                    "run",
                    "--run-dir",
                    run_42,
                    "--jobs",
                    "1",
                    "--manifest",
                    m_42,
                ],
                env=self._env(),
                timeout_s=15.0,
            )
            self.assertEqual((r_42.returncode, r_42.timed_out, r_42.leaked_pids), (42, False, []), r_42)

            run_det, ign_ready, term_seen = (os.path.join(td, n) for n in ("run-det", "ign-ready", "term-seen"))
            spawn_code = WAIT_STOPPED_SNIPPET + textwrap.dedent("""
                import os, signal, subprocess, sys, time
                if signal.getsignal(signal.SIGCHLD) != signal.SIG_DFL:
                    raise SystemExit("SIGCHLD was not restored to SIG_DFL")
                det_ign_code, ign_ready, term_seen = sys.argv[1:4]
                devnull = dict(
                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True
                )
                _det_ign = subprocess.Popen([sys.executable, "-B", "-c", det_ign_code, ign_ready, term_seen], **devnull)
                _det_stop = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(60)"], **devnull)
                dl = time.monotonic() + 10.0
                while not os.path.isfile(ign_ready) and time.monotonic() < dl:
                    time.sleep(0.01)
                if not os.path.isfile(ign_ready):
                    raise SystemExit("det_ign never armed SIGTERM handler")
                os.kill(_det_stop.pid, signal.SIGSTOP)
                wait_until_stopped(_det_stop.pid)
                os._exit(0)
            """)
            m_det = self._write_manifest(
                td,
                "detached.json",
                [{
                    "name": "detached",
                    "cmd": [sys.executable, "-B", "-c", spawn_code, _IDEMPOTENT_TERM_MARKER_CODE, ign_ready, term_seen],
                }],
            )
            r_det = run_cli(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    _SIGCHLD_IGN_EXEC_WRAPPER,
                    SMOKE_RUN,
                    "run",
                    "--run-dir",
                    run_det,
                    "--jobs",
                    "1",
                    "--manifest",
                    m_det,
                ],
                env=self._env(),
                timeout_s=20.0,
            )
            self.assertEqual((r_det.returncode, r_det.timed_out, r_det.leaked_pids), (0, False, []), r_det)
            self.assertEqual(r_det.stderr, "", r_det)
            self.assertTrue(os.path.isfile(ign_ready) and os.path.isfile(term_seen))

    def test_manifest_surrogates_and_malformed_utf8_exit_2_no_writes(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_dir = os.path.join(td, "should-not-exist")
            for tag, esc in (("ud800", r"\ud800"), ("udcff", r"\udcff")):
                cases = (
                    ("cmd", '[{"name":"s","cmd":["echo","' + esc + '"]}]'),
                    ("server_cmd", '[{"name":"s","server_cmd":["echo","' + esc + '"],"client_cmd":["true"]}]'),
                    ("client_cmd", '[{"name":"s","server_cmd":["true"],"client_cmd":["echo","' + esc + '"]}]'),
                    (
                        "port_template",
                        '[{"name":"s","server_cmd":["true"],"client_cmd":["echo",{"port_template":"127.0.0.1:{port}'
                        + esc
                        + '"}]}]',
                    ),
                    ("env_key", '[{"name":"s","cmd":["true"],"env":{"K' + esc + '":"1"}}]'),
                    ("env_val", '[{"name":"s","cmd":["true"],"env":{"K":"' + esc + '"}}]'),
                    ("cwd", '[{"name":"s","cmd":["true"],"cwd":"/tmp/' + esc + '"}]'),
                    ("expect_regex", '[{"name":"s","cmd":["true"],"expect_regex":"' + esc + '"}]'),
                )
                for field, raw_json in cases:
                    mpath = os.path.join(td, f"surr-{tag}-{field}.json")
                    Path(mpath).write_bytes(raw_json.encode("ascii"))
                    for via in ("file", "stdin"):
                        with self.subTest(surrogate=tag, field=field, via=via):
                            res = (
                                self._run_smoke("run", "--run-dir", run_dir, "--manifest", mpath, timeout_s=10.0)
                                if via == "file"
                                else self._run_smoke_stdin(
                                    mpath, "run", "--run-dir", run_dir, "--manifest", "-", timeout_s=10.0
                                )
                            )
                            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                            self.assertTrue(res.stderr.strip(), res)
                            self.assertNotIn("Traceback", res.stderr)
                            self.assertFalse(os.path.exists(run_dir))

            raw_bad_path = os.path.join(td, "raw-bad-utf8.json")
            Path(raw_bad_path).write_bytes(b'[{"name":"bad","cmd":["\xff"]}]')
            for label, via, extra_env in (
                ("file", "file", None),
                ("stdin_default", "stdin", None),
                ("stdin_surrogateescape", "stdin", {"PYTHONIOENCODING": "utf-8:surrogateescape"}),
            ):
                with self.subTest(raw_malformed_utf8=label):
                    env = self._env(extra_env)
                    res = (
                        self._run_smoke("run", "--run-dir", run_dir, "--manifest", raw_bad_path, env=env, timeout_s=10.0)
                        if via == "file"
                        else self._run_smoke_stdin(
                            raw_bad_path, "run", "--run-dir", run_dir, "--manifest", "-", env=env, timeout_s=10.0
                        )
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertNotIn("Traceback", res.stderr)
                    self.assertFalse(os.path.exists(run_dir))

    def test_pool_submit_error_and_broken_pipe_cancel_untimed_sibling(self) -> None:
        with self.subTest(case="pool_submit_runtime_error"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            mod = _load_smoke_run_module()
            run_dir = os.path.join(td, "run")
            ready_file = os.path.join(td, "part1-ready")
            sleeper_code = textwrap.dedent("""
                import os, sys, time
                tmp = sys.argv[1] + ".tmp"
                with open(tmp, "w", encoding="ascii") as rf:
                    rf.write(str(os.getpid()))
                os.replace(tmp, sys.argv[1])
                time.sleep(60)
            """)
            mpath = self._write_manifest(
                td,
                "submit-err.json",
                [
                    {"name": "untimed_sleeper", "cmd": [sys.executable, "-B", "-c", sleeper_code, ready_file]},
                    {"name": "second_part", "cmd": ["true"]},
                ],
            )
            parts = mod._load_manifest(mpath)  # type: ignore[attr-defined]
            real_executor = mod.ThreadPoolExecutor  # type: ignore[attr-defined]

            class _FailingSubmitPool(real_executor):
                def __init__(self, *args: object, **kwargs: object) -> None:
                    super().__init__(*args, **kwargs)
                    self._calls = 0

                def submit(self, fn: object, /, *args: object, **kwargs: object) -> object:
                    self._calls += 1
                    if self._calls == 1:
                        fut = super().submit(fn, *args, **kwargs)
                        dl = time.monotonic() + 5.0
                        while not os.path.isfile(ready_file) and time.monotonic() < dl:
                            time.sleep(0.01)
                        return fut
                    raise RuntimeError("can't start new thread")

            stdout_buf, stderr_buf = io.StringIO(), io.StringIO()
            t0 = time.monotonic()
            leaked: list[int] = []
            try:
                with (
                    mock.patch.object(mod, "ThreadPoolExecutor", _FailingSubmitPool),
                    mock.patch.object(mod.sys, "stdout", stdout_buf),  # type: ignore[attr-defined]
                    mock.patch.object(mod.sys, "stderr", stderr_buf),  # type: ignore[attr-defined]
                ):
                    rc = mod._cmd_run(os.path.realpath(run_dir), 2, parts)  # type: ignore[attr-defined]
            finally:
                leaked = snapshot_and_drain_descendants()
            elapsed = time.monotonic() - t0
            self.assertTrue(os.path.isfile(ready_file))
            self.assertLess(elapsed, 5.0)
            self.assertNotEqual(rc, 0)
            self.assertEqual(leaked, [])
            self.assertEqual(leaked_xvfb_dirs(run_dir), [])
            self.assertIn("can't start new thread", stderr_buf.getvalue())
            self.assertNotIn("Traceback", stderr_buf.getvalue())

        with self.subTest(case="broken_pipe_stdout_e2e"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_dir = os.path.join(td, "run")
            ready_file = os.path.join(td, "sib-ready")
            sock_file = os.path.join(td, "sib-sock.json")
            sib_code = X11_SOCKET_SNIPPET + textwrap.dedent("""
                import json, os, sys, time
                with open(sys.argv[2], "w", encoding="utf-8") as sf:
                    json.dump(x11_socket(os.environ["DISPLAY"]), sf)
                tmp = sys.argv[1] + ".tmp"
                with open(tmp, "w", encoding="ascii") as rf:
                    rf.write(str(os.getpid()))
                os.replace(tmp, sys.argv[1])
                time.sleep(60)
            """)
            fast_code = textwrap.dedent("""
                import os, sys, time
                dl = time.monotonic() + 10.0
                while not os.path.isfile(sys.argv[1]) and time.monotonic() < dl:
                    time.sleep(0.01)
                if not os.path.isfile(sys.argv[1]):
                    raise SystemExit("sibling never signaled ready")
            """)
            mpath = self._write_manifest(
                td,
                "broken-pipe.json",
                [
                    {
                        "name": "untimed_sib",
                        "xvfb": True,
                        "screen": "320x240x24",
                        "cmd": [sys.executable, "-B", "-c", sib_code, ready_file, sock_file],
                    },
                    {"name": "fast_pass", "cmd": [sys.executable, "-B", "-c", fast_code, ready_file]},
                ],
            )
            r_fd, w_fd = os.pipe()
            proc: subprocess.Popen[bytes] | None = None
            timed_out = False
            leaked = []
            t0 = time.monotonic()
            with ExitStack() as stack:
                err_f = stack.enter_context(tempfile.TemporaryFile())
                try:
                    with defer_termination():
                        proc = subprocess.Popen(
                            [sys.executable, "-B", SMOKE_RUN, "run", "--run-dir", run_dir, "--jobs", "2", "--manifest", mpath],
                            stdin=subprocess.DEVNULL,
                            stdout=w_fd,
                            stderr=err_f,
                            env=self._env(),
                            cwd=str(REPO_ROOT),
                            start_new_session=True,
                        )
                    os.close(w_fd)
                    w_fd = -1
                    os.close(r_fd)
                    r_fd = -1
                    try:
                        proc.wait(timeout=10.0)
                    except subprocess.TimeoutExpired:
                        timed_out = True
                finally:
                    for fd in (r_fd, w_fd):
                        if fd >= 0:
                            os.close(fd)
                    with defer_termination():
                        try:
                            if proc is not None:
                                stop_unreaped_proc(proc)
                        finally:
                            leaked = snapshot_and_drain_descendants()
                stderr = read_temp(err_f)
            elapsed = time.monotonic() - t0
            self.assertFalse(timed_out, f"broken pipe CLI timed out; stderr={stderr!r}")
            self.assertTrue(os.path.isfile(ready_file), f"sibling never started; stderr={stderr!r}")
            self.assertLess(elapsed, 5.0, f"broken pipe cancel too slow ({elapsed:.2f}s); stderr={stderr!r}")
            self.assertIsNotNone(proc)
            if proc is not None:
                self.assertNotEqual(proc.returncode, 0, stderr)
            self.assertEqual(leaked, [])
            self.assertEqual(leaked_xvfb_dirs(run_dir), [])
            sinfo = json.loads(Path(sock_file).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])
            self.assertNotIn("Traceback", stderr)
            self.assertNotIn("BrokenPipeError", stderr)

        with self.subTest(case="post_pool_broken_pipe_and_signal_precedence"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            mod = _load_smoke_run_module()
            run_dir = os.path.join(td, "run")
            m_fail = self._write_manifest(
                td,
                "fail-one.json",
                [{"name": "boom", "cmd": [sys.executable, "-B", "-c", "print('boom_detail'); raise SystemExit(7)"]}],
            )
            fail_parts = mod._load_manifest(m_fail)  # type: ignore[attr-defined]
            m_pass = self._write_manifest(td, "pass-one.json", [{"name": "ok", "cmd": ["true"]}])
            pass_parts = mod._load_manifest(m_pass)  # type: ignore[attr-defined]

            # 1) Post-pool _dump_section BrokenPipeError on stderr preserves trigger exit code cleanly.
            class _BreakAfterFirstEmit:
                def __init__(self) -> None:
                    self._writes = 0

                def write(self, s: str) -> int:
                    self._writes += 1
                    if self._writes > 1:
                        raise BrokenPipeError(32, "Broken pipe")
                    return len(s)

                def flush(self) -> None:
                    if self._writes > 1:
                        raise BrokenPipeError(32, "Broken pipe")

            try:
                with (
                    mock.patch.object(mod.sys, "stdout", io.StringIO()),  # type: ignore[attr-defined]
                    mock.patch.object(mod.sys, "stderr", _BreakAfterFirstEmit()),  # type: ignore[attr-defined]
                ):
                    rc = mod._cmd_run(os.path.realpath(run_dir), 1, fail_parts)  # type: ignore[attr-defined]
            finally:
                leaked = snapshot_and_drain_descendants()
            self.assertEqual((rc, leaked), (7, []))

            # 2) Post-pool stdout.flush() BrokenPipeError on passing run returns non-zero cleanly.
            class _BreakOnSecondFlush:
                def __init__(self) -> None:
                    self._flushes = 0

                def write(self, s: str) -> int:
                    return len(s)

                def flush(self) -> None:
                    self._flushes += 1
                    if self._flushes >= 2:
                        raise BrokenPipeError(32, "Broken pipe")

            try:
                with (
                    mock.patch.object(mod.sys, "stdout", _BreakOnSecondFlush()),  # type: ignore[attr-defined]
                    mock.patch.object(mod.sys, "stderr", io.StringIO()),  # type: ignore[attr-defined]
                ):
                    rc = mod._cmd_run(os.path.realpath(run_dir), 1, pass_parts)  # type: ignore[attr-defined]
            finally:
                leaked = snapshot_and_drain_descendants()
            self.assertEqual((rc, leaked), (1, []))

            # 3) Signal precedence (128 + SIGTERM) is preserved even when _emit raises BrokenPipeError.
            class _BreakAndSignal:
                def write(self, _s: str) -> int:
                    os.kill(os.getpid(), signal.SIGTERM)
                    raise BrokenPipeError(32, "Broken pipe")

                def flush(self) -> None:
                    raise BrokenPipeError(32, "Broken pipe")

            try:
                with (
                    mock.patch.object(mod.sys, "stdout", _BreakAndSignal()),  # type: ignore[attr-defined]
                    mock.patch.object(mod.sys, "stderr", io.StringIO()),  # type: ignore[attr-defined]
                ):
                    rc = mod._cmd_run(os.path.realpath(run_dir), 1, pass_parts)  # type: ignore[attr-defined]
            finally:
                leaked = snapshot_and_drain_descendants()
            self.assertEqual((rc, leaked), (128 + signal.SIGTERM, []))

    def test_server_readiness_deadline_spam_and_cancel_boundaries(self) -> None:
        with self.subTest(case="readiness_after_timeout_never_launches_client"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_dir = os.path.join(td, "run")
            client_sentinel = os.path.join(td, "client-ran")
            late_server = textwrap.dedent("""
                import socket, time
                time.sleep(0.55)
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.bind(("127.0.0.1", 0))
                    s.listen(2)
                    print(f"Horse & Sword server up: test on 127.0.0.1:{s.getsockname()[1]}, 1 seats", flush=True)
                    time.sleep(10)
            """)
            mpath = self._write_manifest(
                td,
                "late-ready.json",
                [{
                    "name": "srv_late",
                    "server_start_timeout": 0.2,
                    "server_cmd": [sys.executable, "-B", "-c", late_server],
                    "client_cmd": [sys.executable, "-B", "-c", f"open({client_sentinel!r}, 'w').close()"],
                }],
            )
            t0 = time.monotonic()
            res = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", mpath, timeout_s=10.0)
            self.assertLess(time.monotonic() - t0, 5.0)
            self.assertEqual((res.timed_out, res.leaked_pids), (False, []), res)
            self.assertNotEqual(res.returncode, 0, res)
            self.assertIn("server readiness timed out", res.stderr)
            self.assertFalse(os.path.exists(client_sentinel))

        with self.subTest(case="sustained_output_spam_respects_timeout"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            run_dir = os.path.join(td, "run")
            client_sentinel = os.path.join(td, "client-ran")
            spam_server = textwrap.dedent("""
                import os, time
                chunk = (b"server spam line without readiness " * 30) + b"\\n"
                end = time.monotonic() + 30.0
                while time.monotonic() < end:
                    os.write(1, chunk)
                    time.sleep(0.001)
            """)
            mpath = self._write_manifest(
                td,
                "spam-srv.json",
                [{
                    "name": "srv_spam",
                    # Long enough for the server to start and write more than a line, on a busy host too.
                    "server_start_timeout": 3.0,
                    "server_cmd": [sys.executable, "-B", "-c", spam_server],
                    "client_cmd": [sys.executable, "-B", "-c", f"open({client_sentinel!r}, 'w').close()"],
                }],
            )
            t0 = time.monotonic()
            res = self._run_smoke("run", "--run-dir", run_dir, "--jobs", "1", "--manifest", mpath, timeout_s=20.0)
            elapsed = time.monotonic() - t0
            self.assertLess(elapsed, 13.0, res)
            self.assertEqual((res.timed_out, res.leaked_pids), (False, []), res)
            self.assertNotEqual(res.returncode, 0, res)
            self.assertIn("server readiness timed out", res.stderr)
            self.assertFalse(os.path.exists(client_sentinel))
            self.assertGreater(os.path.getsize(os.path.join(run_dir, "srv_spam.server.log")), 8192)

        with self.subTest(case="wait_server_port_unit_boundaries"), tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            mod = _load_smoke_run_module()
            log_path = os.path.join(td, "srv.log")
            Path(log_path).write_text("Horse & Sword server up: test on 127.0.0.1:43210, 1 seats\n", encoding="utf-8")

            class _StubProc:
                pid = 424242

            with mock.patch.object(mod, "_leader_exited", return_value=False):
                # Already cancelled before polling -> rejects already-present readiness line.
                c1 = mod._CancelState()  # type: ignore[attr-defined]
                try:
                    c1.fail(1)
                    port, err = mod._wait_server_port(_StubProc(), log_path, c1, time.monotonic() + 10.0)  # type: ignore[attr-defined]
                    self.assertEqual((port, err), (None, "cancelled"))
                finally:
                    c1.close()

                # Deadline already elapsed -> rejects already-present readiness line.
                c2 = mod._CancelState()  # type: ignore[attr-defined]
                try:
                    port, err = mod._wait_server_port(_StubProc(), log_path, c2, time.monotonic() - 0.01)  # type: ignore[attr-defined]
                    self.assertEqual((port, err), (None, "server readiness timed out"))
                finally:
                    c2.close()

                # Deadline crosses mid-read right before accepting matched port -> rejects readiness line.
                c3 = mod._CancelState()  # type: ignore[attr-defined]
                try:
                    ticks = iter((0.0, 0.0, 0.0, 10.0, 10.0, 10.0))
                    with mock.patch.object(mod.time, "monotonic", side_effect=lambda: next(ticks, 10.0)):  # type: ignore[attr-defined]
                        port, err = mod._wait_server_port(_StubProc(), log_path, c3, 5.0)  # type: ignore[attr-defined]
                    self.assertEqual((port, err), (None, "server readiness timed out"))
                finally:
                    c3.close()

                # Large multi-chunk log uses bounded read(size) calls only (never unbounded read()).
                big_log = os.path.join(td, "big-srv.log")
                Path(big_log).write_text(
                    ("noise line\n" * 3000) + "Horse & Sword server up: test on 127.0.0.1:43210, 1 seats\n",
                    encoding="utf-8",
                )
                read_sizes: list[int | None] = []
                real_fdopen = os.fdopen

                class _TrackingFile:
                    def __init__(self, inner: io.BufferedReader) -> None:
                        self._inner = inner

                    def __enter__(self) -> _TrackingFile:
                        self._inner.__enter__()
                        return self

                    def __exit__(self, *exc: object) -> None:
                        self._inner.__exit__(*exc)

                    def seek(self, offset: int) -> int:
                        return self._inner.seek(offset)

                    def read(self, size: int | None = None) -> bytes:
                        read_sizes.append(size)
                        return self._inner.read() if size is None else self._inner.read(size)

                c4 = mod._CancelState()  # type: ignore[attr-defined]
                try:
                    with mock.patch.object(
                        mod.os,  # type: ignore[attr-defined]
                        "fdopen",
                        side_effect=lambda fd, mode="rb": _TrackingFile(real_fdopen(fd, mode)),
                    ):
                        port, err = mod._wait_server_port(_StubProc(), big_log, c4, time.monotonic() + 10.0)  # type: ignore[attr-defined]
                    self.assertEqual((port, err), (43210, ""))
                    self.assertGreaterEqual(len(read_sizes), 4)
                    self.assertTrue(all(sz is not None and 0 < sz <= 8192 for sz in read_sizes), read_sizes)
                finally:
                    c4.close()

    def _checkout_has_out(self, has_build: str) -> str:
        key = hashlib.sha256(str(REPO_ROOT).encode("utf-8")).hexdigest()[:12]
        return os.path.join(has_build, key)

    def _install_stub_binaries(self, has_build: str, script_dir: str) -> str:
        has_out = self._checkout_has_out(has_build)
        os.makedirs(has_out, exist_ok=True)
        os.makedirs(script_dir, exist_ok=True)
        for name, code in (("server", _STUB_SERVER_CODE), ("client", _STUB_CLIENT_CODE)):
            py_path = os.path.join(script_dir, f"stub_{name}.py")
            Path(py_path).write_text(code, encoding="utf-8")
            bin_path = os.path.join(has_out, name)
            Path(bin_path).write_text(
                f'#!/bin/sh\nexec env STUB_ARGV0="$0" {shlex.quote(sys.executable)} -B {shlex.quote(py_path)} "$@"\n',
                encoding="utf-8",
            )
            os.chmod(bin_path, 0o755)
        return has_out

    def _load_stub_records(self, rec_dir: str) -> list[dict[str, object]]:
        return [
            json.loads(Path(rec_dir, fn).read_text(encoding="utf-8"))
            for fn in sorted(os.listdir(rec_dir))
            if fn.endswith(".json")
        ]

    def _assert_resume_records_isolated(self, records: list[dict[str, object]], expected_parent: str) -> str:
        self.assertEqual(len(records), 7, records)
        srv_recs = [r for r in records if r["kind"] == "server"]
        cli_recs = [r for r in records if r["kind"] == "client"]
        self.assertEqual(len(srv_recs), 4, records)
        self.assertEqual(len(cli_recs), 3, records)
        canon_parent = os.path.realpath(expected_parent)
        resume_prefix = os.path.join(canon_parent, "smoke-resume.")
        xdg_vals = {r["xdg"] for r in records}
        self.assertEqual(len(xdg_vals), 1, xdg_vals)
        sole_xdg = next(iter(xdg_vals))
        self.assertIsInstance(sole_xdg, str, sole_xdg)
        if not isinstance(sole_xdg, str):
            self.fail("expected XDG_STATE_HOME to be a string")
        canon_xdg = os.path.realpath(sole_xdg)
        self.assertTrue(canon_xdg.startswith(resume_prefix), sole_xdg)
        self.assertTrue(canon_xdg.endswith("/state"), sole_xdg)
        run_root = os.path.dirname(canon_xdg)
        self.assertEqual(os.path.dirname(run_root), canon_parent, run_root)
        # its two clients that come back keep their key where a client keeps it unasked
        expected_key_path = os.path.join(run_root, "state", "kept.key")
        for rec in srv_recs:
            if not (rec["hosting"] == "strike_apart" and rec["resume"]):
                self.assertEqual(rec["port_arg"], "0", rec)
            save = rec["save"]
            self.assertIsInstance(save, str, rec)
            if isinstance(save, str):
                self.assertEqual(os.path.dirname(os.path.realpath(save)), run_root, rec)
        cli_key_paths: list[str] = []
        cli_tokens: set[str] = set()
        for rec in cli_recs:
            key_file = rec["key_file"]
            self.assertIsInstance(key_file, str, rec)
            if not isinstance(key_file, str) or not key_file:
                self.fail(f"expected non-empty key_file in client record: {rec!r}")
            canon_kf = os.path.realpath(key_file)
            cli_key_paths.append(canon_kf)
            token = rec.get("key_token")
            self.assertIsInstance(token, str, rec)
            if not isinstance(token, str) or not token:
                self.fail(f"expected non-empty key_token in client record: {rec!r}")
            if canon_kf == expected_key_path:
                cli_tokens.add(token)
            sock = rec["sock"]
            if isinstance(sock, dict):
                assert_socket_gone_or_replaced(str(sock["sock_path"]), int(sock["sock_dev"]), int(sock["sock_ino"]))
        # the player who comes back, twice, and the one who stays
        self.assertEqual(sorted(cli_key_paths), [expected_key_path, expected_key_path, os.path.join(run_root, "strike.key")])
        self.assertEqual(len(cli_tokens), 1, cli_tokens)
        return run_root

    def _run_concurrent_smoke_resume(
        self,
        *,
        env_base: dict[str, str],
        rec_dirs: tuple[str, str],
    ) -> tuple[list[int], list[int], list[str], list[str]]:
        procs: list[subprocess.Popen[bytes]] = []
        outs: list[tuple[IO[bytes], IO[bytes]]] = []
        leaked: list[int] = []
        with ExitStack() as stack:
            for _ in rec_dirs:
                outs.append((
                    stack.enter_context(tempfile.TemporaryFile()),
                    stack.enter_context(tempfile.TemporaryFile()),
                ))
            try:
                with defer_termination():
                    for (out_f, err_f), rdir in zip(outs, rec_dirs):
                        drop_keys = () if "SMOKE_RESUME_PARENT" in env_base else ("SMOKE_RESUME_PARENT",)
                        procs.append(
                            subprocess.Popen(
                                [SMOKE_RESUME],
                                stdin=subprocess.DEVNULL,
                                stdout=out_f,
                                stderr=err_f,
                                env=self._env({**env_base, "STUB_RECORD_DIR": rdir}, drop=drop_keys),
                                cwd=str(REPO_ROOT),
                                start_new_session=True,
                            )
                        )
                deadline = time.monotonic() + 30.0
                rcs = [proc.wait(timeout=max(0.1, deadline - time.monotonic())) for proc in procs]
            finally:
                with defer_termination():
                    try:
                        for proc in procs:
                            stop_unreaped_proc(proc)
                    finally:
                        leaked = snapshot_and_drain_descendants()
            stdouts = [read_temp(o) for o, _ in outs]
            stderrs = [read_temp(e) for _, e in outs]
        return rcs, leaked, stdouts, stderrs

    def _run_cli_signal_after_delay(
        self,
        argv: list[str],
        *,
        env: dict[str, str],
        delay_s: float,
        sig: int,
        group: bool = False,
        timeout_s: float = 20.0,
    ) -> CliResult:
        proc: subprocess.Popen[bytes] | None = None
        timed_out = False
        leaked_pids: list[int] = []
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
                        cwd=str(REPO_ROOT),
                        start_new_session=True,
                    )
                deadline = time.monotonic() + delay_s
                while proc.poll() is None:
                    rem = deadline - time.monotonic()
                    if rem <= 0:
                        break
                    time.sleep(min(0.005, rem))
                self.assertIsNone(
                    proc.poll(),
                    f"process exited early ({proc.returncode}) before {delay_s}s signal {sig}",
                )
                with suppress(ProcessLookupError):
                    if group:
                        os.killpg(proc.pid, sig)
                    else:
                        os.kill(proc.pid, sig)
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
        return CliResult(proc.returncode if proc is not None else None, timed_out, stdout, stderr, leaked_pids)

    def test_smoke_task_cli_and_env_validation_exit_2_no_side_effects(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            os.mkdir(has_build)
            has_out = self._checkout_has_out(has_build)

            for flag in ("-h", "--help"):
                with self.subTest(help_flag=flag):
                    res = run_cli(
                        [SMOKE_TASK, flag],
                        env=self._env({"HAS_BUILD": has_build}, drop=("SMOKE_JOBS",)),
                        timeout_s=10.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
                    self.assertIn("usage:", res.stdout)
                    self.assertIn("--jobs", res.stdout)
                    self.assertEqual(res.stderr, "")
                    self.assertFalse(os.path.exists(has_out))
                    self.assertEqual(os.listdir(has_build), [])

            bad_jobs = ("", "0", "1025", "-1", "abc", "1_0", " 1", "1\n", "\u0662", "9" * 5000)
            bad_cases: list[tuple[list[str], dict[str, str] | None]] = [
                (["--unknown"], None),
                (["--jobs"], None),
                (["--jobs="], None),
                (["--jobs", "1", "--jobs", "2"], None),
                (["--jobs=1", "--jobs=2"], None),
                (["--jobs", "1", "--help"], None),
                (["--help", "extra"], None),
                (["foo"], None),
                (["--"], None),
                *((["--jobs", j], None) for j in bad_jobs),
                *((["--jobs=" + j], None) for j in bad_jobs),
                *(([], {"SMOKE_JOBS": j}) for j in bad_jobs if j != ""),
            ]
            for args, extra_env in bad_cases:
                with self.subTest(args=args, extra_env=extra_env):
                    merged = {"HAS_BUILD": has_build}
                    if extra_env:
                        merged.update(extra_env)
                    res = run_cli(
                        [SMOKE_TASK, *args],
                        env=self._env(merged, drop=("SMOKE_JOBS",)),
                        timeout_s=10.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (2, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertFalse(os.path.exists(has_out))
                    self.assertEqual(os.listdir(has_build), [])

    def test_smoke_task_e2e_parallel_isolation_exit_codes_and_signals(self) -> None:
        expected_parts = (
            "render_gate_look",
            "render_gate_follow",
            "render_gate_spectate",
            "smoke-resume",
            "render_gate_strike",
            "render_gate",
            "render_gate_join",
            "render_gate_code",
            "render_gate_melee",
            "render_gate_command",
            "render_bench",
            "lone_flag",
        )
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            script_dir = os.path.join(td, "stubs")
            has_out = self._install_stub_binaries(has_build, script_dir)
            rec_dir = os.path.join(td, "records")
            os.mkdir(rec_dir)
            ext_parent = os.path.join(td, "external-resume-parent")
            os.mkdir(ext_parent)

            # 1) Full 12-part passing run: ephemeral --port 0, all 12 XDG_STATE_HOME dirs and 5 key_files
            # strictly inside a single $HAS_OUT/smoke-run.XXXXXX (including nested smoke-resume.YYYYYY),
            # ambient SMOKE_RESUME_PARENT overridden, LP_NUM_THREADS capped, exact server/client argvs,
            # all X11 sockets cleaned up, zero leftovers.
            mod = _load_smoke_run_module()
            expected_lp = str(max(1, mod._physical_core_count() // 4))  # type: ignore[attr-defined]
            res = run_cli(
                [SMOKE_TASK, "--jobs", "4"],
                env=self._env(
                    {
                        "HAS_BUILD": has_build,
                        "STUB_RECORD_DIR": rec_dir,
                        "SMOKE_RESUME_PARENT": ext_parent,
                        "LP_NUM_THREADS": "999",
                    },
                    drop=("SMOKE_JOBS",),
                ),
                timeout_s=30.0,
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
            for name in expected_parts:
                self.assertIn(f"PASS {name}", res.stdout, res)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
            self.assertEqual(os.listdir(ext_parent), [])

            records = self._load_stub_records(rec_dir)
            srv_recs = [r for r in records if r["kind"] == "server"]
            cli_recs = [r for r in records if r["kind"] == "client"]
            self.assertEqual(len(srv_recs), 7, srv_recs)
            self.assertEqual(len(cli_recs), 14, cli_recs)
            self.assertTrue(all(r["port_arg"] == "0" for r in srv_recs if not (r["hosting"] == "strike_apart" and r["resume"])), srv_recs)
            self.assertEqual([r["lp"] for r in records], [expected_lp] * 21, records)

            canon_out = os.path.realpath(has_out)
            run_prefix = os.path.join(canon_out, "smoke-run.")
            xdg_dirs = {r["xdg"] for r in records}
            self.assertEqual(len(xdg_dirs), 12, xdg_dirs)
            runner_xdg_dirs: set[str] = set()
            resume_xdg_dirs: set[str] = set()
            run_roots: set[str] = set()
            for xdg in xdg_dirs:
                self.assertIsInstance(xdg, str, xdg)
                if not isinstance(xdg, str) or not xdg:
                    self.fail(f"expected XDG_STATE_HOME to be a non-empty string, got {xdg!r}")
                canon_xdg = os.path.realpath(xdg)
                self.assertEqual(os.path.commonpath([canon_out, canon_xdg]), canon_out, xdg)
                self.assertNotIn("smoke-state", xdg)
                parent_dir = os.path.dirname(canon_xdg)
                if parent_dir.startswith(run_prefix) and os.path.dirname(parent_dir) == canon_out and canon_xdg.endswith(".state"):
                    runner_xdg_dirs.add(canon_xdg)
                    run_roots.add(parent_dir)
                elif (
                    os.path.basename(canon_xdg) == "state"
                    and os.path.basename(parent_dir).startswith("smoke-resume.")
                    and os.path.dirname(parent_dir).startswith(run_prefix)
                    and os.path.dirname(os.path.dirname(parent_dir)) == canon_out
                ):
                    resume_xdg_dirs.add(canon_xdg)
                    run_roots.add(os.path.dirname(parent_dir))
                else:
                    self.fail(f"unexpected XDG_STATE_HOME outside nested private run_dir: {xdg!r}")
            self.assertEqual(len(runner_xdg_dirs), 11, runner_xdg_dirs)
            self.assertEqual(len(resume_xdg_dirs), 1, resume_xdg_dirs)
            self.assertEqual(len(run_roots), 1, run_roots)
            run_root = next(iter(run_roots))
            resume_root = os.path.dirname(next(iter(resume_xdg_dirs)))
            self.assertEqual(os.path.dirname(resume_root), run_root)

            key_files: set[str] = set()
            resume_key_tokens: set[str] = set()
            all_key_tokens: set[str] = set()
            for r in cli_recs:
                kf = r["key_file"]
                if kf:
                    self.assertIsInstance(kf, str, r)
                    if not isinstance(kf, str):
                        self.fail(f"expected string key_file: {r!r}")
                    canon_kf = os.path.realpath(kf)
                    key_files.add(canon_kf)
                    tok = r.get("key_token")
                    self.assertIsInstance(tok, str, r)
                    if not isinstance(tok, str) or not tok:
                        self.fail(f"expected non-empty key_token: {r!r}")
                    all_key_tokens.add(tok)
                    if canon_kf == os.path.join(resume_root, "state", "kept.key"):
                        resume_key_tokens.add(tok)
                sinfo = r["sock"]
                if isinstance(sinfo, dict):
                    assert_socket_gone_or_replaced(str(sinfo["sock_path"]), int(sinfo["sock_dev"]), int(sinfo["sock_ino"]))
            expected_key_files = {
                os.path.join(run_root, "render_gate_join.key"),
                os.path.join(run_root, "render_gate_strike.key"),
                os.path.join(run_root, "render_gate_code.state", "kept.key"),
                os.path.join(resume_root, "state", "kept.key"),
                os.path.join(resume_root, "strike.key"),
            }
            self.assertEqual(key_files, expected_key_files)
            self.assertNotIn(os.path.join(canon_out, "smoke.key"), key_files)
            self.assertNotIn(os.path.join(canon_out, "smoke_strike.key"), key_files)
            self.assertEqual(len(resume_key_tokens), 1, resume_key_tokens)
            self.assertEqual(len(all_key_tokens), 5, all_key_tokens)

            # Assert exact server hosting values (3 strike_apart, 4 default without --hosting) and exact server argvs.
            self.assertEqual(sum(1 for r in srv_recs if r["hosting"] == "strike_apart"), 3, srv_recs)
            self.assertEqual(
                sum(
                    1
                    for r in srv_recs
                    if r["hosting"] == "default" and isinstance(r["argv"], list) and "--hosting" not in r["argv"]
                ),
                4,
                srv_recs,
            )
            opened = ("--internet", "127.0.0.1")
            expected_srv_argvs = {
                ("--port", "0", "--hosting", "strike_apart"),
                ("--port", "0"),
                ("--port", "0", *opened),
                ("--port", "0", *opened, "--save", os.path.join(resume_root, "battle.save")),
                (
                    "--port",
                    "0",
                    *opened,
                    "--resume",
                    os.path.join(resume_root, "battle.save"),
                    "--save",
                    os.path.join(resume_root, "battle2.save"),
                ),
                ("--hosting", "strike_apart", "--port", "0", "--save", os.path.join(resume_root, "strike.save")),
                (
                    "--hosting",
                    "strike_apart",
                    "--port",
                    "<PORT>",
                    "--resume",
                    os.path.join(resume_root, "strike.save"),
                    "--save",
                    os.path.join(resume_root, "strike2.save"),
                ),
            }
            actual_srv_argvs: set[tuple[str, ...]] = set()
            for r in srv_recs:
                argv = r["argv"]
                self.assertIsInstance(argv, list, r)
                if not isinstance(argv, list):
                    self.fail(f"expected list argv: {r!r}")
                norm = list(argv)
                pidx = norm.index("--port") + 1
                if norm[pidx] != "0":
                    self.assertTrue(1 <= int(norm[pidx]) <= 65535, norm)
                    norm[pidx] = "<PORT>"
                actual_srv_argvs.add(tuple(norm))
            self.assertEqual(actual_srv_argvs, expected_srv_argvs)

            # Assert exact client argvs across all 13 client invocations, validating real numeric loopback ports.
            join_re = re.compile(r"\A127\.0\.0\.1:([0-9]+)(/c0de[0-9a-f]{26})?\Z")
            normalized_cli_argvs: list[tuple[str, ...]] = []
            resume_codes: list[str] = []
            for r in cli_recs:
                argv = r["argv"]
                self.assertIsInstance(argv, list, r)
                if not isinstance(argv, list):
                    self.fail(f"expected list argv: {r!r}")
                norm = list(argv)
                if "--join" in norm:
                    jidx = norm.index("--join") + 1
                    m = join_re.fullmatch(norm[jidx])
                    self.assertIsNotNone(m, f"invalid --join value: {norm!r}")
                    if m is not None:
                        port_num = int(m.group(1))
                        self.assertTrue(1 <= port_num <= 65535, norm)
                        # a client that joins by a line with a code keeps its key where it does unasked
                        coded = m.group(2) is not None
                        self.assertEqual("--key-file" in norm, not coded, norm)
                        norm[jidx] = "127.0.0.1:<PORT>/<CODE>" if coded else "127.0.0.1:<PORT>"
                        if coded and str(r["xdg"]).startswith(resume_root):
                            resume_codes.append(m.group(2) or "")
                else:
                    self.assertNotIn("--key-file", norm, norm)
                normalized_cli_argvs.append(tuple(norm))
            small = ("--width", "320", "--height", "180")
            # the line of the first server of the resumed battle joins the second, whose battle has its code
            self.assertEqual((len(resume_codes), len(set(resume_codes))), (2, 1), resume_codes)
            expected_cli_argvs = [
                # the part that joins by a printed line, and the player who comes back to the resumed battle
                ("--scenario", "render_gate", "--join", "127.0.0.1:<PORT>/<CODE>", "--frames", "60"),
                ("--scenario", "render_gate", "--join", "127.0.0.1:<PORT>/<CODE>", "--frames", "60"),
                ("--scenario", "render_gate_look", "--bench", "--warmup", "0", *small),
                ("--scenario", "render_gate_follow", "--frames", "60"),
                ("--scenario", "render_gate_spectate", "--bench", "--warmup", "0", "--near-shadows", *small),
                (
                    "--scenario",
                    "render_gate_strike",
                    "--join",
                    "127.0.0.1:<PORT>",
                    "--key-file",
                    os.path.join(run_root, "render_gate_strike.key"),
                    "--bench",
                    "--warmup",
                    "0",
                    "--frames",
                    "600",
                    *small,
                ),
                ("--scenario", "render_gate", "--frames", "60"),
                (
                    "--scenario",
                    "render_gate",
                    "--join",
                    "127.0.0.1:<PORT>",
                    "--key-file",
                    os.path.join(run_root, "render_gate_join.key"),
                    "--frames",
                    "60",
                ),
                ("--scenario", "render_gate_melee", "--bench", "--warmup", "0", "--frames", "120", *small),
                ("--scenario", "render_gate_command", "--bench", "--warmup", "0", "--frames", "60", *small),
                ("--scenario", "render_bench", "--frames", "5"),
                ("--frames=1",),
                ("--scenario", "render_gate", "--join", "127.0.0.1:<PORT>/<CODE>", "--frames", "100000"),
                (
                    "--scenario",
                    "render_gate_strike",
                    "--join",
                    "127.0.0.1:<PORT>",
                    "--key-file",
                    os.path.join(resume_root, "strike.key"),
                    "--bench",
                    "--warmup",
                    "0",
                    "--frames",
                    "300",
                    *small,
                ),
            ]
            self.assertEqual(sorted(normalized_cli_argvs), sorted(expected_cli_argvs))

            # 2) Exact exit codes: render_gate_melee and render_gate_strike always map failures to exit 1,
            # while non-overridden parts preserve raw client exit codes and render_gate_join maps server
            # failures to exit 1 while preserving client exit codes (also exercises --jobs=N and SMOKE_JOBS).
            join_srv_pid_f = os.path.join(td, "join-srv.pid")
            fail_cases = (
                ("render_gate_melee", "exit42", 1, "exit code 42", ["--jobs=4"], {}),
                ("render_gate_melee", "no_blows", 1, "expect_regex not matched", [], {"SMOKE_JOBS": "4"}),
                ("render_gate_strike", "exit42", 1, "client exit code 42", ["--jobs", "4"], {"SMOKE_JOBS": "bad"}),
                ("render_gate_strike", "no_ruled", 1, "expect_regex not matched", [], {}),
                ("render_gate_command", "empty_map", 1, "expect_regex not matched", [], {}),
                ("render_gate_spectate", "map_too_many", 1, "expect_regex not matched", [], {}),
                ("render_gate_follow", "exit23", 23, "exit code 23", ["--jobs", "4"], {}),
                ("render_gate_join", "exit23", 23, "client exit code 23", ["--jobs", "4"], {}),
                (
                    "render_gate_join_srv_after_accept",
                    "",
                    1,
                    "server exited before client finished (exit 23)",
                    ["--jobs", "4"],
                    {
                        "STUB_JOIN_SERVER_MODE": "exit23_after_accept",
                        "STUB_JOIN_CLIENT_WAIT_SERVER_EXIT": "1",
                        "STUB_JOIN_SERVER_PID_FILE": join_srv_pid_f,
                    },
                ),
                (
                    "render_gate_join_srv_early",
                    "",
                    1,
                    "server exited before reporting readiness (server exit 23)",
                    ["--jobs", "4"],
                    {"STUB_JOIN_SERVER_MODE": "early_exit23"},
                ),
            )
            for scen, mode, expected_rc, expected_msg, cli_args, extra_env in fail_cases:
                with self.subTest(fail_scenario=scen, fail_mode=mode):
                    if os.path.exists(join_srv_pid_f):
                        os.unlink(join_srv_pid_f)
                    fail_env = {"HAS_BUILD": has_build, **extra_env}
                    if mode:
                        fail_env["STUB_FAIL_SCENARIO"] = scen
                        fail_env["STUB_FAIL_MODE"] = mode
                    r_fail = run_cli(
                        [SMOKE_TASK, *cli_args],
                        env=self._env(fail_env, drop=("SMOKE_JOBS",)),
                        timeout_s=20.0,
                    )
                    self.assertEqual((r_fail.returncode, r_fail.timed_out, r_fail.leaked_pids), (expected_rc, False, []), r_fail)
                    self.assertIn(expected_msg, r_fail.stderr)
                    self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])

            # 3) SIGINT and SIGTERM delivered to mise-tasks/smoke while smoke-resume's server1 is SIGSTOP'd.
            for label, sig in (("SIGINT", signal.SIGINT), ("SIGTERM", signal.SIGTERM)):
                with self.subTest(signal=label):
                    pid_file = os.path.join(td, f"srv1-{label}.pid")
                    ready_file = os.path.join(td, f"ready-{label}")
                    sock_json = os.path.join(td, f"sock-{label}.json")
                    r_sig = run_cli(
                        [SMOKE_TASK, "--jobs", "4"],
                        env=self._env(
                            {
                                "HAS_BUILD": has_build,
                                "STUB_SERVER1_PID_FILE": pid_file,
                                "STUB_SIGNAL_READY_FILE": ready_file,
                                "STUB_SOCK_JSON": sock_json,
                            },
                            drop=("SMOKE_JOBS",),
                        ),
                        timeout_s=20.0,
                        signal_on_ready=(ready_file, sig),
                        ready_timeout_s=10.0,
                    )
                    self.assertEqual((r_sig.returncode, r_sig.timed_out, r_sig.leaked_pids), (128 + sig, False, []), r_sig)
                    self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
                    sinfo = json.loads(Path(sock_json).read_text(encoding="utf-8"))
                    assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

    def test_smoke_task_literal_port_in_has_build_path(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build-{port}-dir")
            script_dir = os.path.join(td, "stubs-{port}")
            has_out = self._install_stub_binaries(has_build, script_dir)
            canon_out = os.path.realpath(has_out)
            rec_dir = os.path.join(td, "records")
            os.mkdir(rec_dir)

            res = run_cli(
                [SMOKE_TASK, "--jobs", "4"],
                env=self._env({"HAS_BUILD": has_build, "STUB_RECORD_DIR": rec_dir}, drop=("SMOKE_JOBS",)),
                timeout_s=30.0,
            )
            self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
            for name in ("render_gate_strike", "render_gate_join", "smoke-resume"):
                self.assertIn(f"PASS {name}", res.stdout, res)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])

            records = self._load_stub_records(rec_dir)
            self.assertEqual(len(records), 21, records)
            join_re = re.compile(r"\A127\.0\.0\.1:([0-9]+)(?:/c0de[0-9a-f]{26})?\Z")
            joined_seen = 0
            for r in records:
                argv0 = r.get("argv0")
                self.assertEqual(argv0, os.path.join(canon_out, str(r["kind"])), r)
                self.assertIn("{port}", str(argv0), r)
                self.assertIn("{port}", str(r.get("xdg", "")), r)
                if r["kind"] == "client" and r.get("join"):
                    joined_seen += 1
                    join_val = str(r["join"])
                    self.assertNotIn("{port}", join_val, r)
                    m = join_re.fullmatch(join_val)
                    self.assertIsNotNone(m, r)
                    if m is not None:
                        self.assertTrue(1 <= int(m.group(1)) <= 65535, r)
                    kf = str(r.get("key_file", ""))
                    self.assertIn("{port}", kf, r)
                    self.assertTrue(kf.startswith(canon_out + os.sep), r)
            self.assertEqual(joined_seen, 6)

    def test_smoke_task_forced_cancellation_of_term_resistant_smoke_resume(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            script_dir = os.path.join(td, "stubs")
            has_out = self._install_stub_binaries(has_build, script_dir)
            canon_out = os.path.realpath(has_out)
            run_prefix = os.path.join(canon_out, "smoke-run.")

            def _assert_nested_resume_cleaned(ready_path: str) -> float:
                line = Path(ready_path).read_text(encoding="ascii").strip()
                pid_s, rest = line.split(None, 1)
                resume_dir, ready_mono_s = rest.rsplit(None, 1)
                self.assertTrue(pid_s.isdigit(), line)
                ready_mono = float(ready_mono_s)
                parent_run_dir = os.path.dirname(resume_dir)
                self.assertTrue(os.path.basename(resume_dir).startswith("smoke-resume."), resume_dir)
                self.assertTrue(parent_run_dir.startswith(run_prefix), resume_dir)
                self.assertEqual(os.path.dirname(parent_run_dir), canon_out, resume_dir)
                self.assertFalse(os.path.exists(resume_dir), f"leaked nested resume dir: {resume_dir}")
                self.assertFalse(os.path.exists(parent_run_dir), f"leaked outer run dir: {parent_run_dir}")
                return ready_mono

            # (a) SIGTERM to mise-tasks/smoke while smoke-resume's server1 ignores SIGTERM forces
            # dev/smoke_run.py to SIGKILL dev/smoke-resume.sh before its EXIT trap runs; subreaper
            # reaps server1 and outer cleanup removes $run_dir including nested smoke-resume.XXXXXX.
            with self.subTest(case="sigterm_to_smoke_task"):
                early_ready = os.path.join(td, "term-resist-sigterm-ready")
                r_term = run_cli(
                    [SMOKE_TASK, "--jobs", "4"],
                    env=self._env(
                        {
                            "HAS_BUILD": has_build,
                            "STUB_SERVER1_IGNORE_SIGTERM": "1",
                            "STUB_SERVER1_EARLY_READY_FILE": early_ready,
                        },
                        drop=("SMOKE_JOBS",),
                    ),
                    timeout_s=25.0,
                    signal_on_ready=(early_ready, signal.SIGTERM),
                    ready_timeout_s=10.0,
                )
                t_done = time.monotonic()
                self.assertEqual((r_term.returncode, r_term.timed_out, r_term.leaked_pids), (128 + signal.SIGTERM, False, []), r_term)
                self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
                ready_mono = _assert_nested_resume_cleaned(early_ready)
                self.assertGreaterEqual(
                    t_done - ready_mono,
                    2.0,
                    f"expected forced SIGKILL past _TERM_GRACE_S after server1 ready, got {t_done - ready_mono:.2f}s",
                )

            # (b) Fail-fast sibling exit 23 triggered once smoke-resume's server1 is running and ignoring
            # SIGTERM forces SIGKILL of dev/smoke-resume.sh; exit 23 preserved, zero leaks, zero leftovers.
            with self.subTest(case="fail_fast_sibling_exit_23"):
                early_ready = os.path.join(td, "term-resist-failfast-ready")
                r_ff = run_cli(
                    [SMOKE_TASK, "--jobs", "4"],
                    env=self._env(
                        {
                            "HAS_BUILD": has_build,
                            "STUB_SERVER1_IGNORE_SIGTERM": "1",
                            "STUB_SERVER1_EARLY_READY_FILE": early_ready,
                            "STUB_FAIL_SCENARIO": "render_gate_follow",
                            "STUB_FAIL_MODE": "exit23",
                            "STUB_FAIL_WAIT_FILE": early_ready,
                        },
                        drop=("SMOKE_JOBS",),
                    ),
                    timeout_s=25.0,
                )
                t_done = time.monotonic()
                self.assertEqual((r_ff.returncode, r_ff.timed_out, r_ff.leaked_pids), (23, False, []), r_ff)
                self.assertIn("exit code 23", r_ff.stderr)
                self.assertIn("CANCELLED smoke-resume", r_ff.stderr)
                self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
                ready_mono = _assert_nested_resume_cleaned(early_ready)
                self.assertGreaterEqual(
                    t_done - ready_mono,
                    2.0,
                    f"expected forced SIGKILL past _TERM_GRACE_S after server1 ready, got {t_done - ready_mono:.2f}s",
                )

    def test_mise_run_smoke_pre_validation_builds_failure_and_sigterm(self) -> None:
        mise_bin = shutil.which("mise")
        if mise_bin is None:
            self.fail("mise binary must be available in PATH")
        expected_parts = (
            "render_gate_look",
            "render_gate_follow",
            "render_gate_spectate",
            "smoke-resume",
            "render_gate_strike",
            "render_gate",
            "render_gate_join",
            "render_gate_code",
            "render_gate_melee",
            "render_gate_command",
            "render_bench",
            "lone_flag",
        )
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            co = os.path.join(td, "checkout")
            for rel in ("mise-tasks/build", "toolchain", "dev"):
                os.makedirs(os.path.join(co, rel), exist_ok=True)
            Path(co, "mise.toml").write_text("", encoding="utf-8")
            for src, dst, exe in (
                (Path(SMOKE_TASK), Path(co, "mise-tasks", "smoke"), True),
                (REPO_ROOT / "toolchain" / "env.sh", Path(co, "toolchain", "env.sh"), False),
                (Path(SMOKE_RUN), Path(co, "dev", "smoke_run.py"), True),
                (Path(SMOKE_RESUME), Path(co, "dev", "smoke-resume.sh"), True),
            ):
                dst.write_bytes(src.read_bytes())
                if exe:
                    os.chmod(dst, 0o755)

            stub_dir = os.path.join(td, "stubs")
            os.mkdir(stub_dir)
            stub_paths: dict[str, str] = {}
            for name, code in (("server", _STUB_SERVER_CODE), ("client", _STUB_CLIENT_CODE)):
                p = os.path.join(stub_dir, f"stub_{name}.py")
                Path(p).write_text(code, encoding="utf-8")
                stub_paths[name] = p

            normal_child_py = os.path.join(stub_dir, "build_normal_child.py")
            Path(normal_child_py).write_text(
                textwrap.dedent("""
                    import os, sys, time
                    tmp = sys.argv[1] + ".tmp"
                    with open(tmp, "w", encoding="ascii") as rf:
                        rf.write(f"{os.getpid()}\\n")
                    os.replace(tmp, sys.argv[1])
                    time.sleep(60)
                """),
                encoding="utf-8",
            )
            detached_child_py = os.path.join(stub_dir, "build_detached_child.py")
            Path(detached_child_py).write_text(
                WAIT_STOPPED_SNIPPET
                + textwrap.dedent("""
                    import os, signal, subprocess, sys, time
                    det_ign_code, ign_ready, term_seen, ready_f = sys.argv[1:5]
                    devnull = dict(
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        start_new_session=True,
                    )
                    _det_ign = subprocess.Popen([sys.executable, "-B", "-c", det_ign_code, ign_ready, term_seen], **devnull)
                    _det_stop = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(60)"], **devnull)
                    dl = time.monotonic() + 10.0
                    while not os.path.isfile(ign_ready) and time.monotonic() < dl:
                        time.sleep(0.01)
                    if not os.path.isfile(ign_ready):
                        raise SystemExit("det_ign never armed SIGTERM handler")
                    os.kill(_det_stop.pid, signal.SIGSTOP)
                    wait_until_stopped(_det_stop.pid)
                    tmp = ready_f + ".tmp"
                    with open(tmp, "w", encoding="ascii") as rf:
                        rf.write(f"{os.getpid()} {_det_ign.pid} {_det_stop.pid}\\n")
                    os.replace(tmp, ready_f)
                    time.sleep(60)
                """),
                encoding="utf-8",
            )
            ign_code_file = os.path.join(stub_dir, "ign_code.py")
            Path(ign_code_file).write_text(_IDEMPOTENT_TERM_MARKER_CODE, encoding="utf-8")

            py_q = shlex.quote(sys.executable)
            srv_stub_q = shlex.quote(stub_paths["server"])
            cli_stub_q = shlex.quote(stub_paths["client"])
            norm_child_q = shlex.quote(normal_child_py)
            det_child_q = shlex.quote(detached_child_py)
            ign_code_q = shlex.quote(ign_code_file)

            build_server = Path(co, "mise-tasks", "build", "server")
            build_server.write_text(
                textwrap.dedent(f"""\
                    #!/usr/bin/env bash
                    set -euo pipefail
                    if [[ -n ${{MISE_TASK_NAME+x}} || -n ${{MISE_TASK_FILE+x}} ]]; then
                        echo "build/server: MISE_TASK_NAME/MISE_TASK_FILE must be unset" >&2
                        exit 91
                    fi
                    . "$(dirname "${{BASH_SOURCE[0]}}")/../../toolchain/env.sh"
                    printf 'server\\n' >> "$TEST_BUILD_LOG"
                    if [[ -n ${{TEST_BUILD_SERVER_FAIL_RC:-}} ]]; then
                        exit "$TEST_BUILD_SERVER_FAIL_RC"
                    fi
                    if [[ ${{TEST_BUILD_SERVER_MODE:-}} == normal_child ]]; then
                        {py_q} -B {norm_child_q} "$TEST_BUILD_READY_FILE" &
                        wait
                        exit 0
                    fi
                    if [[ ${{TEST_BUILD_SERVER_MODE:-}} == detached_hard ]]; then
                        {py_q} -B {det_child_q} "$(cat {ign_code_q})" "$TEST_BUILD_IGN_READY" "$TEST_BUILD_TERM_SEEN" "$TEST_BUILD_READY_FILE" &
                        wait
                        exit 0
                    fi
                    cat > "$HAS_OUT/server" <<'EOF'
                    #!/bin/sh
                    exec env STUB_ARGV0="$0" {py_q} -B {srv_stub_q} "$@"
                    EOF
                    chmod 0755 "$HAS_OUT/server"
                """),
                encoding="utf-8",
            )
            os.chmod(build_server, 0o755)

            build_client = Path(co, "mise-tasks", "build", "client")
            build_client.write_text(
                textwrap.dedent(f"""\
                    #!/usr/bin/env bash
                    set -euo pipefail
                    if [[ -n ${{MISE_TASK_NAME+x}} || -n ${{MISE_TASK_FILE+x}} ]]; then
                        echo "build/client: MISE_TASK_NAME/MISE_TASK_FILE must be unset" >&2
                        exit 91
                    fi
                    . "$(dirname "${{BASH_SOURCE[0]}}")/../../toolchain/env.sh"
                    printf 'client\\n' >> "$TEST_BUILD_LOG"
                    cat > "$HAS_OUT/client" <<'EOF'
                    #!/bin/sh
                    exec env STUB_ARGV0="$0" {py_q} -B {cli_stub_q} "$@"
                    EOF
                    chmod 0755 "$HAS_OUT/client"
                """),
                encoding="utf-8",
            )
            os.chmod(build_client, 0o755)

            empty_toml = os.path.join(td, "empty.toml")
            Path(empty_toml).write_text("", encoding="utf-8")
            canon_td = os.path.realpath(td)
            canon_co = os.path.realpath(co)
            co_key = hashlib.sha256(canon_co.encode("utf-8")).hexdigest()[:12]

            def _mise_env(extra: dict[str, str] | None = None, *, drop: tuple[str, ...] = ()) -> dict[str, str]:
                env = {
                    k: v
                    for k, v in self._env(drop=drop).items()
                    if not k.startswith("MISE_") and not k.startswith("__MISE_")
                }
                env.update({
                    "MISE_GLOBAL_CONFIG_FILE": empty_toml,
                    "MISE_SYSTEM_CONFIG_FILE": empty_toml,
                    "MISE_CEILING_PATHS": canon_td,
                    "MISE_CONFIG_DIR": os.path.join(td, "mise-config"),
                    "MISE_CACHE_DIR": os.path.join(td, "mise-cache"),
                    "MISE_STATE_DIR": os.path.join(td, "mise-state"),
                    "MISE_DATA_DIR": os.path.join(td, "mise-data"),
                    "MISE_TRUSTED_CONFIG_PATHS": canon_co,
                    "MISE_YES": "1",
                })
                if extra:
                    env.update(extra)
                return env

            # 1) Pre-validation: --help (0), --jobs=0 (2), --unknown (2), SMOKE_JOBS=bad (2), and newline HAS_BUILD (1)
            # NEVER invoke build/server or build/client and leave HAS_BUILD untouched.
            empty_build = os.path.join(td, "preval-build")
            os.mkdir(empty_build)
            nl_root = os.path.join(td, "preval-nl-root")
            os.mkdir(nl_root)
            existing_nl_build = os.path.join(nl_root, "existing\nbuild")
            os.mkdir(existing_nl_build)
            preval_cases: list[tuple[str, list[str], dict[str, str], int]] = [
                ("help", ["run", "smoke", "--", "--help"], {"HAS_BUILD": empty_build}, 0),
                ("jobs_zero", ["run", "smoke", "--", "--jobs=0"], {"HAS_BUILD": empty_build}, 2),
                ("unknown_opt", ["run", "smoke", "--", "--unknown"], {"HAS_BUILD": empty_build}, 2),
                ("bad_smoke_jobs_env", ["run", "smoke"], {"HAS_BUILD": empty_build, "SMOKE_JOBS": "bad"}, 2),
                ("nl_nonexistent", ["run", "smoke"], {"HAS_BUILD": os.path.join(nl_root, "new\nbuild")}, 1),
                ("nl_existing", ["run", "smoke"], {"HAS_BUILD": existing_nl_build}, 1),
            ]
            for label, mise_args, extra_env, exp_rc in preval_cases:
                with self.subTest(pre_validation=label):
                    build_log = os.path.join(td, f"build-log-pre-{label}")
                    res = run_cli(
                        [mise_bin, *mise_args],
                        cwd=co,
                        env=_mise_env({**extra_env, "TEST_BUILD_LOG": build_log}, drop=("SMOKE_JOBS",)),
                        timeout_s=15.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (exp_rc, False, []), res)
                    self.assertFalse(os.path.exists(build_log), f"build tasks ran during {label}")
                    self.assertEqual(os.listdir(empty_build), [])
                    self.assertEqual(sorted(os.listdir(nl_root)), ["existing\nbuild"])
                    self.assertEqual(os.listdir(existing_nl_build), [])
                    if label == "help":
                        self.assertIn("usage:", res.stdout)

            # 2) Valid `mise run smoke -- --jobs=4` runs build/server then build/client (both with MISE_TASK_* unset),
            # runs all 12 parts to PASS, leaves only ["client", "server"] in $HAS_OUT, and leaks zero PIDs.
            with self.subTest(case="valid_mise_run_smoke"):
                valid_build = os.path.join(td, "valid-build")
                os.mkdir(valid_build)
                valid_out = os.path.join(valid_build, co_key)
                build_log = os.path.join(td, "build-log-valid")
                rec_dir = os.path.join(td, "mise-records")
                os.mkdir(rec_dir)
                res = run_cli(
                    [mise_bin, "run", "smoke", "--", "--jobs=4"],
                    cwd=co,
                    env=_mise_env(
                        {"HAS_BUILD": valid_build, "TEST_BUILD_LOG": build_log, "STUB_RECORD_DIR": rec_dir},
                        drop=("SMOKE_JOBS",),
                    ),
                    timeout_s=30.0,
                )
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (0, False, []), res)
                self.assertEqual(Path(build_log).read_text(encoding="utf-8").splitlines(), ["server", "client"])
                for name in expected_parts:
                    self.assertIn(f"PASS {name}", res.stdout, res)
                self.assertEqual(sorted(os.listdir(valid_out)), ["client", "server"])
                recs = self._load_stub_records(rec_dir)
                self.assertEqual(len(recs), 21, recs)
                self.assertTrue(all(r["mise_task_name"] is None and r["mise_task_file"] is None for r in recs), recs)

            # 3) Build failure (build/server exiting 7) exits 7 without running build/client or smoke_run.py.
            with self.subTest(case="build_server_failure_exits_7"):
                fail_build = os.path.join(td, "fail-build")
                os.mkdir(fail_build)
                fail_out = os.path.join(fail_build, co_key)
                build_log = os.path.join(td, "build-log-fail7")
                res = run_cli(
                    [mise_bin, "run", "smoke", "--", "--jobs=4"],
                    cwd=co,
                    env=_mise_env(
                        {
                            "HAS_BUILD": fail_build,
                            "TEST_BUILD_LOG": build_log,
                            "TEST_BUILD_SERVER_FAIL_RC": "7",
                        },
                        drop=("SMOKE_JOBS",),
                    ),
                    timeout_s=15.0,
                )
                self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (7, False, []), res)
                self.assertEqual(Path(build_log).read_text(encoding="utf-8").splitlines(), ["server"])
                self.assertEqual(os.listdir(fail_out), [])

            # 4) SIGTERM during build/server with live children (normal Python child AND TERM-ignoring + SIGSTOP'd
            # detached grandchildren) exits 143 with zero leaked PIDs and without running build/client.
            for mode in ("normal_child", "detached_hard"):
                with self.subTest(sigterm_during_build=mode):
                    sig_build = os.path.join(td, f"sig-build-{mode}")
                    os.mkdir(sig_build)
                    sig_out = os.path.join(sig_build, co_key)
                    build_log = os.path.join(td, f"build-log-sig-{mode}")
                    ready_f = os.path.join(td, f"build-ready-{mode}")
                    ign_ready = os.path.join(td, f"build-ign-ready-{mode}")
                    term_seen = os.path.join(td, f"build-term-seen-{mode}")
                    extra = {
                        "HAS_BUILD": sig_build,
                        "TEST_BUILD_LOG": build_log,
                        "TEST_BUILD_SERVER_MODE": mode,
                        "TEST_BUILD_READY_FILE": ready_f,
                    }
                    if mode == "detached_hard":
                        extra["TEST_BUILD_IGN_READY"] = ign_ready
                        extra["TEST_BUILD_TERM_SEEN"] = term_seen
                    res = run_cli(
                        [mise_bin, "run", "smoke", "--", "--jobs=4"],
                        cwd=co,
                        env=_mise_env(extra, drop=("SMOKE_JOBS",)),
                        timeout_s=25.0,
                        signal_on_ready=(ready_f, signal.SIGTERM),
                        ready_timeout_s=10.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (143, False, []), res)
                    self.assertEqual(Path(build_log).read_text(encoding="utf-8").splitlines(), ["server"])
                    self.assertEqual(os.listdir(sig_out), [])
                    if mode == "detached_hard":
                        self.assertTrue(os.path.isfile(ign_ready) and os.path.isfile(term_seen))

    def test_smoke_task_newline_path_rejection(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            script_dir = os.path.join(td, "stubs")
            has_out = self._install_stub_binaries(has_build, script_dir)
            baseline_has_out = sorted(os.listdir(has_out))

            nl_root = os.path.join(td, "nl-build-root")
            os.mkdir(nl_root)
            existing_nl_build = os.path.join(nl_root, "existing\nbuild")
            os.mkdir(existing_nl_build)
            symlink_nl_build = os.path.join(td, "clean-build-link")
            os.symlink(existing_nl_build, symlink_nl_build)

            for label, bad_build in (
                ("nonexistent_newline", os.path.join(nl_root, "new\nbuild")),
                ("trailing_newline", f"{has_build}\n"),
                ("existing_newline", existing_nl_build),
                ("symlink_to_newline", symlink_nl_build),
            ):
                with self.subTest(bad_has_build=label):
                    res = run_cli(
                        [SMOKE_TASK, "--jobs", "4"],
                        env=self._env({"HAS_BUILD": bad_build}, drop=("SMOKE_JOBS",)),
                        timeout_s=10.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertEqual(sorted(os.listdir(nl_root)), ["existing\nbuild"])
                    self.assertEqual(os.listdir(existing_nl_build), [])
                    self.assertEqual(sorted(os.listdir(has_out)), baseline_has_out)

            for label, dir_name in (("embedded_newline", "checkout\nreal"), ("trailing_newline", "checkout-end\n")):
                with self.subTest(nl_checkout=label):
                    nl_checkout = os.path.join(td, dir_name)
                    os.makedirs(os.path.join(nl_checkout, "mise-tasks"))
                    os.makedirs(os.path.join(nl_checkout, "toolchain"))
                    dst_smoke = os.path.join(nl_checkout, "mise-tasks", "smoke")
                    dst_env = os.path.join(nl_checkout, "toolchain", "env.sh")
                    Path(dst_smoke).write_bytes(Path(SMOKE_TASK).read_bytes())
                    os.chmod(dst_smoke, 0o755)
                    Path(dst_env).write_bytes((REPO_ROOT / "toolchain" / "env.sh").read_bytes())
                    clean_link = os.path.join(td, f"clean-smoke-link-{label}")
                    os.symlink(nl_checkout, clean_link)
                    empty_has_build = os.path.join(td, f"empty-smoke-build-{label}")
                    os.mkdir(empty_has_build)
                    r_nl_co = run_cli(
                        [os.path.join(clean_link, "mise-tasks", "smoke"), "--jobs", "4"],
                        env=self._env({"HAS_BUILD": empty_has_build}, drop=("SMOKE_JOBS",)),
                        timeout_s=10.0,
                    )
                    self.assertEqual((r_nl_co.returncode, r_nl_co.timed_out, r_nl_co.leaked_pids), (1, False, []), r_nl_co)
                    self.assertTrue(r_nl_co.stderr.strip(), r_nl_co)
                    self.assertEqual(os.listdir(empty_has_build), [])

    def test_smoke_resume_standalone_isolation_port_guard_and_sigterm(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            script_dir = os.path.join(td, "stub's")
            has_out = self._install_stub_binaries(has_build, script_dir)
            rec_dir = os.path.join(td, "records")
            os.mkdir(rec_dir)
            ext_state = os.path.join(td, "external-state")
            ext_resume = os.path.join(td, "external-resume")
            os.mkdir(ext_state)
            os.mkdir(ext_resume)
            state_sentinel = Path(ext_state, "player.prefs")
            key_sentinel = Path(ext_resume, "player.key")
            save_sentinel = Path(ext_resume, "battle.save")
            state_sentinel.write_text("keep-state\n", encoding="utf-8")
            key_sentinel.write_text("keep-key\n", encoding="utf-8")
            save_sentinel.write_text("keep-save\n", encoding="utf-8")

            for bin_name in ("server", "client"):
                syn = run_cli(["/bin/sh", "-n", os.path.join(has_out, bin_name)], env=self._env(), timeout_s=5.0)
                self.assertEqual((syn.returncode, syn.timed_out, syn.leaked_pids), (0, False, []), syn)

            # 1) Standalone pass ignores pre-existing XDG_STATE_HOME, SMOKE_RESUME_DIR, and ambient STUB_* env vars,
            # isolates inside $HAS_OUT/smoke-resume.*, leaves external sentinels untouched, and cleans up on EXIT.
            ambient_pid_sentinel = Path(td, "ambient-stub-pid-sentinel")
            ambient_pid_sentinel.write_text("keep-ambient-pid\n", encoding="utf-8")
            with mock.patch.dict(os.environ, {"STUB_SERVER1_PID_FILE": str(ambient_pid_sentinel)}):
                sanitized_env = self._env()
                self.assertNotIn("STUB_SERVER1_PID_FILE", sanitized_env)
                r_ok = run_cli(
                    [SMOKE_RESUME],
                    env=self._env(
                        {
                            "HAS_BUILD": has_build,
                            "STUB_RECORD_DIR": rec_dir,
                            "XDG_STATE_HOME": ext_state,
                            "SMOKE_RESUME_DIR": ext_resume,
                        },
                        drop=("SMOKE_RESUME_PARENT",),
                    ),
                    timeout_s=25.0,
                )
            self.assertEqual((r_ok.returncode, r_ok.timed_out, r_ok.leaked_pids), (0, False, []), r_ok)
            self.assertIn("smoke-resume: the saved battle went on", r_ok.stdout)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
            self.assertEqual(sorted(os.listdir(ext_state)), ["player.prefs"])
            self.assertEqual(sorted(os.listdir(ext_resume)), ["battle.save", "player.key"])
            self.assertEqual(state_sentinel.read_text(encoding="utf-8"), "keep-state\n")
            self.assertEqual(key_sentinel.read_text(encoding="utf-8"), "keep-key\n")
            self.assertEqual(save_sentinel.read_text(encoding="utf-8"), "keep-save\n")
            self.assertEqual(ambient_pid_sentinel.read_text(encoding="utf-8"), "keep-ambient-pid\n")

            records = self._load_stub_records(rec_dir)
            run_root = self._assert_resume_records_isolated(records, has_out)
            self.assertNotEqual(os.path.join(run_root, "state"), os.path.realpath(ext_state))

            # 2) Two concurrent standalone dev/smoke-resume.sh runs succeed with distinct private run dirs.
            conc_rec_1 = os.path.join(td, "conc-records-1")
            conc_rec_2 = os.path.join(td, "conc-records-2")
            os.mkdir(conc_rec_1)
            os.mkdir(conc_rec_2)
            rcs, leaked_conc, conc_stdouts, conc_stderrs = self._run_concurrent_smoke_resume(
                env_base={
                    "HAS_BUILD": has_build,
                    "XDG_STATE_HOME": ext_state,
                    "SMOKE_RESUME_DIR": ext_resume,
                },
                rec_dirs=(conc_rec_1, conc_rec_2),
            )
            self.assertEqual((rcs, leaked_conc), ([0, 0], []), (conc_stdouts, conc_stderrs))
            for out_s in conc_stdouts:
                self.assertIn("smoke-resume: the saved battle went on", out_s)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
            self.assertEqual(state_sentinel.read_text(encoding="utf-8"), "keep-state\n")
            self.assertEqual(key_sentinel.read_text(encoding="utf-8"), "keep-key\n")
            self.assertEqual(save_sentinel.read_text(encoding="utf-8"), "keep-save\n")
            conc_run_dirs = {
                self._assert_resume_records_isolated(self._load_stub_records(rdir), has_out)
                for rdir in (conc_rec_1, conc_rec_2)
            }
            self.assertEqual(len(conc_run_dirs), 2, conc_run_dirs)

            # 3) port_of guard fails cleanly when server log lacks a valid port.
            r_bad = run_cli(
                [SMOKE_RESUME],
                env=self._env(
                    {
                        "HAS_BUILD": has_build,
                        "STUB_BAD_PORT": "1",
                        "XDG_STATE_HOME": ext_state,
                        "SMOKE_RESUME_DIR": ext_resume,
                    },
                    drop=("SMOKE_RESUME_PARENT",),
                ),
                timeout_s=15.0,
            )
            self.assertEqual((r_bad.returncode, r_bad.timed_out, r_bad.leaked_pids), (1, False, []), r_bad)
            self.assertIn("could not parse server port", r_bad.stderr)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])

            # 4) SIGTERM during SIGSTOP cleans up stopped server1, Xvfb, and temp dir with exact 143 exit.
            pid_file = os.path.join(td, "srv1-standalone.pid")
            ready_file = os.path.join(td, "ready-standalone")
            sock_json = os.path.join(td, "sock-standalone.json")
            r_term = run_cli(
                [SMOKE_RESUME],
                env=self._env(
                    {
                        "HAS_BUILD": has_build,
                        "STUB_SERVER1_PID_FILE": pid_file,
                        "STUB_SIGNAL_READY_FILE": ready_file,
                        "STUB_SOCK_JSON": sock_json,
                        "XDG_STATE_HOME": ext_state,
                        "SMOKE_RESUME_DIR": ext_resume,
                    },
                    drop=("SMOKE_RESUME_PARENT",),
                ),
                timeout_s=20.0,
                signal_on_ready=(ready_file, signal.SIGTERM),
                ready_timeout_s=10.0,
            )
            self.assertEqual((r_term.returncode, r_term.timed_out, r_term.leaked_pids), (128 + signal.SIGTERM, False, []), r_term)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])
            sinfo = json.loads(Path(sock_json).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(sinfo["sock_path"], sinfo["sock_dev"], sinfo["sock_ino"])

    def test_smoke_resume_parent_validation_concurrency_and_newline_rejection(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            script_dir = os.path.join(td, "stubs")
            has_out = self._install_stub_binaries(has_build, script_dir)
            ext_state = os.path.join(td, "external-state")
            os.mkdir(ext_state)
            state_sentinel = Path(ext_state, "player.prefs")
            state_sentinel.write_text("keep-ext-state\n", encoding="utf-8")

            # 1) Valid SMOKE_RESUME_PARENT inside $HAS_OUT preserves pre-existing sentinels and removes only
            # its unique smoke-resume.XXXXXX directory.
            valid_parent = os.path.join(has_out, "outer-run")
            os.mkdir(valid_parent)
            parent_key = Path(valid_parent, "player.key")
            parent_save = Path(valid_parent, "battle.save")
            parent_key.write_text("caller-key\n", encoding="utf-8")
            parent_save.write_text("caller-save\n", encoding="utf-8")

            parent_rec = os.path.join(td, "parent-rec")
            os.mkdir(parent_rec)
            r_parent = run_cli(
                [SMOKE_RESUME],
                env=self._env({
                    "HAS_BUILD": has_build,
                    "SMOKE_RESUME_PARENT": valid_parent,
                    "XDG_STATE_HOME": ext_state,
                    "STUB_RECORD_DIR": parent_rec,
                }),
                timeout_s=25.0,
            )
            self.assertEqual((r_parent.returncode, r_parent.timed_out, r_parent.leaked_pids), (0, False, []), r_parent)
            self.assertIn("smoke-resume: the saved battle went on", r_parent.stdout)
            self.assertEqual(sorted(os.listdir(valid_parent)), ["battle.save", "player.key"])
            self.assertEqual(parent_key.read_text(encoding="utf-8"), "caller-key\n")
            self.assertEqual(parent_save.read_text(encoding="utf-8"), "caller-save\n")
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "outer-run", "server"])
            self.assertEqual(state_sentinel.read_text(encoding="utf-8"), "keep-ext-state\n")
            self._assert_resume_records_isolated(self._load_stub_records(parent_rec), valid_parent)

            # 2) Two concurrent runs sharing the same valid SMOKE_RESUME_PARENT get distinct smoke-resume.* dirs
            # and leave pre-existing caller sentinels untouched.
            conc_p1 = os.path.join(td, "conc-parent-1")
            conc_p2 = os.path.join(td, "conc-parent-2")
            os.mkdir(conc_p1)
            os.mkdir(conc_p2)
            rcs, leaked_conc, conc_outs, conc_errs = self._run_concurrent_smoke_resume(
                env_base={
                    "HAS_BUILD": has_build,
                    "SMOKE_RESUME_PARENT": valid_parent,
                    "XDG_STATE_HOME": ext_state,
                },
                rec_dirs=(conc_p1, conc_p2),
            )
            self.assertEqual((rcs, leaked_conc), ([0, 0], []), (conc_outs, conc_errs))
            for out_s in conc_outs:
                self.assertIn("smoke-resume: the saved battle went on", out_s)
            self.assertEqual(sorted(os.listdir(valid_parent)), ["battle.save", "player.key"])
            self.assertEqual(parent_key.read_text(encoding="utf-8"), "caller-key\n")
            self.assertEqual(parent_save.read_text(encoding="utf-8"), "caller-save\n")
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "outer-run", "server"])
            shared_run_dirs = {
                self._assert_resume_records_isolated(self._load_stub_records(rdir), valid_parent)
                for rdir in (conc_p1, conc_p2)
            }
            self.assertEqual(len(shared_run_dirs), 2, shared_run_dirs)

            # 2b) Empty SMOKE_RESUME_PARENT falls back to standalone $HAS_OUT, and SIGTERM during SIGSTOP under
            # a valid SMOKE_RESUME_PARENT removes only smoke-resume.XXXXXX while preserving caller sentinels.
            r_empty_parent = run_cli(
                [SMOKE_RESUME],
                env=self._env({
                    "HAS_BUILD": has_build,
                    "SMOKE_RESUME_PARENT": "",
                    "STUB_BAD_PORT": "1",
                }),
                timeout_s=15.0,
            )
            self.assertEqual((r_empty_parent.returncode, r_empty_parent.timed_out, r_empty_parent.leaked_pids), (1, False, []), r_empty_parent)
            self.assertIn("could not parse server port", r_empty_parent.stderr)
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "outer-run", "server"])

            p_pid_file = os.path.join(td, "srv1-parent.pid")
            p_ready_file = os.path.join(td, "ready-parent")
            p_sock_json = os.path.join(td, "sock-parent.json")
            r_parent_term = run_cli(
                [SMOKE_RESUME],
                env=self._env({
                    "HAS_BUILD": has_build,
                    "SMOKE_RESUME_PARENT": valid_parent,
                    "XDG_STATE_HOME": ext_state,
                    "STUB_SERVER1_PID_FILE": p_pid_file,
                    "STUB_SIGNAL_READY_FILE": p_ready_file,
                    "STUB_SOCK_JSON": p_sock_json,
                }),
                timeout_s=20.0,
                signal_on_ready=(p_ready_file, signal.SIGTERM),
                ready_timeout_s=10.0,
            )
            self.assertEqual((r_parent_term.returncode, r_parent_term.timed_out, r_parent_term.leaked_pids), (128 + signal.SIGTERM, False, []), r_parent_term)
            self.assertEqual(sorted(os.listdir(valid_parent)), ["battle.save", "player.key"])
            self.assertEqual(parent_key.read_text(encoding="utf-8"), "caller-key\n")
            self.assertEqual(parent_save.read_text(encoding="utf-8"), "caller-save\n")
            self.assertEqual(sorted(os.listdir(has_out)), ["client", "outer-run", "server"])
            p_sinfo = json.loads(Path(p_sock_json).read_text(encoding="utf-8"))
            assert_socket_gone_or_replaced(p_sinfo["sock_path"], p_sinfo["sock_dev"], p_sinfo["sock_ino"])

            # 3) Invalid SMOKE_RESUME_PARENT cases are rejected before creating any directory or touching sentinels.
            ext_parent = os.path.join(td, "external-parent")
            os.mkdir(ext_parent)
            ext_key = Path(ext_parent, "player.key")
            ext_save = Path(ext_parent, "battle.save")
            ext_key.write_text("ext-key\n", encoding="utf-8")
            ext_save.write_text("ext-save\n", encoding="utf-8")

            sibling_prefix = f"{has_out}-sibling"
            os.mkdir(sibling_prefix)
            sib_key = Path(sibling_prefix, "player.key")
            sib_save = Path(sibling_prefix, "battle.save")
            sib_key.write_text("sib-key\n", encoding="utf-8")
            sib_save.write_text("sib-save\n", encoding="utf-8")

            escape_link = os.path.join(has_out, "escape-link")
            os.symlink(ext_parent, escape_link)

            reg_file = os.path.join(has_out, "not-a-dir")
            Path(reg_file).write_text("keep-regular\n", encoding="utf-8")

            nl_dir = os.path.join(has_out, "bad\ndir")
            os.mkdir(nl_dir)
            nl_sentinel = Path(nl_dir, "keep.txt")
            nl_sentinel.write_text("keep-nl\n", encoding="utf-8")

            missing_path = os.path.join(has_out, "missing-parent")
            dotdot_escape = os.path.join(valid_parent, "..", "..")
            baseline_has_out = sorted(os.listdir(has_out))

            invalid_parents = (
                ("external_dir", ext_parent),
                ("symlink_escape", escape_link),
                ("dotdot_escape", dotdot_escape),
                ("sibling_prefix", sibling_prefix),
                ("relative_missing", "relative-dir"),
                ("relative_existing", "dev"),
                ("nonexistent_inside", missing_path),
                ("regular_file_inside", reg_file),
                ("newline_existing_dir", nl_dir),
                ("newline_missing", f"{has_out}/missing\ndir"),
            )
            for label, bad_parent in invalid_parents:
                with self.subTest(invalid_parent=label):
                    res = run_cli(
                        [SMOKE_RESUME],
                        env=self._env({
                            "HAS_BUILD": has_build,
                            "SMOKE_RESUME_PARENT": bad_parent,
                        }),
                        timeout_s=10.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertEqual(sorted(os.listdir(has_out)), baseline_has_out)
                    self.assertEqual(sorted(os.listdir(valid_parent)), ["battle.save", "player.key"])
                    self.assertEqual(sorted(os.listdir(ext_parent)), ["battle.save", "player.key"])
                    self.assertEqual(ext_key.read_text(encoding="utf-8"), "ext-key\n")
                    self.assertEqual(ext_save.read_text(encoding="utf-8"), "ext-save\n")
                    self.assertEqual(sorted(os.listdir(sibling_prefix)), ["battle.save", "player.key"])
                    self.assertEqual(sib_key.read_text(encoding="utf-8"), "sib-key\n")
                    self.assertEqual(sib_save.read_text(encoding="utf-8"), "sib-save\n")
                    self.assertEqual(Path(reg_file).read_text(encoding="utf-8"), "keep-regular\n")
                    self.assertEqual(sorted(os.listdir(nl_dir)), ["keep.txt"])
                    self.assertEqual(nl_sentinel.read_text(encoding="utf-8"), "keep-nl\n")
                    self.assertFalse(os.path.exists(missing_path))

            # 4) Newline-containing HAS_BUILD is rejected cleanly before sourcing env.sh or creating any directory.
            nl_root = os.path.join(td, "nl-build-root")
            os.mkdir(nl_root)
            existing_nl_build = os.path.join(nl_root, "existing\nbuild")
            os.mkdir(existing_nl_build)
            for label, bad_build in (
                ("nonexistent_newline", os.path.join(nl_root, "new\nbuild")),
                ("trailing_newline", f"{has_build}\n"),
                ("existing_newline", existing_nl_build),
            ):
                with self.subTest(bad_has_build=label):
                    res = run_cli(
                        [SMOKE_RESUME],
                        env=self._env({"HAS_BUILD": bad_build}, drop=("SMOKE_RESUME_PARENT",)),
                        timeout_s=10.0,
                    )
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (1, False, []), res)
                    self.assertTrue(res.stderr.strip(), res)
                    self.assertEqual(sorted(os.listdir(nl_root)), ["existing\nbuild"])
                    self.assertEqual(os.listdir(existing_nl_build), [])
                    self.assertEqual(sorted(os.listdir(has_out)), baseline_has_out)

            # 5) Physical checkout directory containing a newline behind a newline-free symlink is rejected
            # before sourcing toolchain/env.sh or creating anything under HAS_BUILD.
            for label, dir_name in (("embedded_newline", "checkout\nreal"), ("trailing_newline", "checkout-end\n")):
                with self.subTest(nl_checkout=label):
                    nl_checkout = os.path.join(td, dir_name)
                    os.makedirs(os.path.join(nl_checkout, "dev"))
                    os.makedirs(os.path.join(nl_checkout, "toolchain"))
                    dst_resume = os.path.join(nl_checkout, "dev", "smoke-resume.sh")
                    dst_env = os.path.join(nl_checkout, "toolchain", "env.sh")
                    Path(dst_resume).write_bytes(Path(SMOKE_RESUME).read_bytes())
                    os.chmod(dst_resume, 0o755)
                    Path(dst_env).write_bytes((REPO_ROOT / "toolchain" / "env.sh").read_bytes())
                    clean_link = os.path.join(td, f"clean-link-{label}")
                    os.symlink(nl_checkout, clean_link)
                    empty_has_build = os.path.join(td, f"empty-has-build-{label}")
                    os.mkdir(empty_has_build)
                    r_nl_co = run_cli(
                        [os.path.join(clean_link, "dev", "smoke-resume.sh")],
                        env=self._env({"HAS_BUILD": empty_has_build}, drop=("SMOKE_RESUME_PARENT",)),
                        timeout_s=10.0,
                    )
                    self.assertEqual((r_nl_co.returncode, r_nl_co.timed_out, r_nl_co.leaked_pids), (1, False, []), r_nl_co)
                    self.assertTrue(r_nl_co.stderr.strip(), r_nl_co)
                    self.assertEqual(os.listdir(empty_has_build), [])

    def test_signal_while_a_child_ends_is_not_lost(self) -> None:
        # The child has closed its output but not ended yet. bash 5.2 forgets an INT that comes then to a shell that
        # reads the child through $(...), and a busy machine stretches that moment as the sleep does here.
        real_mktemp = shutil.which("mktemp")
        if real_mktemp is None:
            self.fail("mktemp must be available in PATH")
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            has_out = self._install_stub_binaries(has_build, os.path.join(td, "stubs"))
            slow_bin = os.path.join(td, "slow-bin")
            os.mkdir(slow_bin)
            slow_mktemp = Path(slow_bin, "mktemp")
            slow_mktemp.write_text(
                f'#!/bin/sh\n{shlex.quote(real_mktemp)} "$@"\nexec >&-\n: > "$STUB_MKTEMP_READY"\nsleep 0.5\n',
                encoding="utf-8",
            )
            slow_mktemp.chmod(0o755)
            for target_name, argv in (("smoke-resume", [SMOKE_RESUME]), ("smoke-task", [SMOKE_TASK, "--jobs", "4"])):
                for sig in (signal.SIGINT, signal.SIGTERM):
                    with self.subTest(target=target_name, signal=sig.name):
                        ready = os.path.join(td, f"mktemp-ready-{target_name}-{sig.name}")
                        env = self._env(
                            {"HAS_BUILD": has_build, "STUB_MKTEMP_READY": ready},
                            drop=("SMOKE_JOBS", "SMOKE_RESUME_PARENT"),
                        )
                        env["PATH"] = f"{slow_bin}:{env['PATH']}"
                        res = run_cli(argv, env=env, timeout_s=20.0, signal_on_ready=(ready, sig), ready_timeout_s=10.0)
                        self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (128 + sig, False, []), res)
                        self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])

    def test_signal_as_a_child_ends_leaves_no_endless_wait(self) -> None:
        # bash 5.2 can reap a child and, if a signal comes just then, still count it as running: waiting for it again
        # lasts as long as the server does. With one CPU for the script and its shell as batch work, which never takes the
        # CPU from another as it wakes, the child sends the signal and has ended before the shell runs: that moment.
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            has_out = self._install_stub_binaries(has_build, os.path.join(td, "stubs"))
            signalling_bin = os.path.join(td, "signalling-bin")
            os.mkdir(signalling_bin)
            signalling_sleep = Path(signalling_bin, "sleep")
            signalling_sleep.write_text(
                '#!/bin/sh\nread -r _ _ _ _ shell _ < "/proc/$$/stat"\n'
                'chrt -b -p 0 "$shell"\nkill -s "$STUB_SLEEP_SIGNAL" "$shell"\n',
                encoding="utf-8",
            )
            signalling_sleep.chmod(0o755)
            for name, rc in (("INT", 130), ("TERM", 143)):
                with self.subTest(signal=name):
                    env = self._env(
                        {"HAS_BUILD": has_build, "STUB_SLEEP_SIGNAL": name}, drop=("SMOKE_JOBS", "SMOKE_RESUME_PARENT")
                    )
                    env["PATH"] = f"{signalling_bin}:{env['PATH']}"
                    cpu = random.choice(sorted(os.sched_getaffinity(0)))
                    res = run_cli(["taskset", "-c", str(cpu), SMOKE_RESUME], env=env, timeout_s=20.0)
                    self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (rc, False, []), res)
                    self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])

    def test_shells_with_traps_hold_no_command_substitution(self) -> None:
        # bash 5.2 reads a trap that comes due as it starts on a $(...) as a part of it, and exits 2. No test can hit
        # that moment at will, so this one holds the scripts to what keeps them out of it.
        for script in (SMOKE_TASK, SMOKE_RESUME):
            with self.subTest(script=script):
                code = (ln for ln in Path(script).read_text(encoding="utf-8").splitlines() if not ln.lstrip().startswith("#"))
                self.assertEqual([ln for ln in code if re.search(r"\$\((?!\()|[<>]\(|`", ln)], [])

    def test_early_and_spawn_window_signals_cleanup_all_descendants(self) -> None:
        with tempfile.TemporaryDirectory(prefix=TEMP_PREFIX) as td:
            has_build = os.path.join(td, "build")
            script_dir = os.path.join(td, "stubs")
            has_out = self._install_stub_binaries(has_build, script_dir)

            # 1) Deterministic pre-readiness signal triggered right as server1 starts (before "server up").
            for target_name, argv in (
                ("smoke-resume", [SMOKE_RESUME]),
                ("smoke-task", [SMOKE_TASK, "--jobs", "4"]),
            ):
                for label, sig in (("SIGTERM", signal.SIGTERM), ("SIGINT", signal.SIGINT)):
                    with self.subTest(kind="pre_readiness_server1", target=target_name, signal=label):
                        early_ready = os.path.join(td, f"early-{target_name}-{label}")
                        res = run_cli(
                            argv,
                            env=self._env(
                                {
                                    "HAS_BUILD": has_build,
                                    "STUB_SERVER1_EARLY_READY_FILE": early_ready,
                                },
                                drop=("SMOKE_JOBS", "SMOKE_RESUME_PARENT"),
                            ),
                            timeout_s=20.0,
                            signal_on_ready=(early_ready, sig),
                            ready_timeout_s=10.0,
                        )
                        self.assertEqual((res.returncode, res.timed_out, res.leaked_pids), (128 + sig, False, []), res)
                        self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])

            # 2) Staggered early delays across startup, env.sh sourcing, mktemp, and async spawn/PID windows.
            stagger_cases = (
                ("smoke-resume", [SMOKE_RESUME], signal.SIGTERM, False, (0.005, 0.02, 0.06, 0.15)),
                ("smoke-resume", [SMOKE_RESUME], signal.SIGINT, False, (0.005, 0.03, 0.08)),
                ("smoke-resume", [SMOKE_RESUME], signal.SIGTERM, True, (0.005, 0.02)),
                ("smoke-resume", [SMOKE_RESUME], signal.SIGINT, True, (0.005, 0.02)),
                ("smoke-task", [SMOKE_TASK, "--jobs", "4"], signal.SIGTERM, False, (0.005, 0.02, 0.06, 0.15, 0.30)),
                ("smoke-task", [SMOKE_TASK, "--jobs", "4"], signal.SIGINT, False, (0.005, 0.04, 0.12, 0.25)),
                ("smoke-task", [SMOKE_TASK, "--jobs", "4"], signal.SIGTERM, True, (0.005, 0.02, 0.08)),
                ("smoke-task", [SMOKE_TASK, "--jobs", "4"], signal.SIGINT, True, (0.005, 0.02, 0.08)),
            )
            for target_name, argv, sig, group, delays in stagger_cases:
                for delay_s in delays:
                    with self.subTest(
                        kind="staggered_early", target=target_name, signal=sig.name, group=group, delay_s=delay_s
                    ):
                        res = self._run_cli_signal_after_delay(
                            argv,
                            env=self._env({"HAS_BUILD": has_build}, drop=("SMOKE_JOBS", "SMOKE_RESUME_PARENT")),
                            delay_s=delay_s,
                            sig=sig,
                            group=group,
                            timeout_s=20.0,
                        )
                        self.assertEqual((res.timed_out, res.leaked_pids), (False, []), res)
                        self.assertIn(res.returncode, (128 + sig, -sig), res)
                        self.assertEqual(sorted(os.listdir(has_out)), ["client", "server"])


if __name__ == "__main__":
    unittest.main()
