---
name: delivering-portfolio-assets
description: Use when making images for a designer's portfolio, booklet, poster or deck (diagrams, labelled renders, schematics, callouts), or when tempted to lay content out as a finished page or sheet.
---

# Delivering portfolio assets

## Overview
The designer does the layout. You supply **parts**: transparent images they can place, scale and recolour. A composed page with a background, title block and footer is something they have to undo.

## The asset contract
Each deliverable is:
1. **A transparent PNG** (RGBA). Crop it to the content, then pad 30 to 40 px all round so nothing touches the edge.
2. **A plain and a labelled version** when labels apply: `<name>.png` and `<name>_labelled.png`.
3. **An SVG** too, when the content is line work (strokes stay editable, units in mm).
4. **Helvetica** for every letter. That includes small caps tags, dimension text and code snippets. No second font.
5. **One text colour** (near-black, e.g. `#1E1B18`). Show hierarchy with weight only (bold titles, regular body). No grey body text, no grey tags, no faded "old" rows.
6. **Saved at the top level of its folder**, never in a subfolder under something else.
7. **Saved under a new version** (`<thing>_v03/`). Older versions stay.

## Before you hand it over
- Composite it on white or light grey and look at it. Transparent PNGs hide edge clipping and dark-on-dark text.
- Confirm the alpha: `Image.open(f).mode == "RGBA"` and `getextrema()[3] == (0, 255)`.
- Check the font really rendered. See rendering-html-to-transparent-png.
- If a page version exists, it is not delivered unless it was asked for.

## Red flags
| Thought | Reality |
|---|---|
| "A sheet shows it off better" | They said assets. Pages get thrown away. |
| "Grey body text reads as secondary" | They asked for weight only. One colour. |
| "Monospace suits the code snippet" | One font means one font. |
| "I'll put the assets in a subfolder under the sheets" | They won't find them. Assets go at the top level. |
| "The change is subtle, they'll trust me" | Show a before and after crop when a change is hard to see. |

## Common mistakes (all happened)
- Sheets made when assets were asked for. Then the assets were buried in `transparent_assets/` under the sheets, so the client said "I don't see the new transparent assets".
- Helvetica Neue plus Avenir plus Menlo on one sheet, after "Helvetica" was asked for.
- Grey secondary text after the client said "one colour, just the weighting".
- A label clipped at the asset edge because there was no padding after the crop.
