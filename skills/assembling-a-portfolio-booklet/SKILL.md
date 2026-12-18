---
name: assembling-a-portfolio-booklet
description: Use when gathering a project's finished renders, GIFs, drawings, docs and process material into a folder for a portfolio, booklet, submission or handoff to someone outside the repo.
---

# Assembling a portfolio booklet

## Overview
The booklet is a **build output**. A script copies the accepted files from the repo into numbered folders, so it can be rebuilt at any time. The folder itself stays out of git.

## Structure
```
portfolio_booklet/
  0_brief/  1_poster/  2_workflow/  3_past_iterations/  4_presented_artifacts/
  5_hero_image/  6_schematic_breakdowns/  7_demo_experience/  8_team_slides/  9_ai_usage/
  README.md
```
- **Visuals first** in each folder (`01_…png`), then examples, then a `0N_source_docs/` subfolder.
- A **short README** per folder: what each file is, its size, and which script made it.
- Files inside are numbered in reading order, with names that say what they show.

## Builder script rules
- `cp1 <src> <dest dir> [name]` and `cpdir`. Fail loudly on a missing source. Run `bash -n` after every edit.
- **Source the accepted version** from `docs/decisions.md`, never the newest folder.
- When an asset is re-versioned (v02 → v03), update **every** path in the script with a sed, then grep for the old version.
- Add a comment for things deliberately left out ("no A3 sheet: the only one shows the old packet").
- **The user's own additions** (a video, team slides, Figma exports) aren't in the repo, so the script can't rebuild them. Say so in the log.
- When files move inside the booklet, fix the cross-references: AI statements and READMEs name paths.

## Handing it over
- Start with one line naming the audience ("Written for: readers of your portfolio booklet").
- Give the folder links and one line per file group. Don't restate every file.
- Say what is gitignored and what can't be rebuilt.

## Common mistakes (all happened)
- The rejected G-02 GIF was copied because it sat in the newest folder.
- Assets were hidden under sheets, then the script never copied them (a rebuild would have dropped them).
- Old folder paths were left in the AI statement after a reorganisation.
