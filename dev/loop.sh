#!/usr/bin/env bash
# The development loop around dev/battle: a state-preserving restart in place of code hot reload.
#
#     loop.sh run [dev-battle flags]   build, run; when the run saves and exits at a restart request (`mise run
#                                      loop:restart`), build again and continue from the save
#     loop.sh bench [cycles]           the same restart cycle driven by itself, timing each part of it
#
# Run it through mise (`mise run loop`, `mise run bench:loop`), which sets HAS_OUT and the pinned compiler.
set -euo pipefail

: "${HAS_OUT:?run through mise}"
run=$HAS_OUT/loop
exe=$HAS_OUT/dev-battle
# What dev/battle exits with when it saved because a restart was asked for (RESTART_EXIT in its main.pmr).
restart_exit=75

now_ns() { date +%s%N; }
ms_since() { echo $((($(now_ns) - $1) / 1000000)); }

build() { pomar build dev/battle -o "$exe" --quiet; }

# Flags that continue from the save when there is one.
continue_flags() { if [[ -f $run/battle.save ]]; then echo --restore; fi; }

loop_run() {
    mkdir -p "$run"
    while true; do
        started=$(now_ns)
        build
        echo "loop: built in $(ms_since "$started") ms"
        code=0
        # shellcheck disable=SC2046 # the flag is one word or none
        "$exe" --run-dir "$run" $(continue_flags) "$@" || code=$?
        if [[ $code != "$restart_exit" ]]; then
            exit "$code"
        fi
    done
}

# The source change a developer would make, put back on exit: a different value of a constant of the program.
edit_source() { sed -i 's/^let RELOAD_POLL_TICKS = .*/let RELOAD_POLL_TICKS = '"$1"'/' dev/battle/main.pmr; }

loop_bench() {
    local cycles=${1:-5}
    rm -rf "$run"
    mkdir -p "$run"
    local poll
    original=$(grep '^let RELOAD_POLL_TICKS = ' dev/battle/main.pmr)
    trap 'sed -i "s/^let RELOAD_POLL_TICKS = .*/$original/" dev/battle/main.pmr' EXIT
    poll=${original##*= }

    build
    "$exe" --run-dir "$run" > "$run/log" 2>&1 &
    local pid=$!
    waitfor --file "$run/log" --contains "tick 60," --pid $pid --timeout 60s --every 20ms > /dev/null

    printf '%-6s %10s %10s %10s %10s %10s\n' cycle save_ms build_ms start_ms restore_ms total_ms
    for cycle in $(seq "$cycles"); do
        poll=$((poll + 1))
        edit_source "$poll"
        : > "$run/log"
        local asked
        asked=$(now_ns)
        touch "$run/restart"
        wait $pid || [[ $? == "$restart_exit" ]]
        local save=$(ms_since "$asked")

        local built
        built=$(now_ns)
        build
        local build_ms=$(ms_since "$built")

        local launched
        launched=$(now_ns)
        "$exe" --run-dir "$run" --restore > "$run/log" 2>&1 &
        pid=$!
        waitfor --file "$run/log" --contains "dev: ready" --pid $pid --timeout 60s --every 2ms > /dev/null
        local start=$(ms_since "$launched")
        local total=$(ms_since "$asked")
        local restore
        restore=$(sed -n 's/.*restore \([0-9.]*\) ms$/\1/p' "$run/log")
        printf '%-6s %10s %10s %10s %10s %10s\n' "$cycle" "$save" "$build_ms" "$start" "$restore" "$total"
        waitfor --file "$run/log" --contains "tick " --pid $pid --timeout 60s --every 20ms > /dev/null
    done
    touch "$run/restart"
    wait $pid || [[ $? == "$restart_exit" ]]
}

case ${1:-} in
    run)   shift; loop_run "$@" ;;
    bench) shift; loop_bench "$@" ;;
    *)     echo "usage: loop.sh run [flags] | bench [cycles]" >&2; exit 2 ;;
esac
