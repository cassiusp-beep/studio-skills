# EXAMPLE from a real project (SEEDS vending machine). It reads that repo's params.json (poster.lines_machine);
# adapt REPO/params paths before reuse. The join() chaining and the 3x-supersampled weighted drawing are the reusable parts.
# SEEDING poster: machine line drawings, the Python side. After scripts/poster_lines_machine.py (Rhino).
#   python3 scripts/post_lines_machine.py
# For each <out_dir>/lines/machine_<view>.json: machine_<view>_lines.svg (mm units, editable strokes) and
# machine_<view>_lines.png (transparent, at the machine's px per mm, cropped + margin like the renders).
# Line weights: section cut heaviest, outlines medium, other edges light (params poster.lines_machine). Never overwrites.
import os, json, glob
from PIL import Image, ImageDraw

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PO = json.load(open(os.path.join(REPO, "params.json")))["poster"]; LM = PO["lines_machine"]
D = os.environ.get("LINES_DIR") or os.path.join(REPO, PO["out_dir"], "lines")   # LINES_DIR: another set (the axo: renders/poster/v06_axo/lines)
W_ = {"plant": LM["plant_px"], "line": LM["line_px"], "outline": LM["outline_px"], "section": LM["section_px"]}
PLANT = set(LM["plant_layers"])


def join(polys, tol):
    """chain polylines that meet end to end (HLD returns many short pieces), so the SVG paths are editable."""
    key = lambda p: (round(p[0] / tol), round(p[1] / tol))
    ends = {}
    for i, p in enumerate(polys):
        ends.setdefault(key(p[0]), []).append(i); ends.setdefault(key(p[-1]), []).append(i)
    used = [False] * len(polys); out = []
    for i in range(len(polys)):
        if used[i]:
            continue
        used[i] = True; ch = list(polys[i])
        for _ in range(2):          # grow from the tail, then reverse and grow from the other end
            while True:
                nxt = [j for j in ends.get(key(ch[-1]), []) if not used[j]]
                if not nxt:
                    break
                j = nxt[0]; used[j] = True; q = polys[j]
                ch += (q[1:] if key(q[0]) == key(ch[-1]) else q[::-1][1:])
            ch.reverse()
        out.append(ch)
    return out
ink = LM["ink_hex"]; rgb = tuple(int(ink[i:i + 2], 16) for i in (1, 3, 5))
jobs = []
for fn in sorted(glob.glob(os.path.join(D, "machine_*.json"))):
    J = json.load(open(fn)); v = J["view"]
    J["lines"] = [l for l in J["lines"] if l.get("l") != "Guides"]   # axo explode guides: drawn dashed by make_axo_assets.py
    jobs.append((J, fn[:-5] + "_lines", True))
    if v in LM.get("no_plants_views", []):
        jobs.append((J, fn[:-5] + "_noplants_lines", False))
for J, base, plants in jobs:
    if os.path.exists(base + ".png"):
        print("exists, kept:", base + ".png"); continue
    for l in J["lines"]:   # planting: always the lightest weight, never outline / cut
        if l.get("l") in PLANT:
            l["k"] = "plant"
    if not plants:
        J = dict(J); J["lines"] = [l for l in J["lines"] if l["k"] != "plant"]
    s = float(J["px_per_mm"]); m = LM["margin_px"]
    xs = [p[0] for l in J["lines"] for p in l["p"]]; ys = [p[1] for l in J["lines"] for p in l["p"]]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    W, H = int((x1 - x0) * s) + 2 * m + 1, int((y1 - y0) * s) + 2 * m + 1
    tx = lambda p, k=1: (((p[0] - x0) * s + m) * k, ((y1 - p[1]) * s + m) * k)
    SS = 3
    img = Image.new("L", (W * SS, H * SS), 0); dr = ImageDraw.Draw(img)
    for kind in ("plant", "line", "outline", "section"):   # heavier on top
        for l in J["lines"]:
            if l["k"] == kind and len(l["p"]) > 1:
                dr.line([tx(p, SS) for p in l["p"]], fill=255, width=max(1, int(round(W_[kind] * SS))), joint="curve")
    a = img.resize((W, H), Image.LANCZOS)
    im = Image.new("RGBA", (W, H), rgb + (0,)); im.putalpha(a); im.save(base + ".png")
    mmw, mmh = (W - 1) / s, (H - 1) / s
    sv = ['<svg xmlns="http://www.w3.org/2000/svg" width="%.1fmm" height="%.1fmm" viewBox="0 0 %.2f %.2f">' % (mmw, mmh, mmw, mmh),
          '<g fill="none" stroke="%s" stroke-linecap="round" stroke-linejoin="round">' % ink]
    for kind in ("plant", "line", "outline", "section"):
        sw = W_[kind] / s
        polys = join([l["p"] for l in J["lines"] if l["k"] == kind and len(l["p"]) > 1], LM["join_tol_mm"])
        pts = [" ".join("%.2f,%.2f" % (p[0] - x0 + m / s, y1 - p[1] + m / s) for p in q) for q in polys]
        if pts:
            sv.append('<g id="%s" stroke-width="%.3f">' % (kind, sw) + "".join('<polyline points="%s"/>' % q for q in pts) + "</g>")
    sv_n = sum(x.count("<polyline") for x in sv)
    sv.append("</g></svg>")
    open(base + ".svg", "w").write("\n".join(sv) + "\n")
    print(os.path.basename(base), (W, H), {k: sum(1 for l in J["lines"] if l["k"] == k) for k in W_}, "svg paths", sv_n)
