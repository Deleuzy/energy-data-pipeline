#!/usr/bin/env bash
# One-command rollback of production.
#   scripts/rollback.sh            go back to the release before the current one
#   scripts/rollback.sh <git-sha>  go back to a specific release
# It starts the Rollback workflow, which redeploys the old image tag (no rebuild),
# smoke tests it and records it. The production environment still asks for approval.
set -euo pipefail
repo="Deleuzy/energy-data-pipeline"

if [ $# -ge 1 ]; then
  target="$1"
else
  # prod-* tags, newest first, as "tag sha"
  history=$(git ls-remote --tags --refs "https://github.com/$repo.git" 'prod-*' \
            | awk '{sub("refs/tags/","",$2); print $2, $1}' | sort -r)
  current=$(echo "$history" | head -n1 | cut -d' ' -f2)
  target=$(echo "$history" | awk -v cur="$current" '$2 != cur {print $2; exit}')
  [ -n "$target" ] || { echo "No earlier production release found."; exit 1; }
  echo "Live now: $current"
fi
echo "Rolling back to: $target"
gh workflow run rollback.yml -R "$repo" -f version="$target"
echo "Started. Approve it in the Actions tab: https://github.com/$repo/actions/workflows/rollback.yml"
