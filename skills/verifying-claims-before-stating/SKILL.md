---
name: verifying-claims-before-stating
description: Use when about to state a dimension, count, fit, clearance, what an image shows, which file version is "final", or that something is done, fixed or present, in a reply, README, label, caption or log.
---

# Verifying claims before stating them

## Overview
Every claim is either measured and quoted, or labelled. Use `verified` (checked, with output), `assumed` (reasoned, not checked) or `unknown`. A builder's input values are "designed"; only the written file "is".

## Recipe
| Claim | The check, quoted in the same message |
|---|---|
| "It fits" or "clears by X" | The arithmetic or a Rhino or mesh measurement |
| A dimension | A bounding box of exactly the set that was rendered |
| "The frame shows nothing built" | Open the full-size image first |
| "This is the final or approved version" | `docs/decisions.md` for that asset. The newest folder is not the accepted one. |
| "That's real geometry, not an artefact" | A point-inside probe or a close-up render |
| "Helvetica is used" or "the font changed" | Render a test string next to a fallback, or a before and after crop |
| "The file is in the folder" | `ls` or `cmp` the destination |
| "Transparent" | `mode == "RGBA"` and alpha extrema `(0, 255)` |
| An existing asset, described in a question | Open its params block or the image, not your memory |
| A label on a diagram ("the drawer is pulled out") | Look at that region in the image. If it isn't visible, drop the label. |

## Copy that states facts
- A diagram caption ("icons light from the centre outwards") is a claim. Check frames along the sequence.
- Counts shown on a visual ("53 mistakes") are read from the source at build time, never typed.
- Version histories come from the decision log, with dates.

## Red flags
- "Should fit." "Probably." "From memory." "Typically." Each one means `assumed` at best.
- "The check passed." Which check? A zero-clash check is not a connection check.

## Common mistakes (all happened)
- "Fits the 88 mm drawer along its long axis": the usable chord was 86 mm.
- An 83 mm offset crept in because the bounding box included a hidden conduit.
- The rejected G-02 GIF was copied into a booklet because it sat in the newest folder.
- "Nothing built in frame", while the frame showed a gazebo and buildings.
