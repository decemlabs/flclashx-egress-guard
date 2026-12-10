#!/bin/sh
set -eu

base=$(git rev-parse --verify "${1:?Supply the fork commit}^{commit}")
upstream=$(git rev-parse --verify "${2:?Supply the upstream commit}^{commit}")

if git merge-base --is-ancestor "$upstream" "$base"; then
    printf '%s\n' "$base"
    exit 0
fi

if ! tree=$(git merge-tree --write-tree --name-only "$base" "$upstream"); then
    printf '%s\n' 'The upstream merge needs manual resolution.' "$tree" >&2
    exit 1
fi

# Derive the date from the parents so checking and publishing produce the same commit.
base_time=$(git show --no-patch --format=%ct "$base")
upstream_time=$(git show --no-patch --format=%ct "$upstream")
commit_time=$base_time
if [ "$upstream_time" -gt "$base_time" ]; then
    commit_time=$upstream_time
fi

export GIT_AUTHOR_NAME='FlClashX Egress Guard CI'
export GIT_AUTHOR_EMAIL='41898282+github-actions[bot]@users.noreply.github.com'
export GIT_AUTHOR_DATE="@$commit_time +0000"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
export GIT_COMMITTER_DATE="$GIT_AUTHOR_DATE"
git -c commit.gpgSign=false commit-tree "$tree" -p "$base" -p "$upstream" -m 'Merge upstream Guard into flclashx'
