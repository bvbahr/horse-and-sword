# shellcheck shell=bash disable=SC2034 # the variables are used by the scripts that source this
# Sourced by the tasks (mise-tasks/), the dev scripts and what the hooks run: where a checkout's build output goes, and
# the C compiler that makes it.
#
# Every build and cache goes under HAS_BUILD, which the host sets in its user mise config (~/.config/mise/config.toml)
# and CI in its workflow; the repo names no host path, so there is no default. Checkouts share HAS_BUILD, so each keeps
# its output in a folder of its own, HAS_OUT, keyed by the checkout's path: one checkout's build never replaces what
# another is running. HAS_OUT is worked out here every time, never taken from the environment, so a worktree nested in
# another checkout, or a task started by another checkout's, never writes into that checkout's folder.

here=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)

# Whoever sources this means the checkout it lies in. Git tells what it runs, as a hook, an alias or a rebase's --exec,
# to work in the caller's repository instead, wherever that goes on to, and a commit made for a test would land there.
# shellcheck disable=SC2046 # one name a line, and none where there is no git
unset $(git rev-parse --local-env-vars 2> /dev/null)

if [[ -z ${HAS_BUILD:-} ]]; then
    echo "HAS_BUILD is not set: set it in your user mise config, ~/.config/mise/config.toml:" >&2
    echo "  [env]" >&2
    echo "  HAS_BUILD = \"/a/folder/for/horse-and-sword/builds\"" >&2
    # Only scripts source this, so the script that did ends here.
    exit 1
fi

# checkout_key <path>: the name of a checkout's folder in HAS_BUILD, the first 12 hex digits of the SHA-256 of its
# path. It is what mise's `config_root | hash(len=12)` made before the tasks moved here, so the folders built then
# are still found (toolchain/env-test.sh holds the two together).
# macOS has shasum where Linux and Git Bash have sha256sum.
checkout_key() {
    if command -v sha256sum > /dev/null; then
        printf %s "$1" | sha256sum | cut -c1-12
    else
        printf %s "$1" | shasum -a 256 | cut -c1-12
    fi
}

HAS_OUT=$HAS_BUILD/$(checkout_key "$here")
# pomar keeps its compiled C objects under XDG_CACHE_HOME; on Windows it uses %LOCALAPPDATA%, which a CI runner
# discards with the rest. Set for the tasks only: mise's own tool installs (uv) keep the user's caches.
XDG_CACHE_HOME=$HAS_OUT/cache
export HAS_BUILD HAS_OUT XDG_CACHE_HOME
# pomar writes its output beside the -o path and does not make the folder; on Linux the cache under it happened to
# make it first, on Windows (where pomar keeps no cache there) nothing did.
mkdir -p "$HAS_OUT"

EXE=
# What CC is unless the host says otherwise. Without one pomar takes the host's cc.
default_cc=
case $(uname -s) in
    # Windows executables are named with an extension; the tasks run under Git Bash there.
    MINGW* | MSYS* | CYGWIN*) EXE=.exe ;;
    # The host's cc is gcc on most of Linux and clang on macOS. Two compilers make two programs, and hosts are to play
    # and measure the same one, so Linux is told clang, whose frames and battle ticks are the shorter.
    # -fno-strict-aliasing: pomar numbers its structs anew in each C file, and a release build is optimised across the
    # files. clang then takes one struct for two, and misses what is written to it through another pointer
    # (toolchain/aliasing_test.pmr).
    # -fno-strict-float-cast-overflow: pomar promises some number for the #cast of a float that no integer can hold, and
    # C promises nothing (toolchain/float_cast_test.pmr).
    # --as-needed: pomar links libGL, though SDL is what opens it, and only once the game asks for a window. Debian's
    # gcc leaves out a library that nothing calls; clang has to be told, or the client would not start without libGL.
    # -mbranches-within-32B-boundaries: Intel's Skylake family, which both gate hosts are of, keeps a jump that crosses
    # or ends on a 32-byte line out of its cache of decoded instructions, so a battle's tick is up to a tenth dearer or
    # not by where the linker put a hot loop. The flag is x86's, and clang refuses it for another processor.
    Linux)
        default_cc="clang -fno-strict-aliasing -fno-strict-float-cast-overflow -Wl,--as-needed"
        [[ $(uname -m) != x86_64 ]] || default_cc+=" -mbranches-within-32B-boundaries"
        if [[ -z ${CC:-} ]]; then
            CC=$default_cc
            # No reason to stop: a commit of docs needs no compiler, and pomar stops where it does, never taking another.
            command -v clang > /dev/null ||
                echo "clang is not installed, and the game is built with it: sudo apt-get install clang, or set CC" >&2
        fi
        export CC
        ;;
    # Its cc is a clang, and pomar has it optimise across the files too. Apple's linker has no --as-needed.
    Darwin)
        default_cc="cc -fno-strict-aliasing -fno-strict-float-cast-overflow"
        export CC=${CC:-$default_cc}
        ;;
esac
