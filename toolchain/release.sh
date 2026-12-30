# shellcheck shell=bash disable=SC2154 # env.sh sets here, HAS_OUT and EXE
# Sourced after toolchain/env.sh by the tasks that build a program as it is played. Whoever wants to play waits for the
# build, so it is skipped when it would only make the program that is there. A stamp beside the program says what that
# was made from. What measures calls pomar itself, so that what it times is always what it has just built.

# shellcheck source=toolchain/passed.sh
. "$here/toolchain/passed.sh"

# made_from: all that goes into a program, but for the command line, which is code too. It fails where that cannot be
# told: with uncommitted code, or where git would not say that there is some, outside Linux, whose tools it asks, and
# with a setting that names files or changes how pomar works.
made_from() {
    # The compiler answers in the language of whoever asks.
    local -x LC_ALL=C
    local uncommitted hidden code name pomar files cc file
    [[ $(uname -s) == Linux ]] || return
    uncommitted=$(uncommitted_code) && [[ -z $uncommitted ]] || return
    # Git keeps quiet about an ignored file, which pomar compiles like any other in the folder. In a copy that has no
    # repository of its own, and lies in one that ignores it, that is every file. Where a name starts with a dot pomar
    # does not look, and there lie agents' worktrees.
    hidden=$(git ls-files --others --ignored --exclude-standard -- '*.pmr' '*.[ch]' | sed '/^\./d; /\/\./d') &&
        [[ -z $hidden ]] || return
    # Nor does git tell of an edit to a file marked assume-unchanged or skip-worktree. Those have another letter here
    # than H.
    hidden=$(git ls-files -v | sed '/^H /d') && [[ -z $hidden ]] || return
    code=$(code_of HEAD) || return
    echo "code $code"

    for name in $(compgen -e); do
        case $name in
            POMAR_* | CPATH | C_INCLUDE_PATH | LIBRARY_PATH | COMPILER_PATH | GCC_EXEC_PREFIX | LD_RUN_PATH) return 1 ;;
        esac
    done

    # Its version would not tell a pomar that somebody is working on, nor an edit to the library that it compiles in.
    pomar=$(realpath "$(command -v pomar)") || return
    pomar=${pomar%/bin/*}
    files=$(find -L "$pomar"/{bin,std,rt,vendor} -type f -printf '%p %s %T@\n' | sort | sha256sum) || return
    echo "pomar $pomar $files"

    # pomar takes the C compiler from CC, which can hold arguments, and the first of these linkers that the host has.
    read -ra cc <<< "${CC:-cc}"
    echo "cc ${cc[*]}"
    # A wrapper script answers with the version of what it calls, whatever flags it adds.
    file=$(command -v "${cc[0]}") && sha256sum "$file" || return
    "${cc[@]}" --version || return
    for name in mold ld.lld ld; do
        if file=$(command -v "$name"); then
            "$file" --version || return
        fi
    done
    for name in libSDL3.so libGL.so libc.so.6; do
        file=$("${cc[@]}" -print-file-name="$name") || return
        # A host for the server alone may lack the client's, and then builds no client.
        [[ ! -f $file ]] || sha256sum "$file" || return
    done
}

# build_release <folder> [<argument for pomar>...]: builds the program of that folder, optimised, in HAS_OUT.
build_release() {
    local name=$1-release from="" start
    local program=$HAS_OUT/$name$EXE stamp=$HAS_OUT/$name.stamp build=(pomar build "$1" --release)
    # Before the look at the code, as the time of a changed file can be some milliseconds behind the clock.
    start=$(date +%s.%N)
    if (($# == 1)); then
        from=$(made_from 2> /dev/null) || from=
    fi
    if [[ -z $from ]]; then
        rm -f "$stamp"
        exec "${build[@]}" -o "$program" "${@:2}"
    fi
    # The stamp names its program by content, so it does not vouch for what a bench, another branch's task or a build
    # that began earlier and ended later has put there.
    if [[ -f $stamp && -f $program && $(< "$stamp") == "$from"$'\n'"$(sha256sum < "$program")" ]]; then
        echo "build: $name was not built again, since nothing that goes into it has changed"
        return
    fi

    rm -f "$stamp"
    # A killed build leaves its folder behind. One a day old has no build any more. Another task may be clearing it too.
    find "$HAS_OUT" -mindepth 1 -maxdepth 1 -type d -name "$name.????????????" -mtime +0 -exec rm -rf {} + 2> /dev/null || true
    # Built in a folder of its own, the program is this run's even when another run builds the same one meanwhile.
    new=$(mktemp -d "$HAS_OUT/$name.XXXXXXXXXXXX")
    trap 'rm -rf "$new"' EXIT
    trap 'exit 1' HUP INT TERM
    "${build[@]}" -o "$new/$name"
    printf '%s\n' "$from" "$(sha256sum < "$new/$name")" > "$new/stamp"
    mv "$new/$name" "$program"
    # pomar may have read a file that somebody changed and then changed back, which only its time still tells.
    if [[ $(made_from 2> /dev/null) == "$from" ]] &&
        [[ -z $(find . -name '.?*' -prune -o -path ./docs -prune -o -newerct "@$start" -print -quit) ]]; then
        mv "$new/stamp" "$stamp"
    fi
}
