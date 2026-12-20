#!/usr/bin/env bash
# Fails on a pomar line that starts with - or & and is not an argument of a call split over lines. pomar 0.1.2
# reads such a line as a statement of its own, so `let x = a` over `- b` silently drops `- b` even under
# --deny-warnings (L-QOMVWHCSGFUU5BKG). Run from the repo root; it reads every .pmr file there.
#
# A line passes when the code line before it ends in `(` or `,`. Comment-only and blank lines are skipped when
# looking for that line, a trailing `//` comment is cut off at its first `//` (also one inside a string), and
# lines inside a `"""` raw string are text. A `"""` inside a comment would confuse the raw string tracking.
set -euo pipefail

# shellcheck disable=SC2016 # the single quotes hold an awk program, which is not for the shell to expand
find . -name '*.pmr' -not -path './.git/*' -not -path './.claude/*' -print0 | sort -z | xargs -0 awk '
FNR == 1 { prev = ""; raw = 0 }
{
    inside_raw = raw
    rest = $0
    while ((at = index(rest, "\"\"\"")) > 0) {
        raw = !raw
        rest = substr(rest, at + 3)
    }
    if (inside_raw) next

    code = $0
    sub(/\/\/.*/, "", code)
    gsub(/^[ \t]+|[ \t]+$/, "", code)
    if (code == "") next

    if (code ~ /^[-&]/ && prev !~ /[(,]$/) {
        printf "%s:%d: a line starting with %s continues the line before and pomar reads it as a statement of its own: break after the operator instead\n", FILENAME, FNR, substr(code, 1, 1)
        failed = 1
    }
    prev = code
}
END { exit failed }
'
