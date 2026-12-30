# shellcheck shell=bash
# Sourced after toolchain/env.sh by the checks whose parts do not depend on each other. Somebody waits for them, so the
# parts run at the same time; all of them finish, so that one run shows every failure.

parts_out=$(mktemp -d "$HAS_OUT/parts.XXXXXXXXXXXX")
part_names=()
part_pids=()
parts_failed=()

# shellcheck disable=SC2329 # the trap calls it
stop_parts() {
    local group
    for group in $(jobs -p); do
        kill -- "-$group" 2> /dev/null || true
    done
    wait
    rm -rf "$parts_out"
}
trap stop_parts EXIT
trap 'exit 1' HUP INT TERM

# part <name> <command...>: starts a part.
part() {
    # Job control gives it a process group, through which stop_parts reaches the programs that the part itself started.
    set -m
    "${@:2}" < /dev/null > "$parts_out/${#part_names[@]}" 2>&1 &
    set +m
    part_pids[${#part_names[@]}]=$!
    part_names+=("$1")
}

# Waits for the parts started so far and shows what each wrote, the failed ones last, where the reader of a long log looks.
show_parts() {
    local i status failed=()
    for i in "${!part_pids[@]}"; do
        status=0
        wait "${part_pids[i]}" || status=$?
        unset "part_pids[i]"
        if ((status)); then
            failed+=("$i")
            parts_failed+=("${part_names[i]} (exit $status)")
        else
            cat "$parts_out/$i"
        fi
    done
    for i in "${failed[@]}"; do
        echo "--- ${part_names[i]} failed:"
        cat "$parts_out/$i"
    done
}

# Shows what is left to show and ends the script, as a failure if any part failed.
end_parts() {
    show_parts
    ((${#parts_failed[@]})) || exit 0
    printf 'failed: %s\n' "${parts_failed[@]}" >&2
    exit 1
}
