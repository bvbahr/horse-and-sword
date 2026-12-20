#!/usr/bin/env bash
# The development loop around dev/battle: a state-preserving restart in place of code hot reload.
#
#     loop.sh run [dev-battle flags]   build, run; when the run saves and exits at a restart request (`mise run
#                                      loop:restart`), build again and continue from the save
#     loop.sh bench [cycles]           the same restart cycle driven by itself, timing each part of it
#
# Run it through mise (`mise run loop`, `mise run bench:loop`), which puts the pinned compiler on PATH.
set -euo pipefail

# shellcheck source=toolchain/env.sh
. "$(dirname "${BASH_SOURCE[0]}")/../toolchain/env.sh"
run=$HAS_OUT/loop
exe=$HAS_OUT/dev-battle
# What dev/battle exits with when it saved because a restart was asked for: EX_TEMPFAIL of sysexits.h. It is
# passed to the program, so this is the one place that names it.
restart_exit=75

now_ns() { date +%s%N; }
ms_since() { echo $((($(now_ns) - $1) / 1000000)); }

# Builds the program from the sources under the folder `$1`, or from here.
build() { (cd "${1:-.}" && pomar build dev/battle -o "$exe" --quiet); }

# Builds, and when that fails (the compiler has said why) waits for the next restart request, which is the developer
# saying the code is fixed.
build_until_it_builds() {
    while ! build; do
        echo "loop: the build failed; fix it, then \`mise run loop:restart\`" >&2
        rm -f "$run/restart"
        waitfor --file "$run/restart" --timeout 1h --every 200ms > /dev/null || true
        rm -f "$run/restart"
    done
}

# Flags that continue from the save when there is one.
continue_flags() { if [[ -f $run/battle.save ]]; then echo --restore; fi; }

loop_run() {
    mkdir -p "$run"
    while true; do
        started=$(now_ns)
        build_until_it_builds
        echo "loop: built in $(ms_since "$started") ms"
        code=0
        # shellcheck disable=SC2046 # the flag is one word or none
        "$exe" --run-dir "$run" --restart-exit "$restart_exit" $(continue_flags) "$@" || code=$?
        if [[ $code != "$restart_exit" ]]; then
            exit "$code"
        fi
    done
}

# The source change a developer would make: a different value of a constant of the program.
edit_source() { sed -i 's/^let RELOAD_POLL_TICKS = .*/let RELOAD_POLL_TICKS = '"$1"'/' "$run/src/dev/battle/main.pmr"; }

loop_bench() {
    local cycles=${1:-5}
    rm -rf "$run"
    mkdir -p "$run"
    # The edits are made to a copy of the sources, so a bench never touches the checkout.
    mkdir -p "$run/src"
    cp -r core dev "$run/src/"
    local poll
    poll=$(sed -n 's/^let RELOAD_POLL_TICKS = //p' "$run/src/dev/battle/main.pmr")

    build "$run/src"
    "$exe" --run-dir "$run" --restart-exit "$restart_exit" > "$run/log" 2>&1 &
    local pid=$!
    waitfor --file "$run/log" --contains "tick 60," --pid $pid --timeout 60s --every 20ms > /dev/null

    printf '%-6s %10s %10s %10s %10s %10s\n' cycle save_ms build_ms start_ms restore_ms total_ms
    for cycle in $(seq "$cycles"); do
        poll=$((poll + 1))
        edit_source "$poll"
        : > "$run/log"
        local asked save built build_ms launched start total restore
        asked=$(now_ns)
        touch "$run/restart"
        wait $pid || [[ $? == "$restart_exit" ]]
        save=$(ms_since "$asked")

        built=$(now_ns)
        build "$run/src"
        build_ms=$(ms_since "$built")

        launched=$(now_ns)
        "$exe" --run-dir "$run" --restart-exit "$restart_exit" --restore > "$run/log" 2>&1 &
        pid=$!
        waitfor --file "$run/log" --contains "dev: ready" --pid $pid --timeout 60s --every 2ms > /dev/null
        start=$(ms_since "$launched")
        total=$(ms_since "$asked")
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
