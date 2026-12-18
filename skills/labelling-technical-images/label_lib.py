"""Callout labels for transparent assets: Helvetica titles and text in transparent side margins, leaders to points.
Used by make_schematic_assets.py and make_axo_assets.py."""
import os, glob, subprocess
import numpy as np
from PIL import Image

CHROME = sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")))[-1]


def layout(ys, top, bottom, gap):
    order = np.argsort(ys); out = [0.0] * len(ys); prev = top - gap
    for i in order:
        out[i] = max(ys[i], prev + gap); prev = out[i]
    over = prev - bottom
    if over > 0:
        for i in order: out[i] -= over
    return out


def labelled(p, size, mm, left, right, out, u):
    """left/right: [(x_mm, y_mm), title, text]. u = asset px per sheet CSS px (keeps the sheet's type proportions)."""
    W0, H0 = size; M = round(440 * u); W, H = W0 + 2 * M, H0
    svg, lab = [], []
    for side, labs in (("l", left), ("r", right)):
        pts = [mm(*pt) for pt, _, _ in labs]
        lys = layout([q[1] for q in pts], 40 * u, H - 120 * u, 125 * u)
        for (pt, t, tx), (x, y), ly in zip(labs, pts, lys):
            x += M
            if side == "l":
                cx = M - 60 * u
                svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x, y, cx + 30 * u, ly, cx + 8 * u, ly))
                lab.append('<div class="lab" style="right:%.0fpx;top:%.0fpx;text-align:right">' % (W - cx, ly - 12 * u))
            else:
                cx = M + W0 + 60 * u
                svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x, y, cx - 30 * u, ly, cx - 8 * u, ly))
                lab.append('<div class="lab" style="left:%.0fpx;top:%.0fpx">' % (cx, ly - 12 * u))
            svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % (x, y, 4 * u))
            lab[-1] += '<div class="lt">%s</div><div class="tx">%s</div></div>' % (t, tx)
    html = """<html><head><meta charset="utf-8"><style>
*{margin:0;padding:0}body{width:%dpx;height:%dpx;background:transparent;font-family:Helvetica;color:#1E1B18;position:relative}
.lab{position:absolute;width:%.0fpx}.lt{font-weight:bold;font-size:%.1fpx;letter-spacing:.06em;text-transform:uppercase}
.tx{font-size:%.1fpx;line-height:1.35;color:#1E1B18;margin-top:%.1fpx}
svg{position:absolute;left:0;top:0}polyline{fill:none;stroke:#1E1B18;stroke-width:%.2f}circle{fill:#1E1B18;stroke:#fff;stroke-width:%.2f}
</style></head><body><img src="file://%s" style="position:absolute;left:%dpx;top:0;width:%dpx;height:%dpx">
<svg width="%d" height="%d">%s</svg>%s</body></html>""" % (
        W, H, 330 * u, 14 * u, 16.5 * u, 3 * u, 1.1 * u, 1.5 * u, p, M, W0, H0, W, H, "".join(svg), "".join(lab))
    hf = out + "_tmp.html"; open(hf, "w").write(html)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                    "--screenshot=" + out, "--window-size=%d,%d" % (W, H), "--force-device-scale-factor=1", "file://" + hf],
                   capture_output=True, timeout=180)
    os.remove(hf)
    im = Image.open(out).convert("RGBA"); im = im.crop(im.getbbox())
    pad = round(30 * u); c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.paste(im, (pad, pad))
    c.save(out, optimize=True)
    print("wrote", out, c.size)


