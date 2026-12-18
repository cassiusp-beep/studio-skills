---
name: labelling-technical-images
description: Use when adding callouts, leader lines, part names or annotations to a render, section, exploded axonometric or line drawing, or when labels overlap, clip, point at empty space or name parts that are not visible.
---

# Labelling technical images

## Overview
Labels sit in transparent side margins. Leaders run from a dot on the part to a label, and labels never cover the image. Every dot lands on a pixel that **visibly belongs to the part it names**. Every label states only what the image shows.

Tool: `label_lib.py` (in this folder). Call `labelled(png, size, mm_to_px, left, right, out, u)`, where `left` and `right` are lists of `((x_mm, y_mm), "Title", "One or two sentences.")`. It writes a transparent PNG, Helvetica, one text colour, bold caps titles with regular body text, and pads the result.

## Recipe
1. **Pick anchor points from the drawing's own data, not by eye.**
   - For a hidden-line drawing, each polyline carries its source layer. Choose a point on a line of that layer, near the part's visual centre (an `"maxx"` or `"miny"` pick for edge parts).
   - For a render, sample a window of the part's layer and check that the pixel is not transparent.
2. **Split labels left and right** by where the part sits. `layout()` spreads the labels vertically with a minimum gap and keeps their order, so leaders don't cross.
3. **Write each label:** a TITLE of 2 to 4 words, then one plain sentence. Say what it is and what it does. Write "design intent" when the part isn't engineered.
4. **Truth check every label** against the image (see verifying-claims-before-stating). Drop a label whose part isn't visible.
5. **Pad after cropping.** Text at the margin edge clips otherwise.
6. **Look at it on white at full size.** Check for leader crossings, dots on the wrong part and labels overlapping leaders.

## Size
Scale the type with `u = asset_px / design_px`, so a 6,000 px axo and a 1,300 px section read the same when printed at the same width.

## Common mistakes (all happened)
- A layer window was empty at the chosen point, so the dot sat in air. Move the window and re-pick.
- "Drawer, pulled out" was labelled on a view where it wasn't visible. Removed.
- Section labels overlapped their own leaders. Push them below the cut line when the anchor is under it.
- Labels were grey; the client wanted one colour. Fixed in `label_lib.py`: everything is `#1E1B18`.
