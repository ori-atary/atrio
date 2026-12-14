#!/usr/bin/env bash
# Regenerates the README diagrams from their Mermaid sources.
#
# Each <name>.mmd here is the editable source of one diagram in the README. This script renders it twice, as
# <name>-light.svg (white background) and <name>-dark.svg (dark background), and the README shows the one that
# matches the reader's GitHub theme. The SVGs are committed because the GitHub mobile app does not render Mermaid.
#
# Usage, from the repository root:  bash docs/diagrams/render.sh
# Needs Node.js; npx fetches the pinned Mermaid CLI (and its headless Chrome) on first run.
set -euo pipefail
cd "$(dirname "$0")"
MMDC="npx --yes @mermaid-js/mermaid-cli@12.2.0"
for src in *.mmd; do
  name="${src%.mmd}"
  $MMDC -i "$src" -o "$name-light.svg" -c mermaid-light.json -b "#ffffff" -q
  $MMDC -i "$src" -o "$name-dark.svg" -c mermaid-dark.json -b "#0d1117" -q
done
echo "Rendered: $(ls ./*.svg | tr '\n' ' ')"
