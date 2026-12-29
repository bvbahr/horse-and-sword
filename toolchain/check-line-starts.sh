#!/usr/bin/env bash
# Fails on a pomar line that starts with - or & right after a line that ends a statement. pomar reads such a line as
# a statement of its own, and refuses it when that drops a value (L-QOMVWHCSGFUU5BKG). One still passes, even under
# --deny-warnings: the last line of a block used as a value, after a `set x = f(a)` or a `let _ = f(a)`, where `- b`
# silently gives -b. Run from the repo root; it reads every .pmr file there.
#
# The lexer ends a statement at a newline unless the token before it expects more (lex.c, continues()): a comma,
# opening bracket, `=`, `.`, `:`, `;`, any binary operator, or then, else, in, as, orelse, and, or. A line after
# such a token passes. Comments, strings and raw strings are blanked first, so the line before is judged by its
# code alone, taken from the closing line of a raw string. Nested strings inside a `${}` interpolation are not
# told apart, so a `,` or `//` in one at the end of a line can hide a bad line after it; a byte literal holding a
# quote (c'"') is read as opening a string. Not covered: the lexer also skips newlines inside ( and [, which this check does not track, so an
# operand split over lines inside parentheses is refused although pomar accepts it.
set -euo pipefail

# shellcheck disable=SC2016 # the single quotes hold an awk program, which is not for the shell to expand
find . -name '*.pmr' -not -path './.git/*' -not -path './.claude/*' -print0 | sort -z | xargs -0 awk '
# The code of one line: strings become "", a raw string is "" where it closes, a // comment is cut off.
function code_of(line,    out, i, c) {
    out = ""
    i = 1
    while (i <= length(line)) {
        c = substr(line, i, 1)
        if (raw) {
            if (substr(line, i, 3) == "\"\"\"") { raw = 0; out = out "\"\""; i += 3 } else i++
        } else if (substr(line, i, 3) == "\"\"\"") {
            raw = 1; i += 3
        } else if (c == "\"") {
            i++
            while (i <= length(line) && substr(line, i, 1) != "\"") i += substr(line, i, 1) == "\\" ? 2 : 1
            out = out "\"\""; i++
        } else if (substr(line, i, 2) == "//") {
            break
        } else { out = out c; i++ }
    }
    return out
}
FNR == 1 { prev = ""; raw = 0 }
{
    inside_raw = raw
    code = code_of($0)
    gsub(/^[ \t]+|[ \t\r]+$/, "", code)
    if (code == "") next

    if (!inside_raw && code ~ /^[-&]/ && prev !~ /([,(\[{=.:;+*\/%<>&|^-]|(^|[^A-Za-z0-9_])(then|else|in|as|orelse|and|or))$/) {
        printf "%s:%d: a line starting with %s after a line that ends a statement is a statement of its own to pomar: break after the operator instead\n", FILENAME, FNR, substr(code, 1, 1)
        failed = 1
    }
    prev = code
}
END { exit failed }
'
