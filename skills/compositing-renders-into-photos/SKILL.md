---
name: compositing-renders-into-photos
description: Use when placing a rendered product into a real photograph or campus scene (in-situ shots, backplates, context images), or when a composite looks pasted on, floats, has a harsh edge or a black shadow.
---

# Compositing renders into photos

## Overview
An in-situ image tells a story the designer pictured. Agree on the setting and the photo first, let the designer place the object, and match the camera by measurement. Every post-made term (shadow, glow) is bounded and capped.

## Before rendering
1. **Ask what the shot must tell:** where, how many units, what is around them. A photo you found is a proposal, shown before anything is placed in it.
2. **Placement is the designer's call.** Send the plate with a labelled grid, and get the cell for the base and the facing direction.
3. **Image rights:** use the designer's own photos or ones with a clear licence. Credit them in `CREDITS.md`. Keep third-party photos out of git. No Street View imagery.
4. **Downloads:** write to `<file>.part`, rename only after the bytes arrive, then check the size and open the image. A 429 response once left a 0-byte "exists" file.

## Matching the camera
- Measure the render against a projected known object (box corners) before placing anything else.
- Rhino lens: `lens = 12 / (tan(hFOV/2) · H/W)`.
- Light from a real 360° of the place (an HDR texture, not a bitmap). Mirrors must reflect the real place.

## Compositing rules
- **Occluders:** a person in front is masked with a soft matte of their outline (Vision person segmentation, or GrabCut as a fallback). Polygons are only for hard-edged objects.
- **Contact shadow:** bounded to the columns whose bottom sits in the lowest ~12% of the object, and only a few radii below it. Multiply it in at a capped strength. Diff the image with and without it, and quote the y range it touches.
- **Night glow:** emissive surfaces plus a composite bloom. A shadow-only ground can't show added light, so paint it in the composite.
- **Look at the full-size image** before describing what is in the frame.

## Common mistakes (all happened)
- Low-res Commons plates were polished for two rounds. The designer: "these look awful, not how I envisioned".
- Placements were picked unasked.
- A rough polygon around a girl in front of the machine read as carved out.
- The contact shadow leaked up both sides into a black slab.
