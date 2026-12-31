#!/usr/bin/env bash
# compiler-test.sh [<flag for pomar test>...]: holds the C compiler to what pomar promises of a program, and each flag
# that toolchain/env.sh gives clang for that to its test. Where a function lands among the C files decides whether the
# compiler is put to the test at all, so a new pomar or clang could leave a test that passes whatever the flags are.
set -euo pipefail
shopt -s inherit_errexit
# shellcheck source=toolchain/env.sh
. "$(dirname "${BASH_SOURCE[0]}")/env.sh"
cd "$here"

# Each file by itself: a test more beside it would move the functions. Sixteen C files are more than either has use for.
run() {
    pomar test "$1" --release -j 16 --deny-warnings "${@:2}"
}

run toolchain/aliasing_test.pmr "$@"
run toolchain/float_cast_test.pmr "$@"

# Tried on Linux only. Another compiler, or another machine's, may well do right without the flags.
[[ $(uname -s) == Linux && $CC == "$default_cc" ]] || exit 0

# needs <flag> <test>
needs() {
    local without=${default_cc/" $1"/} said
    if [[ $without == "$default_cc" ]]; then
        echo "FAIL: toolchain/env.sh does not give clang $1" >&2
        exit 1
    fi
    if said=$(CC=$without run "$2" 2>&1); then
        echo "FAIL: $2 passes without $1 too, so it no longer shows that the flag is needed" >&2
        exit 1
    elif [[ $said != *"0 passed, 1 failed"* ]]; then
        printf 'FAIL: without %s, %s does not get as far as failing:\n%s\n' "$1" "$2" "$said" >&2
        exit 1
    fi
    echo "ok: without $1, $2 fails"
}
needs -fno-strict-aliasing toolchain/aliasing_test.pmr
needs -fno-strict-float-cast-overflow toolchain/float_cast_test.pmr
