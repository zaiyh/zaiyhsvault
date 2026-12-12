---
title: Vault website
tags: [studio]
---

# Vault website

The vault is published as a website with [Quartz](https://quartz.jzhao.xyz/): https://zaiyh.github.io/zaiyhsvault/

- **How it updates:** every push to `main` that changes a note or picture runs `.github/workflows/vault-site.yml`, which builds the site and puts it on GitHub Pages. Nothing to do by hand.
- **What goes on it:** every `.md` note and pictures under 3 MB. Code, renders, `out/`, `public/` and sounds are left off.
- **Home page:** `00 Start Here.md`.
- **Build script:** `site/build.sh` (sets the title and address, then runs Quartz).
- The repo is public, so the site is public too.
