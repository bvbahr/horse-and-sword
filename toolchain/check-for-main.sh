#!/usr/bin/env bash
# check-for-main.sh <commit> <tip of the remote's main, or zeros>: whether the commit may go to main. Called by every way there,
# `mise run land` and the pre-push hook, so that none of them asks for less. It runs no tests, since whoever pushes
# would wait minutes for them: it looks their result up. Run from the top of a checkout.
set -euo pipefail
shopt -s inherit_errexit
# shellcheck source=toolchain/env.sh
. "$(dirname "${BASH_SOURCE[0]}")/env.sh"
# shellcheck source=toolchain/passed.sh
. "$(dirname "${BASH_SOURCE[0]}")/passed.sh"

code=$(code_of "$1")
# Code that is on main already was let in once and is tested by GitHub, though perhaps never by this host. The tip can be
# a commit that this clone has not fetched.
on_main=$(code_of "$2" 2> /dev/null) || on_main=
if [[ $code != "$on_main" ]] && ! has_passed "$code"; then
    cat >&2 << EOF

REFUSED: the tests have not passed on the code of $(git log -1 --format='%h (%s)' "$1").
Nothing was pushed. To test exactly that commit, whatever this checkout holds, which takes a few minutes, run

    mise run check $1

and when it passes, do again what was refused. If a test fails, main must not get this code: fix it in a commit first.
(Looked for a recorded pass in $HAS_BUILD/passed.)

EOF
    exit 1
fi
if ! "$(dirname "${BASH_SOURCE[0]}")/check-copy.sh" "$1"; then
    cat >&2 << EOF

REFUSED: $(git log -1 --format='%h (%s)' "$1") fails the check above, which read that commit and not the files here.
Nothing was pushed. Fix it in a commit, then do again what was refused.

EOF
    exit 1
fi
