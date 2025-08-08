#!/usr/bin/env bash
# create_and_push.sh - helper to create GitHub repo (via gh CLI) and push current repo
# Requirements: git, gh (GitHub CLI) authenticated (gh auth login)
set -e
REPO_NAME=${1:-saok-erp}
VISIBILITY=${2:-public}
echo "This script will create a GitHub repo named $REPO_NAME (visibility: $VISIBILITY) and push the current content."
if ! command -v gh >/dev/null 2>&1; then
  echo "ERROR: gh (GitHub CLI) is required. Install from https://cli.github.com/"
  exit 1
fi
git init
git add .
git commit -m "Initial SAoK ERP railway-ready scaffold"
gh repo create "$REPO_NAME" --"$VISIBILITY" --source=. --remote=origin --push
echo "Repo created and pushed. Visit: https://github.com/$(gh repo view --json owner -q .owner)/$REPO_NAME"
echo ""
echo "To deploy on Railway using one-click, visit:"
echo "https://railway.app/new/template?templateUrl=https://github.com/$(gh repo view --json owner -q .owner)/$REPO_NAME"
