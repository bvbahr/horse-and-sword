#!/usr/bin/env bash
# Holds .githooks/pre-commit to its fast-path and fail-closed promises: only regular Markdown files under .work/,
# docs/, or the repo root skip check:static, the staged snapshot is what reuse inspects, and any failure blocks.
set -euo pipefail
shopt -s inherit_errexit

here=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
mkdir -p "${HAS_BUILD:?run through mise run check:static}"
base=$(mktemp -d "$HAS_BUILD/pre-commit-test.XXXXXX")
trap 'rm -rf "$base"' EXIT
mkdir -p "$base/bin" "$base/build" "$base/repos"

# Clear inherited repo-local git env and config overrides so a direct invocation can never touch a caller repo
# or pick up host git defaults (e.g. gpgsign, external diff, rename settings).
isolate_git_env() {
    local local_git_vars_out
    local -a local_git_vars=() cfg_git_vars=()
    local_git_vars_out=$(git rev-parse --local-env-vars)
    if [[ -n $local_git_vars_out ]]; then
        mapfile -t local_git_vars <<< "$local_git_vars_out"
        unset "${local_git_vars[@]}"
    fi
    mapfile -t cfg_git_vars < <(compgen -v GIT_CONFIG_ || true)
    if (( ${#cfg_git_vars[@]} > 0 )); then
        unset "${cfg_git_vars[@]}"
    fi
    unset GIT_EXTERNAL_DIFF GIT_DIFF_OPTS GIT_TEMPLATE_DIR
    export GIT_CONFIG_NOSYSTEM=1
    export GIT_CONFIG_GLOBAL=/dev/null
}
isolate_git_env

failed=0
fail() {
    echo "pre-commit-test: $*" >&2
    failed=1
}

cat > "$base/bin/mise" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == x && ${2:-} == -- && ${3:-} == bash ]]; then
    printf %s "${STUB_BUILD:?}"
    exit 0
fi

# Hook commands run inside the staged snapshot must never inherit repo git env vars.
if [[ -n ${GIT_DIR:-} || -n ${GIT_WORK_TREE:-} || -n ${GIT_INDEX_FILE:-} ]]; then
    echo "git-env-leaked" >> "${STUB_LOG:?}"
    exit 98
fi
if [[ ${MISE_TRUSTED_CONFIG_PATHS:-} != "$PWD" || ${HAS_BUILD:-} != "${STUB_BUILD:?}" ]]; then
    echo "mise-env-mismatch: trusted=${MISE_TRUSTED_CONFIG_PATHS:-} build=${HAS_BUILD:-} pwd=$PWD" >> "${STUB_LOG:?}"
    exit 97
fi

if [[ -n ${STUB_SNAPSHOT_PATH_FILE:-} ]]; then
    printf %s "$PWD" > "$STUB_SNAPSHOT_PATH_FILE"
fi

if [[ -n ${STUB_CAPTURE_DIR:-} ]]; then
    mkdir -p "$STUB_CAPTURE_DIR"
    for rel in ${STUB_CAPTURE_FILES:-}; do
        if [[ -e $PWD/$rel ]]; then
            mkdir -p "$STUB_CAPTURE_DIR/$(dirname "$rel")"
            cp "$PWD/$rel" "$STUB_CAPTURE_DIR/$rel"
        else
            mkdir -p "$STUB_CAPTURE_DIR/$(dirname "$rel")"
            : > "$STUB_CAPTURE_DIR/$rel.ABSENT"
        fi
    done
fi

case "$*" in
    "x -- reuse lint --quiet")
        echo "mise:reuse" >> "${STUB_LOG:?}"
        exit "${STUB_REUSE_EXIT:-0}"
        ;;
    "run check:static")
        echo "mise:static" >> "${STUB_LOG:?}"
        exit "${STUB_STATIC_EXIT:-0}"
        ;;
    *)
        echo "mise:unexpected:$*" >> "${STUB_LOG:?}"
        exit 99
        ;;
esac
EOF

cat > "$base/bin/dp" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

case "$*" in
    "check --staged --hook")
        echo "dp:check" >> "${STUB_LOG:?}"
        exit "${STUB_DP_EXIT:-0}"
        ;;
    "check-msg "*)
        exit 0
        ;;
    *)
        echo "dp:unexpected:$*" >> "${STUB_LOG:?}"
        exit 99
        ;;
esac
EOF

chmod +x "$base/bin/mise" "$base/bin/dp"

export STUB_BUILD="$base/build"
export STUB_LOG="$base/stub.log"
export STUB_ERR="$base/stub.err"
export STUB_SNAPSHOT_PATH_FILE="$base/snapshot.path"
export PATH="$base/bin:$PATH"

init_repo() {
    local dir=$base/repos/$1
    mkdir -p "$dir"
    git -C "$dir" init -q
    git -C "$dir" config user.name "Test"
    git -C "$dir" config user.email "test@example.invalid"
    git -C "$dir" config core.hooksPath "$here/.githooks"
    git -C "$dir" config commit.gpgsign false
    printf %s "$dir"
}

seed_pmr=$'fn main() -> int {\n    // enough lines for rename detection to score 100%\n    return 42\n}'

init_committed_repo() {
    local dir
    dir=$(init_repo "$1")
    mkdir -p "$dir/core" "$dir/docs" "$dir/.work"
    printf 'root v0\n' > "$dir/README.md"
    printf 'guide v0\n' > "$dir/docs/guide.md"
    printf 'only v0\n' > "$dir/docs/only.md"
    printf 'old v0\n' > "$dir/.work/old.md"
    printf '%s\n' "$seed_pmr" > "$dir/core/foo.pmr"
    git -C "$dir" add -A
    git -C "$dir" commit -q --no-verify -m "seed"
    printf %s "$dir"
}

reset_logs() {
    : > "$STUB_LOG"
    : > "$STUB_ERR"
    rm -f "$STUB_SNAPSHOT_PATH_FILE"
}

assert_log() {
    local name=$1 expected=$2 actual
    actual=$(cat "$STUB_LOG")
    if [[ $actual != "$expected" ]]; then
        fail "$name: expected calls [$expected], got [$actual]"
    fi
}

assert_snapshot_cleaned() {
    local name=$1 snap
    if [[ ! -s $STUB_SNAPSHOT_PATH_FILE ]]; then
        fail "$name: snapshot path was never recorded"
        return
    fi
    snap=$(cat "$STUB_SNAPSHOT_PATH_FILE")
    if [[ -e $snap ]]; then
        fail "$name: snapshot $snap was not cleaned up"
    fi
}

assert_fast_stderr() {
    local name=$1 err
    err=$(cat "$STUB_ERR")
    if [[ $err != *"pre-commit: docs/records only"* ]]; then
        fail "$name: expected fast-path notice on stderr, got [$err]"
    fi
}

assert_captured_file() {
    local name=$1 path=$2 expected=$3 actual
    if [[ ! -f $path ]]; then
        fail "$name: captured file $path missing"
        return
    fi
    actual=$(cat "$path")
    if [[ $actual != "$expected" ]]; then
        fail "$name: captured $path expected [$expected], got [$actual]"
    fi
}

fast_log=$'mise:reuse\ndp:check'
static_log=$'mise:static\ndp:check'

# 1. Unborn HEAD (initial commit with only README.md) -> full check:static + dp.
repo=$(init_repo unborn)
printf 'hello\n' > "$repo/README.md"
git -C "$repo" add README.md
reset_logs
(cd "$repo" && "$here/.githooks/pre-commit") 2>"$STUB_ERR"
assert_log "unborn-direct" "$static_log"
assert_snapshot_cleaned "unborn-direct"

reset_logs
git -C "$repo" commit -q -m "initial" 2>"$STUB_ERR"
assert_log "unborn-commit" "$static_log"
assert_snapshot_cleaned "unborn-commit"

# 2. .work/slice/u1/STATE.md add and edit -> fast path (direct + real commit).
repo=$(init_committed_repo work-state)
mkdir -p "$repo/.work/slice/u1"
printf 'state v1\n' > "$repo/.work/slice/u1/STATE.md"
git -C "$repo" add .work/slice/u1/STATE.md
reset_logs
(cd "$repo" && "$here/.githooks/pre-commit") 2>"$STUB_ERR"
assert_log "work-add-direct" "$fast_log"
assert_fast_stderr "work-add-direct"
assert_snapshot_cleaned "work-add-direct"

reset_logs
git -C "$repo" commit -q -m "add work state" 2>"$STUB_ERR"
assert_log "work-add-commit" "$fast_log"
assert_fast_stderr "work-add-commit"

printf 'state v2\n' > "$repo/.work/slice/u1/STATE.md"
git -C "$repo" add .work/slice/u1/STATE.md
reset_logs
git -C "$repo" commit -q -m "edit work state" 2>"$STUB_ERR"
assert_log "work-edit-commit" "$fast_log"

# 3. docs/guide.md, root README.md, and docs filename with spaces -> fast path.
repo=$(init_committed_repo docs-and-root)
mkdir -p "$repo/docs/sub dir"
printf 'guide v1\n' > "$repo/docs/guide.md"
printf 'root v1\n' > "$repo/README.md"
printf 'spaced\n' > "$repo/docs/my notes.md"
printf 'nested spaced\n' > "$repo/docs/sub dir/more notes.md"
git -C "$repo" add docs/guide.md README.md "docs/my notes.md" "docs/sub dir/more notes.md"
reset_logs
git -C "$repo" commit -q -m "docs and root" 2>"$STUB_ERR"
assert_log "docs-root-spaces" "$fast_log"
assert_fast_stderr "docs-root-spaces"

# 4. Deleting a .work/old.md file -> fast path (and deleted file absent from snapshot).
repo=$(init_committed_repo delete-work)
git -C "$repo" rm -q .work/old.md
reset_logs
capture=$base/capture-delete
STUB_CAPTURE_DIR=$capture STUB_CAPTURE_FILES=.work/old.md \
    git -C "$repo" commit -q -m "delete old record" 2>"$STUB_ERR"
assert_log "delete-work" "$fast_log"
[[ ! -e $capture/.work/old.md && -e $capture/.work/old.md.ABSENT ]] || fail "delete-work: deleted file still present in snapshot"

# 5. Mixed .work/slice/u1/STATE.md + core/foo.pmr -> full check:static.
repo=$(init_committed_repo mixed)
mkdir -p "$repo/.work/slice/u1"
printf 'state\n' > "$repo/.work/slice/u1/STATE.md"
printf 'fn main() -> int { return 7 }\n' > "$repo/core/foo.pmr"
git -C "$repo" add .work/slice/u1/STATE.md core/foo.pmr
reset_logs
(cd "$repo" && "$here/.githooks/pre-commit") 2>"$STUB_ERR"
assert_log "mixed-direct" "$static_log"
reset_logs
git -C "$repo" commit -q -m "mixed" 2>"$STUB_ERR"
assert_log "mixed-commit" "$static_log"

# 6. Non-.md inside .work/ and root non-.md (REUSE.toml) -> full check:static.
repo=$(init_committed_repo non-md-in-work)
for rel in .work/script.sh .work/mod.pmr REUSE.toml; do
    printf 'content\n' > "$repo/$rel"
    git -C "$repo" add "$rel"
    reset_logs
    git -C "$repo" commit -q -m "add $rel" 2>"$STUB_ERR"
    assert_log "non-md:$rel" "$static_log"
done

# 7. .md outside allowlist -> full check:static.
repo=$(init_committed_repo md-outside)
for rel in mise-tasks/README.md content/battle/scenarios/README.md core/README.md .githooks/README.md; do
    mkdir -p "$repo/$(dirname "$rel")"
    printf 'readme\n' > "$repo/$rel"
    git -C "$repo" add "$rel"
    reset_logs
    git -C "$repo" commit -q -m "add $rel" 2>"$STUB_ERR"
    assert_log "outside-md:$rel" "$static_log"
done

# 8. Rename core/foo.pmr -> docs/foo.md with diff.renames=true and diff.renames=copies -> full check:static.
for mode in true copies; do
    repo=$(init_committed_repo "rename-$mode")
    git -C "$repo" mv core/foo.pmr docs/foo.md
    # Sanity-check that git would detect this as a rename without --no-renames.
    if [[ $(git -C "$repo" -c "diff.renames=$mode" diff --cached --raw HEAD --) != *$'\t'core/foo.pmr$'\t'docs/foo.md* ]]; then
        fail "rename-$mode: test setup did not trigger git rename detection"
    fi
    reset_logs
    git -C "$repo" -c "diff.renames=$mode" commit -q -m "rename code to md" 2>"$STUB_ERR"
    assert_log "rename-$mode" "$static_log"
done

# 9. Symlink docs/link.md (120000), typechange regular->symlink, executable docs/run.md (100755) -> full check:static.
repo=$(init_committed_repo modes)
ln -s ../core/foo.pmr "$repo/docs/link.md"
git -C "$repo" add docs/link.md
reset_logs
git -C "$repo" commit -q -m "symlink md" 2>"$STUB_ERR"
assert_log "mode-symlink" "$static_log"

ln -sf ../core/foo.pmr "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
reset_logs
git -C "$repo" commit -q -m "typechange regular to symlink" 2>"$STUB_ERR"
assert_log "mode-typechange" "$static_log"

printf '#!/usr/bin/env bash\n' > "$repo/docs/run.md"
chmod +x "$repo/docs/run.md"
git -C "$repo" add docs/run.md
reset_logs
git -C "$repo" commit -q -m "executable md" 2>"$STUB_ERR"
assert_log "mode-executable" "$static_log"

chmod +x "$repo/docs/only.md"
git -C "$repo" add docs/only.md
reset_logs
git -C "$repo" commit -q -m "chmod existing md" 2>"$STUB_ERR"
assert_log "mode-chmod" "$static_log"

head_sha=$(git -C "$repo" rev-parse HEAD)
git -C "$repo" update-index --add --cacheinfo "160000,$head_sha,docs/sub.md"
reset_logs
(cd "$repo" && "$here/.githooks/pre-commit") 2>"$STUB_ERR"
assert_log "mode-submodule" "$static_log"

# 10. Empty commit -> full check:static.
repo=$(init_committed_repo empty-commit)
reset_logs
git -C "$repo" commit -q --allow-empty -m "empty" 2>"$STUB_ERR"
assert_log "empty-commit" "$static_log"

# 11. Partial commits (git commit --only) prove in_index classifies the exact commit tree.
repo=$(init_committed_repo partial-doc)
printf 'staged code\n' > "$repo/core/foo.pmr"
git -C "$repo" add core/foo.pmr
printf 'only doc v1\n' > "$repo/docs/only.md"
reset_logs
capture=$base/capture-partial-doc
STUB_CAPTURE_DIR=$capture STUB_CAPTURE_FILES="docs/only.md core/foo.pmr" \
    git -C "$repo" commit -q --only docs/only.md -m "only doc" 2>"$STUB_ERR"
assert_log "partial-only-doc" "$fast_log"
assert_captured_file "partial-only-doc" "$capture/docs/only.md" "only doc v1"
assert_captured_file "partial-only-doc" "$capture/core/foo.pmr" "$seed_pmr"

repo=$(init_committed_repo partial-code)
printf 'staged doc\n' > "$repo/docs/only.md"
git -C "$repo" add docs/only.md
printf 'only code v1\n' > "$repo/core/foo.pmr"
reset_logs
git -C "$repo" commit -q --only core/foo.pmr -m "only code" 2>"$STUB_ERR"
assert_log "partial-only-code" "$static_log"

# 12. Unstaged dirty code and unstaged doc edits do not affect classification or snapshot content; snapshot cleaned up.
repo=$(init_committed_repo unstaged-isolation)
printf 'staged doc v1\n' > "$repo/docs/only.md"
git -C "$repo" add docs/only.md
printf 'UNSTAGED doc v2\n' > "$repo/docs/only.md"
printf 'UNSTAGED dirty code\n' > "$repo/core/foo.pmr"
reset_logs
capture=$base/capture-unstaged
STUB_CAPTURE_DIR=$capture STUB_CAPTURE_FILES="docs/only.md core/foo.pmr" \
    git -C "$repo" commit -q -m "staged doc only" 2>"$STUB_ERR"
assert_log "unstaged-isolation" "$fast_log"
assert_snapshot_cleaned "unstaged-isolation"
assert_captured_file "unstaged-isolation" "$capture/docs/only.md" "staged doc v1"
assert_captured_file "unstaged-isolation" "$capture/core/foo.pmr" "$seed_pmr"

# 13. Fail-closed propagation: non-zero reuse, dp, or check:static blocks commit and cleans up snapshot.
repo=$(init_committed_repo fail-propagation)
printf 'doc change\n' > "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
head_before=$(git -C "$repo" rev-parse HEAD)

reset_logs
if STUB_REUSE_EXIT=1 git -C "$repo" commit -q -m "reuse fails" 2>"$STUB_ERR"; then
    fail "fail-reuse: commit succeeded despite non-zero reuse exit"
fi
assert_log "fail-reuse" "mise:reuse"
assert_snapshot_cleaned "fail-reuse"
[[ $(git -C "$repo" rev-parse HEAD) == "$head_before" ]] || fail "fail-reuse: HEAD advanced"

reset_logs
if STUB_DP_EXIT=1 git -C "$repo" commit -q -m "dp fails" 2>"$STUB_ERR"; then
    fail "fail-dp: commit succeeded despite non-zero dp exit"
fi
assert_log "fail-dp" "$fast_log"
assert_snapshot_cleaned "fail-dp"
[[ $(git -C "$repo" rev-parse HEAD) == "$head_before" ]] || fail "fail-dp: HEAD advanced"

repo=$(init_committed_repo fail-static)
printf 'fn main() -> int { return 0 }\n' > "$repo/core/foo.pmr"
git -C "$repo" add core/foo.pmr
head_before=$(git -C "$repo" rev-parse HEAD)

reset_logs
if STUB_STATIC_EXIT=1 git -C "$repo" commit -q -m "static fails" 2>"$STUB_ERR"; then
    fail "fail-static: commit succeeded despite non-zero check:static exit"
fi
assert_log "fail-static" "mise:static"
assert_snapshot_cleaned "fail-static"
[[ $(git -C "$repo" rev-parse HEAD) == "$head_before" ]] || fail "fail-static: HEAD advanced"

# 14. External diff drivers (diff.external / GIT_EXTERNAL_DIFF) neither break nor bypass classification.
repo=$(init_committed_repo ext-diff)
printf 'doc ext\n' > "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
reset_logs
GIT_EXTERNAL_DIFF=false git -C "$repo" -c diff.external=false commit -q -m "ext diff doc" 2>"$STUB_ERR"
assert_log "ext-diff-doc" "$fast_log"

printf 'code ext\n' > "$repo/core/foo.pmr"
git -C "$repo" add core/foo.pmr
reset_logs
GIT_EXTERNAL_DIFF=true git -C "$repo" -c diff.external=true commit -q -m "ext diff code" 2>"$STUB_ERR"
assert_log "ext-diff-code" "$static_log"

# 15. git diff non-zero exit, unpaired meta record, or trailing non-NUL data all fail closed.
real_git=$(command -v git)
mkdir -p "$base/git-wrap"
cat > "$base/git-wrap/git" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
if [[ ${1:-} == diff && ${2:-} == --cached && ${3:-} == --raw ]]; then
    case "${FAKE_DIFF_MODE:-}" in
        fail-after-valid)
            printf ':000000 100644 0000000 1111111 A\0docs/ok.md\0'
            exit 2
            ;;
        unpaired-meta)
            printf ':000000 100644 0000000 1111111 A\0'
            exit 0
            ;;
        trailing-garbage)
            printf ':000000 100644 0000000 1111111 A\0docs/ok.md\0junk'
            exit 0
            ;;
    esac
fi
exec "${REAL_GIT:?}" "$@"
EOF
chmod +x "$base/git-wrap/git"

repo=$(init_committed_repo diff-faults)
printf 'doc ok\n' > "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
for fault in fail-after-valid unpaired-meta trailing-garbage; do
    reset_logs
    (cd "$repo" && PATH="$base/git-wrap:$PATH" REAL_GIT=$real_git FAKE_DIFF_MODE=$fault "$here/.githooks/pre-commit") 2>"$STUB_ERR"
    assert_log "diff-fault:$fault" "$static_log"
done

# 16. Merge commit (MERGE_HEAD present) fails closed to full check:static even when only a .md file changed.
repo=$(init_committed_repo merge-fail-closed)
base_branch=$(git -C "$repo" rev-parse --abbrev-ref HEAD)
git -C "$repo" checkout -q -b docs-branch
printf 'branch doc\n' > "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
git -C "$repo" commit -q --no-verify -m "branch doc change"
git -C "$repo" checkout -q "$base_branch"
printf 'main doc\n' > "$repo/docs/only.md"
git -C "$repo" add docs/only.md
git -C "$repo" commit -q --no-verify -m "main doc change"
git -C "$repo" merge -q --no-commit --no-ff docs-branch >/dev/null 2>&1
if ! git -C "$repo" rev-parse --verify -q MERGE_HEAD >/dev/null; then
    fail "merge-docs-only: test setup did not create MERGE_HEAD"
fi
if [[ $(git -C "$repo" diff --cached --name-only HEAD --) != "docs/guide.md" ]]; then
    fail "merge-docs-only: test setup staged unexpected paths"
fi
reset_logs
git -C "$repo" commit -q -m "merge docs branch" 2>"$STUB_ERR"
assert_log "merge-docs-only" "$static_log"
assert_snapshot_cleaned "merge-docs-only"

# Once the merge finishes and MERGE_HEAD is gone, a subsequent docs-only commit uses the fast path again.
printf 'after merge\n' > "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
reset_logs
git -C "$repo" commit -q -m "post-merge doc" 2>"$STUB_ERR"
assert_log "post-merge-doc" "$fast_log"
assert_snapshot_cleaned "post-merge-doc"

# 17. git commit --amend classifies the staged delta against HEAD.
repo=$(init_committed_repo amend)
printf 'fn main() -> int { return 9 }\n' > "$repo/core/foo.pmr"
git -C "$repo" add core/foo.pmr
git -C "$repo" commit -q --no-verify -m "base code commit"

printf 'amend doc\n' > "$repo/docs/guide.md"
git -C "$repo" add docs/guide.md
reset_logs
git -C "$repo" commit -q --amend --no-edit 2>"$STUB_ERR"
assert_log "amend-docs-delta" "$fast_log"
assert_fast_stderr "amend-docs-delta"
assert_snapshot_cleaned "amend-docs-delta"

printf 'fn main() -> int { return 10 }\n' > "$repo/core/foo.pmr"
git -C "$repo" add core/foo.pmr
reset_logs
git -C "$repo" commit -q --amend --no-edit 2>"$STUB_ERR"
assert_log "amend-code-delta" "$static_log"
assert_snapshot_cleaned "amend-code-delta"

reset_logs
git -C "$repo" commit -q --amend -m "reword only" 2>"$STUB_ERR"
assert_log "amend-empty-delta" "$static_log"
assert_snapshot_cleaned "amend-empty-delta"

# 18. Linked git worktree: docs-only fast path, code full static, and MERGE_HEAD fail-closed.
repo=$(init_committed_repo wt-main)
main_branch=$(git -C "$repo" rev-parse --abbrev-ref HEAD)
wt=$base/repos/wt-linked
git -C "$repo" worktree add -q -b wt-branch "$wt"
[[ -f $wt/.git ]] || fail "worktree-setup: expected linked worktree .git file"

printf 'wt doc\n' > "$wt/docs/guide.md"
git -C "$wt" add docs/guide.md
reset_logs
git -C "$wt" commit -q -m "wt docs" 2>"$STUB_ERR"
assert_log "worktree-docs" "$fast_log"
assert_fast_stderr "worktree-docs"
assert_snapshot_cleaned "worktree-docs"

printf 'fn main() -> int { return 11 }\n' > "$wt/core/foo.pmr"
git -C "$wt" add core/foo.pmr
reset_logs
git -C "$wt" commit -q -m "wt code" 2>"$STUB_ERR"
assert_log "worktree-code" "$static_log"
assert_snapshot_cleaned "worktree-code"

printf 'main only doc\n' > "$repo/docs/only.md"
git -C "$repo" add docs/only.md
git -C "$repo" commit -q --no-verify -m "main doc for wt merge"
git -C "$wt" merge -q --no-commit --no-ff "$main_branch" >/dev/null 2>&1
if ! git -C "$wt" rev-parse --verify -q MERGE_HEAD >/dev/null; then
    fail "worktree-merge: test setup did not create MERGE_HEAD"
fi
if [[ $(git -C "$wt" diff --cached --name-only HEAD --) != "docs/only.md" ]]; then
    fail "worktree-merge: test setup staged unexpected paths"
fi
reset_logs
git -C "$wt" commit -q -m "wt merge docs" 2>"$STUB_ERR"
assert_log "worktree-merge" "$static_log"
assert_snapshot_cleaned "worktree-merge"

# 19. Unusual filenames (leading dash, glob/bracket metacharacters) are handled without option/glob breakage.
repo=$(init_committed_repo unusual-names)
printf 'dash\n' > "$repo/docs/-weird.md"
printf 'glob\n' > "$repo/docs/a [b]*?.md"
printf 'root dash\n' > "$repo/-README.md"
git -C "$repo" add -- docs/-weird.md 'docs/a [b]*?.md' ./-README.md
reset_logs
git -C "$repo" commit -q -m "unusual md names" 2>"$STUB_ERR"
assert_log "unusual-md" "$fast_log"
assert_fast_stderr "unusual-md"
assert_snapshot_cleaned "unusual-md"

printf '#!/usr/bin/env bash\n' > "$repo/docs/-weird.sh"
git -C "$repo" add -- docs/-weird.sh
reset_logs
git -C "$repo" commit -q -m "unusual non-md name" 2>"$STUB_ERR"
assert_log "unusual-non-md" "$static_log"
assert_snapshot_cleaned "unusual-non-md"

# 20. Inherited repo-local git env and config overrides never touch a caller repo or affect disposable fixtures.
caller=$(init_committed_repo caller-isolation)
caller_head=$(git -C "$caller" rev-parse HEAD)
caller_tree=$(git -C "$caller" write-tree)
reset_logs
if ! (
    export GIT_DIR="$caller/.git"
    export GIT_WORK_TREE="$caller"
    export GIT_INDEX_FILE="$caller/.git/index"
    export GIT_CONFIG_PARAMETERS="'core.hooksPath=/nonexistent' 'diff.renames=true'"
    export GIT_CONFIG_COUNT=1
    export GIT_CONFIG_KEY_0=commit.gpgsign
    export GIT_CONFIG_VALUE_0=true
    export GIT_EXTERNAL_DIFF=false
    isolate_git_env
    if [[ -n ${GIT_DIR:-} || -n ${GIT_WORK_TREE:-} || -n ${GIT_INDEX_FILE:-} \
        || -n ${GIT_CONFIG_PARAMETERS:-} || -n ${GIT_CONFIG_COUNT:-} \
        || -n ${GIT_CONFIG_KEY_0:-} || -n ${GIT_CONFIG_VALUE_0:-} \
        || -n ${GIT_EXTERNAL_DIFF:-} ]]; then
        echo "pre-commit-test: caller-isolation: git env survived isolate_git_env" >&2
        exit 1
    fi
    isolated=$(init_committed_repo isolated-under-poison)
    printf 'isolated doc\n' > "$isolated/docs/guide.md"
    git -C "$isolated" add docs/guide.md
    git -C "$isolated" commit -q -m "isolated doc commit" 2>"$STUB_ERR"
); then
    fail "caller-isolation: poisoned git env broke disposable repo"
fi
assert_log "caller-isolation" "$fast_log"
assert_snapshot_cleaned "caller-isolation"
[[ $(git -C "$caller" rev-parse HEAD) == "$caller_head" ]] || fail "caller-isolation: caller HEAD changed"
[[ $(git -C "$caller" write-tree) == "$caller_tree" ]] || fail "caller-isolation: caller index changed"
[[ -z $(git -C "$caller" status --porcelain) ]] || fail "caller-isolation: caller working tree dirtied"

exit "$failed"
