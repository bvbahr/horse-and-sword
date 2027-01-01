#!/usr/bin/env bash
# Fails on a pomar line of core/, server/ or client/ that writes to standard output or error itself. A console that holds
# such a write holds every thread that prints, and the program's end: lines go through core/lines.pmr. Tests are let be,
# and the usage --help prints, before any battle. Run from the repo root.
set -euo pipefail

# shellcheck disable=SC2016 # the single quotes hold an awk program, which is not for the shell to expand
find core server client -name '*.pmr' -not -name '*_test.pmr' -print0 | sort -z | xargs -0 awk '
# Only a comment on a line of its own is passed over: after code, what looks like one may be the inside of a string.
/^[ \t]*\/\// { next }
(FILENAME == "server/main.pmr" || FILENAME == "client/main.pmr") && /^[ \t]*println\(flags\.usage\(mut allocator\)\)$/ { next }
/(^|[^A-Za-z0-9_])e?print(ln)?\(|(^|[^A-Za-z0-9_])log::|"std\/log"|Writer\.Std(out|err)/ {
    printf "%s:%d: writes to a standard stream: say it with lines::say or lines::say_out\n", FILENAME, FNR
    failed = 1
}
END { exit failed }
'
