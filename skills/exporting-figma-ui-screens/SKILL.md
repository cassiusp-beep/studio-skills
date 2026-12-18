---
name: exporting-figma-ui-screens
description: Use when asked to pull key UI frames, app screens or prototype screens out of a Figma file (figma.com/design link) into local image files for a portfolio or deck.
---

# Exporting Figma UI screens

## Overview
Read only. Map the page, choose the key screens in story order, and save each screen's **source image** at 2×. The node export is 1× and can include prototype hotspots.

## Recipe
1. **`create_session`** with the file key and a one-line read-only goal. Pass the `sessionId` to every call after it.
2. **`get_metadata`** with the URL's node id (`2360-774` becomes `2360:774`). A big page overflows the tool result and is saved to a file. Parse that file, don't read it:
   ```python
   t = "".join(x["text"] for x in json.load(open(F)))
   root = ET.fromstring(t[t.index("<"):t.rindex(">")+1])
   for c in root: print(c.attrib["id"], c.attrib["name"], c.attrib["width"], c.attrib["height"])
   ```
   This gives the chapters, the screen names (`S01 / Explore Berkeley`) and the sizes (393×852 is phone size).
3. **Choose the main flow:** one or two screens per chapter, in the order the user experiences them. Skip duplicate "Edit /" layer copies, components and labels. Note the branches you left out.
4. **`download_assets(nodeId)`** for each screen. When a screen is a single flattened render, `rawImages[0]` is the clean 2× screen (786×1704). The `export` is 1× and may show hotspot rectangles. Download promptly; the URLs expire.
5. **Name them** `NN_<code>_<screen_name>.png` in flow order. A screen inserted later goes in its flow position: renumber the files after it, highest number first.
6. **Contact sheet:** check every screen on a grey grid. Look for mid-state screens, duplicates, and anything missing from the flow ("direction guide is missing").

## Gotchas
- Don't pass `defaultScale` unless asked. Use the raw images for resolution.
- Treat the asset URLs as secrets. Don't log them in the repo.
- An overview or index page (flow map) is optional. Offer it, and say it's a menu, not a screen.
- Never edit the Figma file for an export task.
