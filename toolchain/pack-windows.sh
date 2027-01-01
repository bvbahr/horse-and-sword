# shellcheck shell=bash disable=SC2034,SC2154 # the variables are shared with mise-tasks/pack and toolchain/sdl.sh
# What mise-tasks/pack does its own way on Windows, run from Git Bash with MSVC's environment.

python=python

# SDL is packed as its own project builds it for MSVC, and linked from the same package. Leaves the source, for its
# notices, in $sdl_src.
prepare_sdl() {
    local package archive
    package=$(sdl_windows)
    sdl_library=SDL3.dll
    sdl_file=$package/lib/x64/$sdl_library
    sdl_lib_dir=$package/lib/x64
    archive=$(sdl_fetch "SDL3-$sdl_version.tar.gz" "$sdl_source_sha256")
    sdl_src=$HAS_OUT/sdl/source
    rm -rf "$sdl_src"
    mkdir -p "$sdl_src"
    tar --force-local -xzf "$archive" -C "$sdl_src" --strip-components=1
}

# First on LIB, so no other SDL3.lib a host has there is linked.
prepare_link() {
    LIB="$(cygpath -w "$sdl_lib_dir")${LIB:+;$LIB}"
    export LIB
}

# pomar gives the linker no say, so the game's manifest (toolchain/game.manifest) goes into the packed program here,
# beside whatever the linker put in. The server gets none, as its window is what its host looks at.
add_manifest() {
    local mt game back had=()
    # Git Bash may have an mt of its own, for tapes, ahead of the Windows SDK's
    mt=$(type -ap mt.exe | grep -Ev '^/(usr|mingw64)/' | head -n 1 || true)
    [[ -n $mt ]] || fail "no mt.exe of the Windows SDK is on PATH"
    game="$(cygpath -w "$folder/horse-and-sword.exe");#1"
    back=$out/build/game.manifest
    # the arguments hold Windows' own paths, which Git Bash is not to make anything else of
    local -x MSYS_NO_PATHCONV=1
    # the program may have none: the linker is told by default to write its own beside it, which is not packed
    if "$mt" -nologo "-inputresource:$game" "-out:$(cygpath -w "$back")" > /dev/null 2>&1; then
        had=("-inputresource:$game")
        echo "pack: the linker had put a manifest in the game, which stays"
    fi
    "$mt" -nologo "${had[@]}" -manifest 'toolchain\game.manifest' "-outputresource:$game" ||
        fail "mt.exe put no manifest in the game"
    rm -f "$back"
    "$mt" -nologo "-inputresource:$game" "-out:$(cygpath -w "$back")" || fail "no manifest can be read back from the game"
    for word in consoleAllocationPolicy asInvoker; do
        grep -q "$word" "$back" || fail "the game's manifest says no $word: $(cat "$back")"
    done
}

# Every DLL a shipped file imports has to be one Windows 10 brings, or SDL3.dll: a runner has Visual C++'s runtime,
# which a player's machine may not, so what runs here says nothing about it.
check_programs() {
    local file imports others
    for file in horse-and-sword.exe horse-and-sword-server.exe "$sdl_library"; do
        imports=$(dumpbin -nologo -dependents "$(cygpath -w "$folder/$file")" | tr -d '\r' |
            sed -n 's/^ *\([^ ]*\.[Dd][Ll][Ll]\)$/\1/p' | tr '[:upper:]' '[:lower:]' | sort -u)
        # a listing that names not even the kernel was not read
        grep -qx 'kernel32\.dll' <<< "$imports" || fail "dumpbin lists no imports of $file"
        echo "pack: $file imports ${imports//$'\n'/ }"
        others=$(grep -Evx '(sdl3|advapi32|bcrypt|gdi32|imm32|kernel32|ole32|oleaut32|setupapi|shell32|user32|version|winmm|ws2_32)\.dll' <<< "$imports" || true)
        [[ -z $others ]] || fail "$file imports what a player's Windows may not have: ${others//$'\n'/ }"
    done
}

# The parts of this SDL with licences of their own, beside the ones both systems' have. SDL takes its mathematics from
# Microsoft's runtime here and compiles only this file of its own.
system_notices() {
    notice "$sdl_src/src/libm/s_modf.c" "Sun Microsystems" > "$folder/licences/SDL3-libm.txt"
}

fill_readme() {
    :
}
