---
name: fabricating-3d-printed-parts
description: Use when preparing STL or 3MF files, scale models, printable parts, plates or assemblies for a Bambu or other FDM printer, or when handing print files to someone who will spend hours printing them.
---

# Fabricating 3D-printed parts

## Overview
The user spends real hours and filament on what you hand over. Every claim about a print (it fits, it connects, it stands, it weighs X) is measured on the written file before handover.

## Checks before handover (raise if any fails)
| Check | How |
|---|---|
| Watertight, volume > 0 | trimesh `is_watertight`, `volume`. After any mirror transform, check the volume sign. |
| Fits the bed | Each plate's bounding box against the bed (e.g. 256 mm), with margin |
| **Load path** | Every part touches its neighbour within the glue fit, or overlaps it by ≥ 0.5 mm. A zero-clash check is **not** a connection check. |
| **Stability** | Foot area, height and centre of mass against the footprint. Set an explicit brim when height ÷ foot depth > 4 or the centre of mass falls outside the foot. Never leave it to auto. |
| Fit clearances | Peg and hole clearance from params (e.g. 0.2 mm); a keyed peg fails when rotated 180° |
| Containment | A part that sits in a holder: every vertex inside the holder solid |
| Filament budget | From a **real slicer run** with supports as they will be printed. Area models only rank options. |
| Print time | The sum over all plates |

## Geometry habits
- Clean B-rep CAD (build123d or Rhino breps) for rigid parts, with real fillets. No piles of primitives.
- Overlap unions by 0.5 to 1 mm, and never union coplanar touching faces. A required boolean or fillet raises an error if it fails.
- Where a part meets the body (an object in a hand), close-up renders from 3 sides plus an overlap measurement. Place it by searching for the fit, not at the centroid.

## Memory
See capping-python-memory-on-mac. `trimesh.proximity.closest_point` on big meshes and `split()` on unwelded meshes blew past 12 to 18 GB.

## Common mistakes (all happened)
- The dish insert was never connected to the frame. About 37 h of printing happened before anyone found out.
- A 173 mm tall part on a 16 mm deep foot was handed over with an auto brim.
- A wood estimate of 150 g came out at 312 g in the slicer.
