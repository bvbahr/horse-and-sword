#!/usr/bin/env bash
# Holds toolchain/env.sh to its promises: a checkout's folder keeps the name mise gave it before the tasks moved out of
# mise.toml, HAS_OUT is never taken from the environment, a run without HAS_BUILD stops and says what to set, and Linux
# builds with clang unless CC says otherwise, never with whatever else a host without clang has.
# shellcheck disable=SC2016 # the scripts given to bash -c expand their own variables
set -euo pipefail
shopt -s inherit_errexit

here=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
failed=0
# env.sh makes the folder it names, so the HAS_BUILD given to it is one under the real one (check:tests has it). Every
# checkout shares the real one, so each run has a folder of its own there.
base=$(mktemp -d "${HAS_BUILD:?run through mise run check:tests}/env-test.XXXXXXXXXXXX")
trap 'rm -rf "$base"' EXIT
fail() {
    echo "env-test: $*" >&2
    failed=1
}

# What mise 2026.12.2's `config_root | hash(len=12)` made for this path, read off a build folder made then.
expected=c33f02e0f065
got=$(HAS_BUILD=$base bash -c '. "$1/toolchain/env.sh"; checkout_key /home/agent2/devel/horse-and-sword' _ "$here")
[[ $got == "$expected" ]] || fail "checkout_key gives $got, mise gave $expected"

got=$(HAS_BUILD=$base HAS_OUT=/elsewhere bash -c '. "$1/toolchain/env.sh"; printf %s "$HAS_OUT"' _ "$here")
want=$base/$(printf %s "$here" | sha256sum | cut -c1-12)
[[ $got == "$want" ]] || fail "HAS_OUT is $got, not $want: an inherited HAS_OUT was kept"

if message=$(env -u HAS_BUILD bash -c '. "$1/toolchain/env.sh"' _ "$here" 2>&1); then
    fail "a run without HAS_BUILD went on"
elif [[ $message != *"HAS_BUILD is not set"* ]]; then
    fail "a run without HAS_BUILD said: $message"
fi

[[ -d $want ]] || fail "env.sh did not make $want"

if [[ $(uname -s) == Linux ]]; then
    # compiler [<setting for env>...]: the CC that a program started by a task sees
    compiler() {
        env "$@" HAS_BUILD="$base" bash -c '. "$1/toolchain/env.sh"; env | sed -n "s/^CC=//p"' _ "$here" 2>&1
    }
    got=$(compiler -u CC) && [[ $got == clang ]] || fail "without CC, a build is told: $got"
    got=$(compiler CC="gcc -g") && [[ $got == "gcc -g" ]] || fail "with CC set to gcc -g, a build is told: $got"

    # A host with everything env.sh calls, and another compiler, but no clang.
    mkdir "$base/bin"
    for tool in bash cut dirname env mkdir sed sha256sum uname; do
        ln -s "$(command -v "$tool")" "$base/bin/$tool"
    done
    ln -s "$base/bin/env" "$base/bin/cc"
    if got=$(compiler -u CC PATH="$base/bin"); then
        fail "a host without clang went on, with: $got"
    elif [[ $got != *"install clang"* ]]; then
        fail "a host without clang said: $got"
    fi
fi
exit "$failed"
