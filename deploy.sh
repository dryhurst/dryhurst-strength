#!/usr/bin/env bash
# Commits everything, pushes to GitHub, and publishes the site folder to Netlify (dryhurststrength.com).
set -euo pipefail
cd "$(dirname "$0")"
git add -A
git commit -q -m "${1:-Update site}" || true
git push -q
netlify deploy --prod --dir site
