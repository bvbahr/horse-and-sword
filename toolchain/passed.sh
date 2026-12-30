# shellcheck shell=bash disable=SC2154 # env.sh sets here
# Sourced after toolchain/env.sh by what records that the tests passed on a version of the code, by what asks, and by
# toolchain/release.sh, which knows a program by the code it was built from. They must mean the same by "the code", so
# it is said here only. The records lie in HAS_BUILD, which a user's checkouts share: the tests need to pass once for
# each version, wherever it is checked out.

# code_of <commit or tree>: the fingerprint of its code, which is all that git tracks but the records and the docs.
# No test reads those (toolchain/check-copy.sh holds them to it), and they change far more often than the code.
code_of() {
    local listing
    listing=$(git ls-tree --full-tree "$1" | grep -vE $'\t(\\.work|docs)$') || return
    git hash-object --stdin <<< "$listing"
}

# uncommitted <pathspec...>: what is not as HEAD has it. An untracked file counts, or a forgotten `git add` would pass.
uncommitted() {
    git --no-optional-locks status --porcelain --untracked-files=all -- "$@"
}

# uncommitted_code: the same of the code alone. Run from the top of a checkout.
uncommitted_code() {
    uncommitted . ':(exclude).work' ':(exclude)docs'
}

# has_passed <code>
has_passed() {
    [[ -f $HAS_BUILD/passed/$1 ]]
}

# record_pass <code> <commit>
record_pass() {
    local record
    mkdir -p "$HAS_BUILD/passed"
    # Renamed into place, so that nobody finds half a record.
    record=$(mktemp "$HAS_BUILD/passed/.new.XXXXXXXXXXXX")
    echo "commit $2, $(date -u +%Y-%m-%dT%H:%M:%SZ), from $here" > "$record"
    mv "$record" "$HAS_BUILD/passed/$1"
    # Code this old is on GitHub or given up. Another run may be clearing the same ones.
    find "$HAS_BUILD/passed" -type f -mtime +30 -delete 2> /dev/null || true
}
