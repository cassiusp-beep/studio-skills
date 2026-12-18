---
name: rhino-mcp-rendering
description: Use when rendering, capturing or scripting Rhino 8 through rhinomcp (execute_rhinoscript_python_code, capture_viewport), especially for long renders, batches, HDRI environments, mirrors, Mac window issues, timeouts, hangs or "Rhino froze".
---

# Rendering in Rhino through rhinomcp

## Overview
Rhino on a Mac, driven over MCP, hangs or freezes in predictable ways. Every rule here cost a lost render or a force-quit.

## Hard rules
1. **One render per MCP call.** Check that the file exists on disk before the next call. Batches of 12 to 15 renders hung Rhino three times.
2. **Make no MCP calls while Rhino renders.** `get_last_change_result` blocks the UI thread and deadlocks the render. Watch for the output file from bash, then call `get_last_change_result`.
3. **A call that "times out" may still be running.** Poll the file on disk; don't re-run it.
4. **If one render runs past 3× its normal time,** stop and tell the user.
5. **Run `caffeinate -d -u -t <s>`** in the background for long renders. A sleeping display stalls them.
6. **Autosave rewrites the open file.** Treat any versioned `.3dm` open in Rhino as writable. Do setup work on a scratch copy or a freshly saved new name. Tell the user to close modified version files without saving.
7. **Never `_-Open` from a script on the Mac.** It opens a new window you can't close. Use `_-Import` into the working doc, and check `RhinoDoc.ActiveDoc.Path` before rendering.

## Correct techniques
- **Final images come from `_-Render`** → `_-SaveRenderWindowAs "<path>"` → `_-CloseRenderWindow`. A raytraced viewport grab can return a stale frame.
- **Rhino renders the whole window frustum.** Setting `ImageSize` doesn't crop. Size it from `vp.GetFrustum()` × px/mm, render with `TransparentBackground = True`, then crop to alpha in Python.
- **An HDRI environment** must use the HDR texture type (equirect), never a bitmap texture. A bitmap smears into streaks. Render it once as the visible background and look before trusting it.
- **Mirrors reflect the environment.** For product shots, override the reflection environment (`SetRenderEnvironmentOverride(EnvironmentUsage.Reflection, …)`) with a studio one.
- **Never light a mirror object with point lights it can see.** Use emissive surfaces plus a composite bloom.
- **A decal on a mirror** sits 0.3 mm off it. Check a lit close-up at the steepest camera angle.
- **Lens to match a photo:** `lens = 12 / (tan(hFOV/2) · H/W)`. Rhino maps 35 mm to a 24 mm frame height.
- **Hidden layers:** `doc.Objects` iteration skips them. Use `doc.Objects.FindByLayer(layer)`.
- **Write files with `with open(...)`** in IronPython. A bare `json.dump(..., open())` truncates. Parse the output before using it.
- **Never `try/except: pass`** a render setting. A wrong enum is swallowed and the setting is never applied.
- **Variables after `exec(setup_script)`**: give them names the setup script doesn't use. It overwrote `f`.
- **Sun side:** read `doc.RenderSettings.Sun.Vector`. Don't guess from shadows.
- **Mixed raws across Rhino sessions differ.** Re-render one old pass and compare probe regions before splicing.

## Related
render-director (materials, views) · rhino-hidden-line-drawings · exploding-an-axonometric-in-rhino.
