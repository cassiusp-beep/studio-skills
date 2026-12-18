---
name: capping-python-memory-on-mac
description: Use when running heavy Python mesh, voxel, image or point-cloud jobs (trimesh, numpy grids, scipy distance transforms) on a laptop with a memory cap, or when a job's peak RSS is unknown, the Mac slows down or swap grows.
---

# Capping Python memory on a Mac

## Overview
One heavy job at a time, with a cap (e.g. 6 GB). Measure the peak; don't guess it. A 36 GB Mac froze once with parallel mesh jobs.

## Recipe
1. **Before you start:** `memory_pressure | tail -1`. Say what the job does and roughly how long it takes.
2. **Measure the peak:** run `/usr/bin/time -l python3 job.py` and read "maximum resident set size". Log `[mem]` at each stage:
   ```python
   import resource; print("[mem] %.1f GB" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9))
   ```
3. **Measure a fix on its own before trusting it.** Changing a batch size without knowing what was heavy took the peak from 12 GB to 18 GB.

## Known memory bombs and their replacements
| Bomb | Replacement |
|---|---|
| `trimesh.proximity.closest_point` on > ~50k faces | A KD-tree on triangle centres, then the exact distance to the k nearest |
| `mesh.split()` on an unwelded mesh | `merge_vertices()` first, then split or count |
| Full float64 3D grids | float32, local grids around the region, `np.ix_` broadcasting |
| Many big arrays alive at once | `del` and recompute; process one part at a time |

## Rules
- Never run two heavy jobs at once, including a Rhino render plus a mesh job.
- When the peak breaks the cap, log it as a mistake even if nothing froze.
