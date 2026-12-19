#!/usr/bin/env bash
# Prints, as JSON on stdout, the battle sim's digest at every checkpoint of a checkpoints file, with the commit it
# was built from, so that a run on another platform can be compared with this one (compare-sim-digests.ps1).
# Needs jq. One thread suffices: the sim's results do not depend on the thread count (D-K3DMTQMUGWL5MFSR), and the
# comparison checks that on the other side.
#
#     record-sim-digests.sh <bench-battle binary> <checkpoints file>
set -euo pipefail
shopt -s inherit_errexit

exe=$1
checkpoints=$2

jq --compact-output '.runs[]' "$checkpoints" | while read -r run; do
    scenario=$(jq --raw-output '.scenario' <<< "$run")
    ticks=$(jq --raw-output '.ticks' <<< "$run")
    digest=$("$exe" --threads 1 --scenario "$scenario" --ticks "$ticks" | sed -n 's/.*digest \(0x[0-9a-f]*\).*/\1/p')
    if [[ -z $digest ]]; then
        echo "bench-battle printed no digest for $scenario at $ticks ticks" >&2
        exit 1
    fi
    jq --null-input --arg scenario "$scenario" --argjson ticks "$ticks" --arg digest "$digest" \
        '{scenario: $scenario, ticks: $ticks, digest: $digest}'
done | jq --slurp --arg commit "$(git rev-parse HEAD)" '{commit: $commit, runs: .}'
