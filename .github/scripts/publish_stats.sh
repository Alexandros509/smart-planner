#!/usr/bin/env bash
# Publish only generated cards. The default mode uses a disposable local index.
set -euo pipefail
mode=${1:---dry-run}
branch=readme-stats
dir=build/readme-stats
case "$mode" in
  --publish)
    [[ "$GITHUB_REPOSITORY" == "Alexandros509/smart-planner" && "$GITHUB_REF" == "refs/heads/main" && "$GITHUB_EVENT_NAME" =~ ^(push|schedule|workflow_dispatch)$ ]]
    [[ "$(git rev-parse HEAD)" == "$GITHUB_SHA" ]]
    [[ "$(git ls-remote origin refs/heads/main | cut -f1)" == "$GITHUB_SHA" ]] || { echo "Superseded main"; exit 0; }
    ;;
  --dry-run) ;;
  *) exit 2 ;;
esac
files=(repo-stats-dark.svg repo-stats-light.svg)
tmp=$(mktemp -d)
trap 'rm -f "$tmp/index" "$tmp/index.lock"; rmdir "$tmp"' EXIT
export GIT_INDEX_FILE="$tmp/index"
git read-tree --empty
for name in "${files[@]}"; do
  test -s "$dir/$name"
  blob=$(git hash-object -w "$dir/$name")
  git update-index --add --cacheinfo "100644,$blob,$name"
done
tree=$(git write-tree)
parents=()
if [[ "$mode" == "--publish" ]]; then
  head=$(git ls-remote origin "refs/heads/$branch" | cut -f1)
  if [[ -n "$head" ]]; then
    git fetch --no-tags --depth=1 origin "refs/heads/$branch"
    [[ "$(git rev-parse FETCH_HEAD)" == "$head" ]]
    [[ "$(git ls-tree --name-only "$head")" == "$(printf '%s\n' "${files[@]}")" ]] || { echo "Unexpected branch contents"; exit 1; }
    parents=(-p "$head")
  fi
else
  head=$(git rev-parse --verify -q "refs/heads/$branch" || true)
fi
if [[ -n "$head" && "$(git rev-parse "$head^{tree}")" == "$tree" ]]; then
  echo "No change"
  exit 0
fi
echo "New tree $tree"
if [[ "$mode" == "--publish" ]]; then
  git config --local user.name 'github-actions[bot]'
  git config --local user.email '41898282+github-actions[bot]@users.noreply.github.com'
  commit=$(git commit-tree "$tree" "${parents[@]}" -m "docs(readme): 저장소 통계 갱신 (${GITHUB_SHA:0:7})")
  git push origin "$commit:refs/heads/$branch"
fi
