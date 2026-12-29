# shellcheck shell=bash
# Sourced by what records that the tests passed on a version of the code and by what asks. They must mean the same by
# "the code", so it is said here only. The records lie in HAS_BUILD, which a user's checkouts share: the tests need to
# pass once for each version, wherever it is checked out.

# code_of <commit or tree>: the fingerprint of its code, which is all that git tracks but the records and the docs.
# No test reads those (toolchain/check-copy.sh holds them to it), and they change far more often than the code.
code_of() {
    local listing
    listing=$(git ls-tree --full-tree "$1" | grep -vE $'\t(\\.work|docs)$') || return
    git hash-object --stdin <<< "$listing"
}

# uncommitted_code: the code files here that are not as HEAD has them. A test run speaks for a commit only if there are
# none; an untracked file counts, since a forgotten `git add` would else pass.
uncommitted_code() {
    git --no-optional-locks status --porcelain --untracked-files=all -- \
        ':(top)' ':(top,exclude).work' ':(top,exclude)docs'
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
    echo "commit $2, $(date -u +%Y-%m-%dT%H:%M:%SZ), from $PWD" > "$record"
    mv "$record" "$HAS_BUILD/passed/$1"
    # Code this old is on GitHub or given up. Another run may be clearing the same ones.
    find "$HAS_BUILD/passed" -type f -mtime +30 -delete 2> /dev/null || true
}
