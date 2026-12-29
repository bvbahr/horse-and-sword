# shellcheck shell=bash disable=SC2154 # env.sh sets here
# Sourced after toolchain/env.sh by what runs the tests. One run fills the machine: two at once are on average done no
# sooner than two in a row, and tests go over their time limit through no fault of the code.

# take_turn: waits until no other run that shares HAS_BUILD is at its tests. The turn is a lock on file descriptor 9,
# which the kernel lets go when the script that called this ends, however it ends. What that script starts has to be
# started with 9>&-, or a program that outlives it keeps the turn.
take_turn() {
    # macOS has no flock. Runs there do not wait for each other.
    command -v flock > /dev/null || return 0
    exec 9>> "$HAS_BUILD/tests.turn"
    if ! flock --nonblock 9; then
        echo "check: waiting for another run to finish its tests: $(cat "$HAS_BUILD/tests.turn")" >&2
        flock 9
    fi
    echo "process $$ in $here, since $(date '+%F %T')" > "$HAS_BUILD/tests.turn"
}
