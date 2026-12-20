#!/usr/bin/env bash
# The server's save and resume, end to end: a client plays on a server that is then ended by a signal, as it is in
# practice; the server saves on its way out. A second server goes on from that save, and the same client key file gets
# its seat back by its key.
#
# Run it through mise (`mise run smoke`), which sets HAS_OUT and builds the server and the client.
set -euo pipefail

: "${HAS_OUT:?run through mise}"
run=$HAS_OUT/smoke-resume
server=$HAS_OUT/server
client=$HAS_OUT/client
wait_s=60s

rm -rf "$run"
mkdir -p "$run"

pids=()
cleanup() { kill "${pids[@]}" 2>/dev/null || true; }
trap cleanup EXIT

# Starts the command in the background, its output in the file named first, and keeps its pid in $started.
start() {
    local log=$1
    shift
    "$@" >"$log" 2>&1 &
    started=$!
    pids+=("$started")
}

# Fails with the file's lines unless it holds the text within the time.
expect() {
    waitfor --file "$1" --contains "$2" --timeout "$wait_s" >/dev/null || { echo "smoke-resume: '$2' never came to $1:" >&2; cat "$1" >&2; exit 1; }
}

start "$run/server1.log" "$server" --port 17778 --save "$run/battle.save"
server1=$started
expect "$run/server1.log" "server up"
start "$run/client1.log" xvfb-run --auto-servernum "$client" --scenario render_gate --join 127.0.0.1:17778 --key-file "$run/player.key" --frames 100000
client1=$started
expect "$run/client1.log" "first snapshot"

# The way a server is ended: it saves before it goes down.
kill -TERM "$server1"
waitfor --pid "$server1" --timeout "$wait_s" >/dev/null
expect "$run/server1.log" "host: saved tick"
test -s "$run/battle.save"
# the client gives up on a host that has gone silent, and lets go of its key file
waitfor --pid "$client1" --timeout "$wait_s" >/dev/null

start "$run/server2.log" "$server" --port 17779 --resume "$run/battle.save" --save "$run/battle2.save"
server2=$started
expect "$run/server2.log" "server up"
xvfb-run --auto-servernum "$client" --scenario render_gate --join 127.0.0.1:17779 --key-file "$run/player.key" --frames 60 >"$run/client2.log" 2>&1
expect "$run/server2.log" "taken again by its key"
expect "$run/server2.log" "resumed from"
kill -TERM "$server2"
waitfor --pid "$server2" --timeout "$wait_s" >/dev/null
expect "$run/server2.log" "host: saved tick"
echo "smoke-resume: the saved battle went on, and its player got their seat back by their key"
