#!/usr/bin/env bash
# Makes the draft release of a tag, with the zips, or puts them in the draft that is there, whose words the owner may
# have edited. It publishes nothing, and leaves a published release as it is.
#   draft-release.sh TAG ZIP...
# gh takes the repository from GH_REPO.
set -euo pipefail
shopt -s inherit_errexit

tag=$1
shift

# a run started again after its tag was moved has the zips of the old commit
now=$(gh api "repos/{owner}/{repo}/commits/tags/$tag" --jq .sha)
if [[ $now != "$(git rev-parse HEAD)" ]]; then
    echo "::error::$tag is at $now now, and these zips are of another commit: use the run of the tag as it stands."
    exit 1
fi

# the list names drafts too, where a look-up by the tag does not
releases=$(gh api --paginate 'repos/{owner}/{repo}/releases' --jq '.[] | "\(.draft) \(.tag_name)"')
drafts=$(awk -v tag="$tag" '$2 == tag { print $1 }' <<< "$releases")

if grep -qx false <<< "$drafts"; then
    echo "::error::The release of $tag is published, and a published release is never touched: push a new tag instead."
    exit 1
elif [[ -n $drafts ]]; then
    gh release upload "$tag" "$@" --clobber
else
    gh release create "$tag" "$@" --draft --verify-tag --title "$tag" \
        --notes-file "$(dirname "${BASH_SOURCE[0]}")/../release-notes.md"
fi
