#!/usr/bin/env bash
# The server's save and resume, end to end: a client plays on a server that is then ended by a signal, as it is in
# practice; the server saves on its way out. A second server goes on from that save, and the same client gets its seat
# back by the key it kept. Both servers are opened to the internet, and the line the first one printed joins the second,
# with its port, as the battle's code goes on with the battle; that code is in no log.
#
# The first server is also held still for a while, which only a real process can be: its tests hold the arithmetic,
# and this that the host still asks it.
#
# A client that is still running when its server is started again where it was begins anew with it. Its tests hold what
# it keeps and says; this that a second beginning is drawn on a real renderer, and that its figures can still be read.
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
got_signal=0
pending_rc=""
captured=()
here=""
HAS_OUT=""
XDG_CACHE_HOME=""
started=""
printed_to=""
code=0
parsed_port=""
parsed_line=""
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
    got_signal=1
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

# Runs a command as a child that ignores INT and TERM, and waits for it however many signals come meanwhile.
#
# While INT and TERM have traps, this shell runs its children only with & and wait, and holds neither $(...) nor <(...).
# bash 5.2 forgets an INT that comes while it reaps a child any other way, and reads a trap that comes due as it starts
# on a $(...) as a part of that: "unexpected EOF while looking for matching `)'", exit 2. A busy machine widens both
# windows.
shielded() {
    local held=$spawning pid rc
    check_pending_signal
    spawning=1
    (
        trap '' INT TERM
        "$@"
    ) &
    pid=$!
    got_signal=0
    rc=0
    wait "$pid" || rc=$?
    # A signal ends the wait. If the child ended at that moment, bash 5.2 has reaped it but still counts it as running,
    # and would wait again until every other child has ended; the system knows better. The exit code can be lost with it,
    # which is no matter, as the script ends at its next check.
    if ((got_signal)); then
        rc=0
        while kill -0 "$pid" 2>/dev/null; do
            wait "$pid" || true
        done
    fi
    spawning=$held
    ((spawning)) || check_pending_signal
    return "$rc"
}

# Keeps the lines a shielded command prints in $captured. They come through a here-string's pipe, which its reader can
# open for writing too, so that there is no file to name or to clean up; the here-string's own line is skipped.
capture() {
    local pipe
    exec {pipe}<<< ""
    shielded "$@" >> "/proc/self/fd/$pipe"
    mapfile -t -s 1 -u "$pipe" captured
    exec {pipe}<&-
}

fail() {
    echo "smoke-resume: $*" >&2
    exit 1
}

# Fails with a message and the log that shows why.
fail_with_log() {
    echo "smoke-resume: $2" >&2
    shielded cat "$1" >&2 || true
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
# Its standard output goes to $printed_to instead, where one is named.
start() {
    local log=$1
    shift
    check_pending_signal
    spawning=1
    (
        trap - INT TERM
        if [[ -n $printed_to ]]; then
            exec >"$printed_to"
        fi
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
    until shielded grep -qF -- "$text" "$file" 2>/dev/null; do
        if ((waited >= deadline_s * 10)); then
            fail_with_log "$file" "'$text' never came to $file in ${deadline_s}s:"
        fi
        shielded sleep 0.1
        waited=$((waited + 1))
    done
}

# Waits until the process has ended, within the deadline, and gives its exit code in $code.
await() {
    local pid=$1 waited=0
    while kill -0 "$pid" 2>/dev/null; do
        ((waited < deadline_s * 10)) || fail "process $pid did not end in ${deadline_s}s"
        shielded sleep 0.1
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
    capture sed -nE '/server up: .* on [0-9.]+:[0-9]+([,[:space:]]|$)/{s/.*server up: .* on [0-9.]+:([0-9]+)([,[:space:]]|$).*/\1/p;q;}' "$1"
    port=${captured[0]:-}
    if [[ ! $port =~ ^[0123456789]{1,5}$ ]] || ((10#$port < 1 || 10#$port > 65535)); then
        fail_with_log "$1" "could not parse server port from $1:"
    fi
    parsed_port=$port
}

# The line a server on the loopback printed to join it by, with its code, stored in $parsed_line. It is shown by no
# failure, as it holds that code.
line_of() {
    local out=$1 port=$2
    capture head -n 1 -- "$out"
    parsed_line=${captured[0]:-}
    if [[ ! $parsed_line =~ ^127\.0\.0\.1:$port/[^[:space:]/]+$ ]]; then
        fail "the server printed no line to join it by in $out"
    fi
}

# Resolves an existing directory physically; the shell's own cd keeps a trailing newline, so symlink targets cannot
# smuggle one.
resolve_physical_dir() {
    local back=$PWD
    CDPATH="" cd -P -- "$1" 2>/dev/null || return 1
    resolved_dir=$PWD
    cd -- "$back" || return 1
    [[ $resolved_dir != *$'\n'* ]]
}

# Sources toolchain/env.sh, for a child to run, and prints a line for each path it works out; rejecting newlines first
# keeps the lines lossless.
print_build_paths() {
    # shellcheck source=toolchain/env.sh
    . "$1/../toolchain/env.sh"
    if [[ $here == *$'\n'* || $HAS_OUT == *$'\n'* || $XDG_CACHE_HOME == *$'\n'* ]]; then
        echo "smoke-resume: resolved build paths must not contain newlines" >&2
        exit 1
    fi
    printf '%s\n%s\n%s\n' "$here" "$HAS_OUT" "$XDG_CACHE_HOME"
}

main() {
    local script_dir canon_out canon_parent parent_dir server client smoke_run server1 port1 client1 server2 port2
    local server3 port3 client3 server4 battle_code found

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

    # Shielded, so that a process-group INT/TERM cannot kill env.sh's pipeline before it reaps sha256sum/cut.
    capture print_build_paths "$script_dir"
    here=${captured[0]:-}
    HAS_OUT=${captured[1]:-}
    XDG_CACHE_HOME=${captured[2]:-}
    if [[ -z $here || -z $HAS_OUT || -z $XDG_CACHE_HOME ]]; then
        fail "failed to resolve build paths from toolchain/env.sh"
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

    # No signal is acted on between making the directory and knowing its name, or it would stay behind.
    check_pending_signal
    spawning=1
    capture mktemp -d "$parent_dir/smoke-resume.XXXXXX"
    run=${captured[0]:-}
    spawning=0
    check_pending_signal

    export XDG_STATE_HOME=$run/state
    shielded mkdir -p -- "$XDG_STATE_HOME"
    cd -- "$here"

    # Any port the system gives, so that the runs of several checkouts at once never meet.
    printed_to=$run/server1.out
    start "$run/server1.log" "$server" --port 0 --internet 127.0.0.1 --save "$run/battle.save"
    printed_to=""
    server1=$started
    expect "$run/server1.log" "server up"
    port_of "$run/server1.log"
    port1=$parsed_port
    # said after the lines, which are then there to be read
    expect "$run/server1.log" "holds the battle's code"
    line_of "$run/server1.out" "$port1"
    battle_code=${parsed_line#*/}
    start "$run/client1.log" env PYTHONDONTWRITEBYTECODE=1 python3 -B "$smoke_run" xvfb --dir "$run" -- \
        "$client" --scenario render_gate --join "$parsed_line" --frames 100000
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
    ((code == 0)) || fail_with_log "$run/server1.log" "the first server ended with code $code:"
    expect "$run/server1.log" "host: saved tick"
    [[ -s "$run/battle.save" ]] || fail "the first server left no save at $run/battle.save"
    # the client gives up on a host that has gone silent, and lets go of its key file
    await "$client1"

    printed_to=$run/server2.out
    start "$run/server2.log" "$server" --port 0 --internet 127.0.0.1 --resume "$run/battle.save" \
        --save "$run/battle2.save"
    printed_to=""
    server2=$started
    expect "$run/server2.log" "server up"
    port_of "$run/server2.log"
    port2=$parsed_port
    check_pending_signal
    spawning=1
    (
        trap - INT TERM
        exec env PYTHONDONTWRITEBYTECODE=1 python3 -B "$smoke_run" xvfb --dir "$run" -- \
            "$client" --scenario render_gate --join "127.0.0.1:$port2/$battle_code" --frames 60
    ) >"$run/client2.log" 2>&1 &
    fg_pid=$!
    spawning=0
    check_pending_signal
    code=0
    wait "$fg_pid" || code=$?
    fg_pid=""
    ((code == 0)) || fail_with_log "$run/client2.log" "the returning client failed:"
    expect "$run/server2.log" "taken again by its key"
    expect "$run/server2.log" "resumed from"
    kill -TERM "$server2"
    await "$server2"
    ((code == 0)) || fail_with_log "$run/server2.log" "the second server ended with code $code:"
    expect "$run/server2.log" "host: saved tick"

    # The client draws a number of frames, far more than it has drawn when its server is ended and started again.
    start "$run/server3.log" "$server" --hosting strike_apart --port 0 --save "$run/strike.save"
    server3=$started
    expect "$run/server3.log" "server up"
    port_of "$run/server3.log"
    port3=$parsed_port
    start "$run/client3.log" env PYTHONDONTWRITEBYTECODE=1 python3 -B "$smoke_run" xvfb --dir "$run" -- \
        "$client" --scenario render_gate_strike --join "127.0.0.1:$port3" --key-file "$run/strike.key" \
        --bench --warmup 0 --frames 300 --width 320 --height 180
    client3=$started
    expect "$run/client3.log" "first snapshot"
    kill -TERM "$server3"
    await "$server3"
    ((code == 0)) || fail_with_log "$run/server3.log" "the third server ended with code $code:"
    start "$run/server4.log" "$server" --hosting strike_apart --port "$port3" --resume "$run/strike.save" \
        --save "$run/strike2.save"
    server4=$started
    expect "$run/server4.log" "server up"
    await "$client3"
    ((code == 0)) || fail_with_log "$run/client3.log" "the client whose server was started again failed:"
    expect "$run/client3.log" "the host has started again"
    capture grep -cF -- "client: first snapshot" "$run/client3.log"
    [[ ${captured[0]} == 2 ]] || fail_with_log "$run/client3.log" "the client did not begin twice:"
    # printed once the run is over, from what the second beginning measured
    expect "$run/client3.log" "battle-render bench:"
    expect "$run/client3.log" "every frame: "
    kill -TERM "$server4"
    await "$server4"
    ((code == 0)) || fail_with_log "$run/server4.log" "the fourth server ended with code $code:"

    capture grep -rlF -- "$battle_code" "$run"
    for found in "${captured[@]}"; do
        case $found in
            "$run/server1.out" | "$run/server2.out" | "$run/battle.save.code" | "$run/battle2.save.code") ;;
            *) fail "the code of the battle is in $found" ;;
        esac
    done
    echo "smoke-resume: the saved battle went on under its code, its player got their seat back by their key, and a client that stayed began anew with it"
}

main "$@"
