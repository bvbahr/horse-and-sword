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

# shellcheck source=toolchain/env.sh
. "$(dirname "${BASH_SOURCE[0]}")/../toolchain/env.sh"
run=$HAS_OUT/smoke-resume
server=$HAS_OUT/server
client=$HAS_OUT/client
# The longest any one thing is waited for; a CI machine is slow, a hang is not worth more.
deadline_s=60

rm -rf "$run"
mkdir -p "$run"

pids=()
# Ends what is still running, each with the processes it started: a client is xvfb-run's child.
cleanup() {
    local pid
    for pid in "${pids[@]}"; do
        kill -TERM -- "-$pid" 2>/dev/null || true
    done
}
trap cleanup EXIT

fail() {
    echo "smoke-resume: $*" >&2
    exit 1
}

# Starts the command in a process group of its own, its output in the file named first, and keeps its pid in $started.
start() {
    local log=$1
    shift
    setsid "$@" >"$log" 2>&1 &
    started=$!
    pids+=("$started")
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
}

# The port a server says it listens on, in the line it prints once it is up.
port_of() {
    sed -n 's/.*server up: .* on [0-9.]*:\([0-9]*\),.*/\1/p' "$1"
}

# Any port the system gives, so that the runs of several checkouts at once never meet.
start "$run/server1.log" "$server" --port 0 --save "$run/battle.save"
server1=$started
expect "$run/server1.log" "server up"
start "$run/client1.log" xvfb-run --auto-servernum "$client" --scenario render_gate --join "127.0.0.1:$(port_of "$run/server1.log")" --key-file "$run/player.key" --frames 100000
client1=$started
expect "$run/client1.log" "first snapshot"

# Longer than a player may be silent, and shorter than the client waits for its host.
kill -STOP "$server1"
sleep 4
kill -CONT "$server1"
expect "$run/server1.log" "host: stood still"
# a seat wrongly taken would be said in the same turn of the host's loop
sleep 0.5
! sed -n '/host: stood still/,$p' "$run/server1.log" | grep -qF "silent for" || fail "the host counted its own standing still as its player's silence:" "$(cat "$run/server1.log")"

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
xvfb-run --auto-servernum "$client" --scenario render_gate --join "127.0.0.1:$(port_of "$run/server2.log")" --key-file "$run/player.key" --frames 60 >"$run/client2.log" 2>&1 || fail "the returning client failed:" "$(cat "$run/client2.log")"
expect "$run/server2.log" "taken again by its key"
expect "$run/server2.log" "resumed from"
kill -TERM "$server2"
await "$server2"
((code == 0)) || fail "the second server ended with code $code:" "$(cat "$run/server2.log")"
expect "$run/server2.log" "host: saved tick"
echo "smoke-resume: the saved battle went on, and its player got their seat back by their key"
