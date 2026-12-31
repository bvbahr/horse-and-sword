#!/usr/bin/env bash
# Holds toolchain/env.sh to its promises: a checkout's folder keeps the name mise gave it before the tasks moved out of
# mise.toml, HAS_OUT is never taken from the environment, a run without HAS_BUILD stops and says what to set, and Linux
# builds with clang unless CC says otherwise, also where clang is missing, which is said once and stops nothing here.
# Only an x86-64 host is told the flag that another processor's clang refuses.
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
    # A host with everything env.sh calls, and another compiler, but no clang; and one with a clang too.
    mkdir "$base"/{bin,clang}
    for tool in bash cut dirname env mkdir sed sha256sum uname; do
        ln -s "$(command -v "$tool")" "$base/bin/$tool"
    done
    ln -s env "$base/bin/cc"
    ln -s "$base/bin/env" "$base/clang/clang"
    without=PATH=$base/bin
    with=PATH=$base/clang:$base/bin

    # compiler [<setting for env>...]: all that env.sh says, and then the CC that a program started by a task sees
    compiler() {
        env "$@" HAS_BUILD="$base" bash -c '. "$1/toolchain/env.sh"; env | sed -n "s/^CC=//p"' _ "$here" 2>&1
    }
    default=$(HAS_BUILD=$base bash -c '. "$1/toolchain/env.sh"; printf %s "$default_cc"' _ "$here" 2> /dev/null)
    [[ $default == "clang "* ]] || fail "the default compiler is $default"
    got=$(compiler -u CC "$with") && [[ $got == "$default" ]] || fail "without CC, a build is told: $got"
    got=$(compiler CC= "$with") && [[ $got == "$default" ]] || fail "with an empty CC, a build is told: $got"
    got=$(compiler CC="gcc -g" "$without") && [[ $got == "gcc -g" ]] || fail "with CC set to gcc -g, a build is told: $got"
    got=$(compiler -u CC "$without") && [[ $got == *"install clang"*$'\n'"$default" ]] ||
        fail "a host without clang is told: $got"
    # What a task starts sources env.sh again.
    got=$(compiler CC="$default" "$without") && [[ $got == "$default" ]] || fail "the missing clang is told again: $got"

    # The flag against the 32-byte lines is x86's. A uname that says what MACHINE does stands for another processor.
    mkdir "$base/machine"
    printf '#!%s\nif [[ $1 == -s ]]; then echo Linux; else echo "$MACHINE"; fi\n' "$base/bin/bash" > "$base/machine/uname"
    chmod +x "$base/machine/uname"
    machine=PATH=$base/machine:$base/clang:$base/bin
    flag=-mbranches-within-32B-boundaries
    got=$(compiler -u CC MACHINE=x86_64 "$machine") && [[ $got == "clang "*" $flag" ]] || fail "an x86-64 host is told: $got"
    got=$(compiler -u CC MACHINE=aarch64 "$machine") && [[ $got == "clang "* && $got != *"$flag"* ]] ||
        fail "a host of another processor is told: $got"
fi
exit "$failed"
