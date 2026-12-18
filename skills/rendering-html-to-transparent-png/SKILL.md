---
name: rendering-html-to-transparent-png
description: Use when producing a diagram, label sheet, callout overlay or typographic graphic as an image file, when PIL text looks crude, or when a transparent PNG with real fonts (Helvetica) and CSS layout is needed on macOS.
---

# Rendering HTML to a transparent PNG

## Overview
Lay it out in HTML/CSS/SVG and screenshot it with headless Chrome on a transparent background. Then crop to the alpha and pad it. You get real typography, flexbox and SVG leaders, with no page around them.

## Core helper
```python
import glob, os, subprocess
from PIL import Image
CHROME = sorted(glob.glob(os.path.expanduser(
    "~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")))[-1]

def shoot(html, png, w, h, scale=2, pad=40):
    f = png[:-4] + "_tmp.html"; open(f, "w").write(html)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000",          # transparent
                    "--screenshot=" + png, "--window-size=%d,%d" % (w, h),
                    "--force-device-scale-factor=%g" % scale, "file://" + f],
                   capture_output=True, timeout=180)
    os.remove(f)
    im = Image.open(png).convert("RGBA"); bb = im.getbbox()   # crop to content
    c = Image.new("RGBA", (bb[2]-bb[0]+2*pad, bb[3]-bb[1]+2*pad), (0, 0, 0, 0))
    c.paste(im.crop(bb), (pad, pad)); c.save(png, optimize=True)
```
In the CSS: `body{background:transparent;font-family:Helvetica}`. Use `<img src="file:///abs/path">` for pictures.

## Gotchas
- **The window must be big enough.** Content past `--window-size` is cut silently. Make it generous; the crop removes the slack.
- **Check the font.** Render `Helvetica`, `'Helvetica Neue'` and a nonsense family side by side once. If the first matches the nonsense one, Chrome fell back to a serif.
- **Python `%` formatting with CSS:** write `50%` as `50%%`. Count the `%s` against the argument tuple. Better: use `str.format` or f-strings with doubled `{{ }}`.
- **SVG text needs `font-family="Helvetica"`** on each `<text>` or `<g>`. Swap fonts in imported SVG with `str.replace`, then `assert` that the old name is gone.
- **Hi-dpi:** use `--force-device-scale-factor=2` (or 4 for small SVGs). Lay out in CSS px.
- **Preview** by compositing on white before handing over. Transparent PNGs look fine in a dark viewer and wrong on paper.
- Playwright's Chromium is already cached. No `pip install` is needed.

## Related
delivering-portfolio-assets (the asset contract) · labelling-technical-images (callouts; `tools/label_lib.py`).
