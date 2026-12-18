---
name: exploding-an-axonometric-in-rhino
description: Use when asked for an exploded view, axonometric breakdown or "how it goes together" image of a Rhino product model, or when parts land in the wrong exploded group.
---

# Exploding an axonometric in Rhino

## Overview
Move named groups of layers apart along one axis, then render and line-draw the exploded state from a parallel view. Put everything back exactly afterwards. Group membership and spacing live in `params.json`, never in the script.

## Params shape
```json
"explode": {
  "gap_mm": 330, "roof_lift_mm": 450, "dir": [-1, -0.9, 0.75], "up": [0, 0, 1], "px_per_mm": 1.2,
  "groups": {"hero": [], "face": ["Mirror","Etch","NFC"], "drawers": ["Drawers","Tile"], "body": ["Body"]},
  "name_group": {"nfc_ring": "face", "door_hinge_knuckle0": null, "pod39_drawer": "hero"},
  "guides": {"layer": "AXO::Guides", "xz_mm": [[0,1150]]}, "reflection_env": "Studio"
}
```
- In `name_group`, an object name overrides its layer's group. `null` means it stays with the cabinet.
- `hero` holds the one part you want to pull furthest forward (the open drawer).

## Recipe
1. **Apply:** compute the offsets front-first, so every visible gap is equal (`gap_mm` between the parts, not between origins). Store them in `doc.Strings["axo_offsets"]` so a second apply is a no-op.
2. **Draw guides:** dashed lines along the explode axis through the key points, on their own layer. They're created and deleted with the explode.
3. **Render:** isolate the product layers, transparent background, studio reflection environment, a parallel view along `dir`. Size from the frustum, then crop to alpha later. See rhino-mcp-rendering.
4. **Lines:** a hidden-line drawing of the same view, with the guides tagged `"Guides"`. See rhino-hidden-line-drawings.
5. **Restore:** move everything back using the stored offsets, then delete the guides and the string.
6. **Post:** register the render with the lines, draw the dashed guides on both, then a labelled version.

## Rules
- **Restore BEFORE editing group params.** The restore uses the stored offsets. Change membership while exploded and the parts won't return home.
- **Check where hardware landed.** Hinges, locks, glands and rings often sit on a layer that sends them to the wrong group. Look at the first render and fix it with `name_group`.
- **Never save the exploded doc.** Autosave may still have written it. Tell the user to close it without saving.
- **Keep round 1** (`axo_assets_v01`) when you fix things in round 2.

## Common mistakes (all happened)
- Door hardware flew off with the face, and the NFC ring stayed behind. Fixed with `name_group`.
- A render-size crop was attempted; Rhino rendered the full frustum anyway.
- The mirror reflected grass. Fixed by overriding the reflection environment.
