#!/usr/bin/env bash
# check-copy.sh [<commit> [tests]]: runs the quick checks and the records check on a copy of what is staged, or of a
# commit. With `tests` it runs the tests there too, unless they have passed on the same code, and records the pass. In
# a checkout, whatever is not part of what is checked could hide a fault or be one: an edit, often another agent's, made
# while the checks run, a file that git ignores, a tool that mise.local.toml pins. Run from the top of a checkout.
set -euo pipefail
shopt -s inherit_errexit
# For `git commit <file>` or `-a`, what is staged is in an index that git names to the hook, and env.sh drops the name.
staged_index=${GIT_INDEX_FILE:-}
# shellcheck source=toolchain/env.sh
. "$(dirname "${BASH_SOURCE[0]}")/env.sh"
# shellcheck source=toolchain/passed.sh
. "$(dirname "${BASH_SOURCE[0]}")/passed.sh"
# shellcheck source=toolchain/turn.sh
. "$(dirname "${BASH_SOURCE[0]}")/turn.sh"

# Each run has a folder of its own, since several agents work from one checkout at once.
copies=$HAS_BUILD/copies
mkdir -p "$copies"
# A killed run leaves its folder behind. One a day old has no run any more; that others remove it too is no failure.
find "$copies" -mindepth 1 -maxdepth 1 -mtime +0 -exec rm -rf {} + 2> /dev/null || true
run=$(mktemp -d "$copies/XXXXXXXXXXXX")
trap 'rm -rf "$run"' EXIT
# Trapped, a signal waits for the check that is running, which would else go on in a folder that is gone.
trap 'exit 1' HUP INT TERM

if (($#)); then
    code=$(code_of "$1")
    name=$(git log -1 --format='%h (%s)' "$1")
    export GIT_INDEX_FILE=$run/index
    git read-tree "$1"
elif [[ -n $staged_index ]]; then
    export GIT_INDEX_FILE=$staged_index
fi
git checkout-index --all --prefix="$run/tree/"
unset GIT_INDEX_FILE
cd "$run/tree"
# The copy is in no repository: one around the build folder must not pass for its own.
export GIT_CEILING_DIRECTORIES=$run

# mise and toolchain/env.sh each keep something for every path they run in, and this path never comes back, so both
# are pointed into the run's folder. HAS_BUILD is set inside mise, where the user config can no longer replace it.
in_copy() {
    MISE_STATE_DIR=$run/mise MISE_TRUSTED_CONFIG_PATHS=$run/tree \
        mise x -- env HAS_BUILD="$run/build" "$@"
}
check() {
    in_copy "mise-tasks/check/$1"
}

check quick
# `dp check --staged` would judge the records in the checkout, where other agents' unfinished ones lie.
dp check --root .work
[[ ${2:-} == tests ]] || exit 0

if ! has_passed "$code"; then
    take_turn
    # The run waited for may have had the same code.
    if ! has_passed "$code"; then
        # A pass is recorded for the code without these (toolchain/passed.sh), so a test that reads them has to fail.
        rm -rf .work docs
        # The copy's own env.sh is to name the compiler, as it will for whoever builds this code, unless the host did.
        [[ ${CC:-} != "$default_cc" ]] || unset CC
        check tests 9>&-
        # Asked of mise, whose user config may set a CC that is not in this script's environment.
        # shellcheck disable=SC2016 # the inner shell expands it
        host_cc=$(in_copy bash -c 'printf %s "${CC:-}"')
        if [[ -n $host_cc ]]; then
            echo "check: $name passed when built with CC=$host_cc. That is no pass for main, where the default compiler builds"
            exit 0
        fi
        record_pass "$code" "$1"
        echo "check: $name passed, and may go to main"
        exit 0
    fi
fi
echo "check: $name is sound, and may go to main. The tests were not run, since they passed on the same code:"
cat "$HAS_BUILD/passed/$code"
