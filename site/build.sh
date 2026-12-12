#!/usr/bin/env bash
# Builds the vault website with Quartz. Usage: site/build.sh <path-to-quartz-checkout>
# Run from the vault root. Copies notes and small pictures into Quartz, sets the site config, then builds.
set -euo pipefail
Q="$1"
VAULT="$(pwd)"
rm -rf "$Q/content" && mkdir -p "$Q/content"

# Notes (.md) and pictures under 3 MB. Code, renders and sound folders are skipped.
find . \( -path ./.git -o -path ./node_modules -o -path ./.obsidian -o -path ./public -o -path ./out \
          -o -path ./renders -o -path ./.venv -o -path ./site -o -path ./.github -o -path ./.quartz \) -prune -o -type f \
       \( -iname '*.md' -o \( \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.webp' \
          -o -iname '*.gif' -o -iname '*.svg' \) -size -3M \) \) -print0 \
  | while IFS= read -r -d '' f; do cp --parents "$f" "$Q/content/"; done

# Home page of the site = "00 Start Here"
cp "00 Start Here.md" "$Q/content/index.md"

# Site settings
cd "$Q"
sed -i \
  -e 's|pageTitle: "Quartz 4"|pageTitle: "zaiyh'"'"'s Vault"|' \
  -e 's|baseUrl: "quartz.jzhao.xyz"|baseUrl: "zaiyh.github.io/zaiyhsvault"|' \
  -e '/analytics: {/,/},/c\    analytics: null,' \
  -e 's|^\(\s*\)Plugin.CustomOgImages()|\1// Plugin.CustomOgImages()|' \
  -e 's|priority: \["frontmatter", "git", "filesystem"\]|priority: ["frontmatter", "filesystem"]|' \
  quartz.config.ts
npx quartz build
echo "Built site in $Q/public"
