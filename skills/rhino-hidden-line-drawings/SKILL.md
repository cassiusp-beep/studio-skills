---
name: rhino-hidden-line-drawings
description: Use when making line drawings, elevations, sections, Make2D-style outlines or "half render, half drawing" schematics from a Rhino model by script, or when a drawing must register exactly with a render of the same view.
---

# Rhino hidden-line drawings

## Overview
Run `Rhino.Geometry.HiddenLineDrawing`, the Make2D engine, in a script. Dump the visible segments as JSON with their source layer, then draw the PNG and SVG in CPython. Because each line knows its layer, you can weight it, filter it, and put a label leader on a real edge.

## Rhino side (IronPython)
```python
hp = G.HiddenLineDrawingParameters()
hp.AbsoluteTolerance = doc.ModelAbsoluteTolerance; hp.Flatten = True
hp.IncludeHiddenCurves = False; hp.IncludeTangentEdges = False; hp.IncludeTangentSeams = False
vi = Rhino.DocObjects.ViewportInfo(); vi.ChangeToParallelProjection(True)
vi.SetCameraLocation(center + d * 20000); vi.SetCameraDirection(-d); vi.SetCameraUp(up)
vi.SetFrustum(-4000, 4000, -4000, 4000, 1, 40000); hp.SetViewport(vi)
for o in objs:                                   # objs from FindByLayer (hidden layers too)
    g = o.Geometry.ToBrep() if isinstance(o.Geometry, G.Extrusion) else o.Geometry
    hp.AddGeometry(g, G.Transform.Identity, o.Id) # the tag = object id, mapped to its layer
hld = G.HiddenLineDrawing.Compute(hp, True)
# for each seg: keep Visible; kind = "outline" if ParentCurve.SilhouetteType in (Boundary, Projecting)
# layer = LAY[str(seg.ParentCurve.SourceObject.Tag)]; points via crv.ToPolyline(...)
with open(fn, "w") as fh: json.dump({"px_per_mm": s, "lines": lines}, fh)   # always `with`
```

## CPython side
See `post_lines_example.py` in this folder.
- **Weights by kind:** section cut heaviest, then outlines, then edges, then planting lightest. Draw at 3× and downsample with LANCZOS for clean anti-aliasing.
- **Join HLD fragments** end to end (`join()`), so the SVG paths stay editable.
- **SVG in mm** (`width="…mm"`, `viewBox` in mm), so it drops into Illustrator at true scale.
- **Skip helper layers** (e.g. `"Guides"`) and draw them separately, dashed.

## Registering with a render
Render the same view (same direction, same px/mm, transparent background). Crop both to their alpha bounding box, then resize the lines to the render's crop (they differ by a few px). Map JSON mm to pixels with the line points' min and max. Now a split "half render, half drawing" or a label anchor lines up exactly.

## Gotchas
- **Read bounding boxes from exactly the drawn set.** A hidden conduit shifted one mapping by 83 mm.
- **Check the bottom edge of every elevation** for objects below grade.
- **A large model plus planting** gives tens of thousands of segments. Allow about a minute and don't call MCP meanwhile.
