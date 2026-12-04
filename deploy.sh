#!/usr/bin/env bash
# Commits everything and publishes to GitHub Pages (served from main).
set -euo pipefail
cd "$(dirname "$0")"
git add -A
git commit -q -m "${1:-Update site}"
git push -q
echo "Pushed. GitHub Pages usually updates within a minute."
