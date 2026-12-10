#!/usr/bin/env bash
# Record what is live in production as a git tag prod-<UTC time> on that commit.
# The list of prod-* tags is the production history that rollback.sh reads.
# Runs in GitHub Actions (needs GH_TOKEN with contents: write).
set -euo pipefail
sha="$1"
tag="prod-$(date -u +%Y%m%d-%H%M%S)"
gh api "repos/$GITHUB_REPOSITORY/git/refs" -f ref="refs/tags/$tag" -f sha="$sha" > /dev/null
echo "Recorded $tag -> $sha"
