---
name: versioning-design-files
description: Use when writing any render, asset, model, export or fab file in a design repo, when re-running a generator script, when about to overwrite or delete output, or when committing large binaries.
---

# Versioning design files

## Overview
Never overwrite a version. Every output goes into a versioned name or folder, and generator scripts refuse to overwrite. One `params.json` holds every number, so any version rebuilds from params plus scripts at its commit.

## Rules
1. **Versioned outputs:** `renders/<thing>_v03/`, `rhino/<name>_v54e.3dm`, `export/fab_<part>_v02/`. Bump the version for any change that is shown.
2. **Scripts refuse to overwrite:**
   ```python
   OUT = os.path.join(REPO, "renders", "axo_assets_v03")
   if os.path.exists(OUT): raise SystemExit("exists, not overwriting: " + OUT)
   ```
   For single files: `if os.path.exists(path): print("exists, kept:", path)`.
3. **Deleting:** only your own output that was never shown to anyone, so you can re-run it. Ask before deleting anything else.
4. **params.json is the single source of truth.** No hard-coded dimensions. Delete keys no code reads. Write it with 2-space indent, `ensure_ascii=False` and a trailing newline, so diffs stay small.
5. **Git:**
   - Commit or push only when asked.
   - New repos are private.
   - Large rebuildable binaries go in `.gitignore`, with a comment naming the script that rebuilds them: STL/3MF (~100 MB per version), `.3dm` (65 MB+), packaging zips, build-output folders.
   - Third-party photos and secrets (API tokens) are never committed.
   - Before a commit, list untracked files over 20 MB.
   - Commit messages list what changed by area, with paths.
6. **Web images get a new name when replaced.** A README or hosted page image keeps showing the old version under the same URL (GitHub's image proxy and browsers cache it). Use `<name>_v2.gif`, never an overwrite.
7. **Logs are append-only.** Fix exact duplicates you made yourself. Never soften another entry.

## Red flags
- `cp` or `save` over a path that exists.
- "I'll just regenerate into the same folder."
- `git add -A` without checking file sizes first.
