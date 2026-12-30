#!/usr/bin/env bash
# Holds toolchain/release.sh to its promise: a build is skipped only while the program there is what it would make. The
# builds are of a small repository made here, by a pomar that copies its source and then does what the case has it do.
# shellcheck disable=SC2016 # the lines given to `meanwhile` expand their own variables
set -euo pipefail
shopt -s inherit_errexit

# Elsewhere every build is a fresh one.
[[ $(uname -s) == Linux ]] || exit 0

# The cases set what they need. A caller's compiler settings would keep every build from being skipped, and its GIT_DIR,
# which git sets for what a rebase or an alias runs, would send the commits made here to the caller's repository. USER
# stays: where clang is a mise shim, it reads the user's mise config, which fails without the variables that it names.
for name in $(compgen -e); do
    [[ $name == @(PATH|HAS_BUILD|USER) ]] || unset "$name"
done

here=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
base=$(mktemp -d "${HAS_BUILD:?run through mise run check:tests}/release-test.XXXXXXXXXXXX")
trap 'rm -rf "$base"' EXIT
export HAS_BUILD=$base/build
# Git goes by nobody's settings here.
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test

mkdir -p "$base"/pomar/{bin,std,rt,vendor} "$base"/checkout/{toolchain,mise-tasks/build,client,docs}
cat > "$base/pomar/bin/pomar" << 'EOF'
#!/usr/bin/env bash
# build <folder> --release -o <program> [<argument>...]
pomar=${0%/bin/pomar}
echo "$*" >> "$pomar/builds"
cp "$2/main.pmr" "$5"
if [[ -f $pomar/meanwhile ]]; then
    mv "$pomar/meanwhile" "$pomar/now"
    . "$pomar/now"
fi
EOF
chmod +x "$base/pomar/bin/pomar"
touch "$base/pomar/builds" "$base/pomar/std/core.pmr"
export PATH=$base/pomar/bin:$PATH

# stand_in <path>: a C compiler or a linker that knows no more than its version.
stand_in() {
    cat > "$1" << 'EOF'
#!/usr/bin/env bash
for argument; do
    [[ $argument != --version ]] || cat "$0.version"
done
EOF
    chmod +x "$1"
    echo 1 > "$1.version"
}
mkdir "$base"/{host,tools}
# The compiler that env.sh names, which a host that builds with another one lacks.
command -v clang > /dev/null || stand_in "$base/host/clang"
export PATH=$PATH:$base/host

cp "$here"/toolchain/{env,passed,release}.sh "$base/checkout/toolchain"
cp "$here/mise-tasks/build/client-release" "$base/checkout/mise-tasks/build"
cd "$base/checkout"
source=client/main.pmr
echo "first" > "$source"
echo "why" > docs/why.md
git init --quiet
commit() {
    git add --all
    git commit --quiet --message "$1"
}
commit "first"
out=$(. toolchain/env.sh && echo "$HAS_OUT")

failed=0
fail() {
    echo "release-test: $*" >&2
    failed=1
}

# meanwhile <line>: what the next build does when it has read the source.
meanwhile() {
    echo "$1" > "$base/pomar/meanwhile"
}

# run <case> <builds expected> [<argument for the task>...]: runs the task, which has to leave the source's program.
run() {
    local before after status=0
    before=$(wc -l < "$base/pomar/builds")
    mise-tasks/build/client-release "${@:3}" > "$base/said" 2>&1 || status=$?
    after=$(wc -l < "$base/pomar/builds")
    ((status == 0)) || fail "$1: exit $status, saying: $(< "$base/said")"
    ((after - before == $2)) || fail "$1: $((after - before)) builds and not $2"
    cmp -s "$source" "$out/client-release" || fail "$1: the program is not this code's"
}
builds() { run "$1" 1 "${@:2}"; }
skips() { run "$1" 0; }

# breaks <case>: runs the task, which has to fail and leave no stamp.
breaks() {
    # In braces, or bash's word on a killed task would go to the test's own output.
    ! { mise-tasks/build/client-release; } > "$base/said" 2>&1 || fail "$1: the task passed"
    [[ ! -e $out/client-release.stamp ]] || fail "$1: a stamp was left"
}

builds "first build"
skips "nothing changed"
[[ $(wc -l < "$base/said") == 1 ]] || fail "a skipped build says: $(< "$base/said")"

echo "edited" > "$source"
builds "edited"
builds "edited, built again"
git checkout --quiet "$source"
builds "edit undone"
skips "edit undone, built again"

echo "other" > client/other.pmr
builds "untracked code"
rm client/other.pmr
builds "untracked code gone"

# What git keeps quiet about builds each time, since a stamp for it could not say what it is.
echo "ignored.pmr" >> .git/info/exclude
echo "other" > client/ignored.pmr
builds "ignored code"
builds "ignored code, built again"
rm client/ignored.pmr
builds "ignored code gone"
for flag in assume-unchanged skip-worktree; do
    git update-index "--$flag" "$source"
    echo "$flag" > "$source"
    builds "edited, and marked $flag"
    builds "edited, and marked $flag, built again"
    git update-index "--no-$flag" "$source"
    git checkout --quiet "$source"
    builds "no longer marked $flag"
done

# As a copy of the source, without its repository, in a folder that another repository ignores.
mv .git "$base/own.git"
echo "/checkout" > "$base/.gitignore"
git -C "$base" init --quiet
git -C "$base" add .gitignore
git -C "$base" commit --quiet --message "around it"
builds "in another repository"
echo "edited" > "$source"
builds "edited in another repository"
rm -rf "$base/.git"
mv "$base/own.git" .git
git checkout --quiet "$source"
builds "in its own repository again"
# Whoever runs a task from a hook, an alias or a rebase hands it GIT_DIR.
git init --quiet "$base/elsewhere"
GIT_DIR=$base/elsewhere/.git skips "started by another repository's git"

echo "because" > docs/why.md
skips "docs edited"
commit "docs"
skips "docs committed"
echo "second" > "$source"
commit "second"
builds "code committed"

builds "extra argument" --unchecked
[[ $(tail -n 1 "$base/pomar/builds") == *" --unchecked" ]] || fail "the argument did not reach pomar"
builds "after an extra argument"

meanwhile 'exit 1'
echo "third" > "$source"
commit "third"
breaks "failed build"
builds "after a failed build"
# A task that will not stamp gives its process to pomar, whose parent is then this test: the signal would end it.
((failed == 0)) || exit 1
for signal in TERM KILL; do
    rm "$out/client-release"
    meanwhile "kill -$signal \$PPID"
    breaks "build ended by $signal"
    builds "after a build ended by $signal"
done

meanwhile 'echo "edited" > client/main.pmr; git checkout --quiet client/main.pmr'
rm "$out/client-release"
builds "edited and undone during the build"
builds "after an edit undone during the build"
rm "$out/client-release"
meanwhile 'git reset --quiet --soft HEAD~1'
builds "another commit checked out during the build"
git reset --quiet --soft ORIG_HEAD
builds "back on the first commit"

# The second build starts and ends within the first, whose older program then replaces its own.
rm "$out/client-release"
meanwhile 'echo "fourth" > client/main.pmr; git commit --quiet -am "fourth"; mise-tasks/build/client-release'
mise-tasks/build/client-release > "$base/said" 2>&1 || fail "two at once: $(< "$base/said")"
[[ $(< "$out/client-release") == "third" ]] || fail "two at once: the first build did not end last"
builds "after two at once"

echo "from elsewhere" > "$out/client-release"
builds "another program in its place"

stand_in "$base/tools/other-cc"
stand_in "$base/tools/ld"
# shellcheck disable=SC2031 # the subshell that asked env.sh for HAS_OUT got its CC, and is not meant
export CC=$base/tools/other-cc
builds "another C compiler"
skips "the same C compiler"
echo 2 > "$CC.version"
builds "a new version of the C compiler"
echo "# exec cc -O1" >> "$CC"
builds "other flags in the C compiler's wrapper"
unset CC
builds "the first C compiler"
export PATH=$base/tools:$PATH
builds "another linker"
skips "the same linker"
echo 2 > "$base/tools/ld.version"
builds "a new version of the linker"

POMAR_NO_FAST_LD=1 builds "a setting of pomar's"
builds "without pomar's setting"
LIBRARY_PATH=$base builds "a setting of the C compiler's"
builds "without the C compiler's setting"

echo "changed" > "$base/pomar/std/core.pmr"
builds "another pomar"
skips "the same pomar"
mv "$base/pomar/std" "$base/std"
ln -s "$base/std" "$base/pomar/std"
skips "the same library, linked"
echo "changed again" > "$base/std/core.pmr"
builds "an edit to the linked library"

shopt -s nullglob
# The build ended by KILL could not clean up after itself.
left=("$out"/client-release.*/)
((${#left[@]} == 1)) || fail "the builds left ${left[*]}"
touch --date "2 days ago" "${left[@]}"
rm "$out/client-release"
builds "with an old folder there"
left=("$out"/client-release.*/)
((${#left[@]} == 0)) || fail "a build let the old ${left[*]} be"
exit "$failed"
