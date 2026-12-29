#!/usr/bin/env bash
# The server's save and resume, end to end: a client plays on a server that is then ended by a signal, as it is in
# practice; the server saves on its way out. A second server goes on from that save, and the same client key file gets
# its seat back by its key.
#
# The first server is also held still for a while, which only a real process can be: its tests hold the arithmetic,
# and this that the host still asks it.
#
# Run it through mise (`mise run smoke`), which builds the server and the client. It needs nothing but
# bash and what the smoke already uses, so CI runs it as it is.
set -euo pipefail
shopt -s inherit_errexit

# The longest any one thing is waited for; a CI machine is slow, a hang is not worth more.
deadline_s=60
run=""
pids=()
fg_pid=""
spawning=0
pending_rc=""
here=""
HAS_OUT=""
XDG_CACHE_HOME=""
started=""
code=0
parsed_port=""
resolved_dir=""

# Ends what is still running, each with the processes it started. SIGCONT goes before SIGTERM and SIGKILL so a
# SIGSTOP'd server cannot ignore termination (L-ITO7S6YQHK2GQVBY).
cleanup() {
    local rc=$?
    trap '' INT TERM
    set +e
    if [[ -n $pending_rc ]]; then
        rc=$pending_rc
    fi
    local pid alive i
    if [[ -n $fg_pid ]]; then
        kill -CONT "$fg_pid" 2>/dev/null || true
        kill -TERM "$fg_pid" 2>/dev/null || true
    fi
    for pid in "${pids[@]+"${pids[@]}"}"; do
        kill -CONT -- "-$pid" 2>/dev/null || true
        kill -CONT "$pid" 2>/dev/null || true
        kill -TERM -- "-$pid" 2>/dev/null || true
        kill -TERM "$pid" 2>/dev/null || true
    done
    for ((i = 0; i < 100; i++)); do
        alive=0
        if [[ -n $fg_pid ]] && kill -0 "$fg_pid" 2>/dev/null; then
            alive=1
            if ((i == 2 || i == 6)); then
                kill -CONT "$fg_pid" 2>/dev/null || true
                kill -TERM "$fg_pid" 2>/dev/null || true
            fi
        fi
        for pid in "${pids[@]+"${pids[@]}"}"; do
            if kill -0 -- "-$pid" 2>/dev/null || kill -0 "$pid" 2>/dev/null; then
                alive=1
                if ((i == 2 || i == 6)); then
                    kill -CONT -- "-$pid" 2>/dev/null || true
                    kill -CONT "$pid" 2>/dev/null || true
                    kill -TERM -- "-$pid" 2>/dev/null || true
                    kill -TERM "$pid" 2>/dev/null || true
                else
                    break
                fi
            fi
        done
        ((alive == 0)) && break
        sleep 0.05
    done
    if [[ -n $fg_pid ]] && kill -0 "$fg_pid" 2>/dev/null; then
        kill -CONT "$fg_pid" 2>/dev/null || true
        kill -KILL "$fg_pid" 2>/dev/null || true
    fi
    for pid in "${pids[@]+"${pids[@]}"}"; do
        if kill -0 -- "-$pid" 2>/dev/null || kill -0 "$pid" 2>/dev/null; then
            kill -CONT -- "-$pid" 2>/dev/null || true
            kill -CONT "$pid" 2>/dev/null || true
            kill -KILL -- "-$pid" 2>/dev/null || true
            kill -KILL "$pid" 2>/dev/null || true
        fi
    done
    if [[ -n $fg_pid ]]; then
        wait "$fg_pid" 2>/dev/null || true
    fi
    for pid in "${pids[@]+"${pids[@]}"}"; do
        wait "$pid" 2>/dev/null || true
    done
    if [[ -n $run ]]; then
        rm -rf -- "$run"
    fi
    exit "$rc"
}

on_signal() {
    if [[ -z $pending_rc ]]; then
        pending_rc=$1
    fi
    if ((spawning)); then
        return 0
    fi
    exit "$pending_rc"
}

check_pending_signal() {
    if [[ -n $pending_rc ]]; then
        exit "$pending_rc"
    fi
}

fail() {
    echo "smoke-resume: $*" >&2
    exit 1
}

# Removes a finished process group from cleanup once no member remains, avoiding signals to a reaped PGID.
untrack() {
    local done_pid=$1 pid remaining=()
    for pid in "${pids[@]+"${pids[@]}"}"; do
        if [[ $pid != "$done_pid" ]]; then
            remaining+=("$pid")
        fi
    done
    pids=("${remaining[@]+"${remaining[@]}"}")
}

# Starts the command in a process group of its own, its output in the file named first, and keeps its pid in $started.
start() {
    local log=$1
    shift
    check_pending_signal
    spawning=1
    (
        trap - INT TERM
        exec setsid "$@"
    ) >"$log" 2>&1 &
    started=$!
    pids+=("$started")
    spawning=0
    check_pending_signal
}

# Waits until the file holds the text, within the deadline.
expect() {
    local file=$1 text=$2 waited=0
    until grep -qF -- "$text" "$file" 2>/dev/null; do
        if ((waited >= deadline_s * 10)); then
            echo "smoke-resume: '$text' never came to $file in ${deadline_s}s:" >&2
            cat "$file" >&2
            exit 1
        fi
        sleep 0.1
        waited=$((waited + 1))
    done
}

# Waits until the process has ended, within the deadline, and gives its exit code in $code.
await() {
    local pid=$1 waited=0
    while kill -0 "$pid" 2>/dev/null; do
        ((waited < deadline_s * 10)) || fail "process $pid did not end in ${deadline_s}s"
        sleep 0.1
        waited=$((waited + 1))
    done
    code=0
    wait "$pid" || code=$?
    if ! kill -0 -- "-$pid" 2>/dev/null; then
        untrack "$pid"
    fi
}

# The port a server says it listens on, in the line it prints once it is up, stored in $parsed_port.
port_of() {
    local port
    [[ -r $1 ]] || fail "missing server log $1"
    check_pending_signal
    spawning=1
    port=$(
        trap '' INT TERM
        exec sed -nE '/server up: .* on [0-9.]+:[0-9]+([,[:space:]]|$)/{s/.*server up: .* on [0-9.]+:([0-9]+)([,[:space:]]|$).*/\1/p;q;}' "$1"
    )
    spawning=0
    check_pending_signal
    if [[ ! $port =~ ^[0123456789]{1,5}$ ]] || ((10#$port < 1 || 10#$port > 65535)); then
        fail "could not parse server port from $1:" "$(cat "$1" 2>/dev/null || true)"
    fi
    parsed_port=$port
}

# Resolves an existing directory physically without losing trailing newlines, so symlink targets cannot smuggle them.
resolve_physical_dir() {
    local target=$1 raw=""
    check_pending_signal
    spawning=1
    raw=$(
        trap '' INT TERM
        cd -P -- "$target" 2>/dev/null && pwd -P && printf x
    ) || raw=""
    spawning=0
    check_pending_signal
    if [[ $raw != *$'\nx' ]]; then
        return 1
    fi
    resolved_dir=${raw%$'\nx'}
    [[ -n $resolved_dir && $resolved_dir != *$'\n'* ]]
}

main() {
    local script_dir env_out canon_out canon_parent parent_dir server client smoke_run server1 port1 client1 server2 port2

    trap 'on_signal 130' INT
    trap 'on_signal 143' TERM
    trap cleanup EXIT

    script_dir=${BASH_SOURCE[0]%/*}
    if [[ $script_dir == "${BASH_SOURCE[0]}" ]]; then
        script_dir=.
    elif [[ -z $script_dir ]]; then
        script_dir=/
    fi

    if [[ ${BASH_SOURCE[0]} == *$'\n'* || $script_dir == *$'\n'* || $PWD == *$'\n'* || ${HAS_BUILD:-} == *$'\n'* ]]; then
        fail "paths and HAS_BUILD must not contain newlines"
    fi
    if [[ -n ${SMOKE_RESUME_PARENT:-} ]]; then
        if [[ $SMOKE_RESUME_PARENT == *$'\n'* ]]; then
            fail "SMOKE_RESUME_PARENT must not contain newlines"
        fi
        if [[ $SMOKE_RESUME_PARENT != /* ]]; then
            fail "SMOKE_RESUME_PARENT must be an absolute path: $SMOKE_RESUME_PARENT"
        fi
        if [[ ! -d $SMOKE_RESUME_PARENT ]]; then
            fail "SMOKE_RESUME_PARENT must be an existing directory: $SMOKE_RESUME_PARENT"
        fi
    fi

    # Reject symlinked checkout or build roots whose physical paths contain newlines before env.sh creates $HAS_OUT.
    resolve_physical_dir "$script_dir" || fail "could not resolve script directory without newlines: $script_dir"
    resolve_physical_dir "$script_dir/.." || fail "could not resolve checkout directory without newlines: $script_dir/.."
    if [[ -n ${HAS_BUILD:-} && -d $HAS_BUILD ]]; then
        resolve_physical_dir "$HAS_BUILD" || fail "HAS_BUILD must not resolve to a path with newlines: $HAS_BUILD"
    fi

    # Source toolchain/env.sh in a signal-shielded subshell while deferring parent exit so a process-group INT/TERM
    # cannot kill env.sh's pipeline subshell before it reaps sha256sum/cut; reject newlines inside before printing so
    # the line-delimited handoff is lossless.
    check_pending_signal
    spawning=1
    env_out=$(
        trap '' INT TERM
        # shellcheck source=toolchain/env.sh
        . "$script_dir/../toolchain/env.sh"
        if [[ $here == *$'\n'* || $HAS_OUT == *$'\n'* || $XDG_CACHE_HOME == *$'\n'* ]]; then
            echo "smoke-resume: resolved build paths must not contain newlines" >&2
            exit 1
        fi
        printf '%s\n%s\n%s\n' "$here" "$HAS_OUT" "$XDG_CACHE_HOME"
    )
    spawning=0
    check_pending_signal
    {
        IFS= read -r here
        IFS= read -r HAS_OUT
        IFS= read -r XDG_CACHE_HOME
    } <<< "$env_out"
    if [[ -z $here || -z $HAS_OUT || -z $XDG_CACHE_HOME ]]; then
        fail "failed to resolve build paths from toolchain/env.sh"
    fi
    if [[ $here == *$'\n'* || $HAS_OUT == *$'\n'* || $XDG_CACHE_HOME == *$'\n'* ]]; then
        fail "resolved build paths must not contain newlines"
    fi
    export HAS_BUILD HAS_OUT XDG_CACHE_HOME

    resolve_physical_dir "$here" || fail "could not resolve checkout directory without newlines: $here"
    resolve_physical_dir "$HAS_OUT" || fail "could not resolve HAS_OUT directory: $HAS_OUT"
    canon_out=$resolved_dir
    if [[ $canon_out == / ]]; then
        fail "HAS_OUT must not resolve to /: $HAS_OUT"
    fi

    # Nesting under an outer runner's private directory ensures SIGKILL leaves no stray keys or saves outside it.
    if [[ -n ${SMOKE_RESUME_PARENT:-} ]]; then
        resolve_physical_dir "$SMOKE_RESUME_PARENT" || fail "invalid SMOKE_RESUME_PARENT directory: $SMOKE_RESUME_PARENT"
        canon_parent=$resolved_dir
        if [[ $canon_parent != "$canon_out" && $canon_parent != "$canon_out"/* ]]; then
            fail "SMOKE_RESUME_PARENT must stay inside HAS_OUT ($canon_out): $SMOKE_RESUME_PARENT"
        fi
        parent_dir=$canon_parent
    else
        parent_dir=$canon_out
    fi

    server=$canon_out/server
    client=$canon_out/client
    smoke_run=$here/dev/smoke_run.py

    check_pending_signal
    spawning=1
    run=$(
        trap '' INT TERM
        exec mktemp -d "$parent_dir/smoke-resume.XXXXXX"
    )
    spawning=0
    check_pending_signal

    export XDG_STATE_HOME=$run/state
    mkdir -p -- "$XDG_STATE_HOME"
    cd -- "$here"

    # Any port the system gives, so that the runs of several checkouts at once never meet.
    start "$run/server1.log" "$server" --port 0 --save "$run/battle.save"
    server1=$started
    expect "$run/server1.log" "server up"
    port_of "$run/server1.log"
    port1=$parsed_port
    start "$run/client1.log" env PYTHONDONTWRITEBYTECODE=1 python3 -B "$smoke_run" xvfb --dir "$run" -- \
        "$client" --scenario render_gate --join "127.0.0.1:$port1" --key-file "$run/player.key" --frames 100000
    client1=$started
    expect "$run/client1.log" "first snapshot"

    # Longer than the host makes up for, and shorter than the client waits for its host.
    kill -STOP "$server1"
    check_pending_signal
    spawning=1
    sleep 4 &
    fg_pid=$!
    spawning=0
    check_pending_signal
    wait "$fg_pid"
    fg_pid=""
    kill -CONT "$server1"
    expect "$run/server1.log" "host: stood still"

    # The way a server is ended: it saves before it goes down.
    kill -TERM "$server1"
    await "$server1"
    ((code == 0)) || fail "the first server ended with code $code:" "$(cat "$run/server1.log")"
    expect "$run/server1.log" "host: saved tick"
    [[ -s "$run/battle.save" ]] || fail "the first server left no save at $run/battle.save"
    # the client gives up on a host that has gone silent, and lets go of its key file
    await "$client1"

    start "$run/server2.log" "$server" --port 0 --resume "$run/battle.save" --save "$run/battle2.save"
    server2=$started
    expect "$run/server2.log" "server up"
    port_of "$run/server2.log"
    port2=$parsed_port
    check_pending_signal
    spawning=1
    (
        trap - INT TERM
        exec env PYTHONDONTWRITEBYTECODE=1 python3 -B "$smoke_run" xvfb --dir "$run" -- \
            "$client" --scenario render_gate --join "127.0.0.1:$port2" --key-file "$run/player.key" --frames 60
    ) >"$run/client2.log" 2>&1 &
    fg_pid=$!
    spawning=0
    check_pending_signal
    code=0
    wait "$fg_pid" || code=$?
    fg_pid=""
    ((code == 0)) || fail "the returning client failed:" "$(cat "$run/client2.log")"
    expect "$run/server2.log" "taken again by its key"
    expect "$run/server2.log" "resumed from"
    kill -TERM "$server2"
    await "$server2"
    ((code == 0)) || fail "the second server ended with code $code:" "$(cat "$run/server2.log")"
    expect "$run/server2.log" "host: saved tick"
    echo "smoke-resume: the saved battle went on, and its player got their seat back by their key"
}

main "$@"
