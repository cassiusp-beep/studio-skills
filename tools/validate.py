#!/usr/bin/env python3
"""Check every skills/*/SKILL.md: frontmatter, name rules, description rules, size. Exit 1 on any failure."""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
for f in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))):
    d = os.path.basename(os.path.dirname(f)); s = open(f).read(); errs = []
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    if not m: errs.append("no frontmatter")
    else:
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        if fm.get("name") != d: errs.append("name %r != folder %r" % (fm.get("name"), d))
        if not re.fullmatch(r"[a-z0-9-]+", fm.get("name", "")): errs.append("name has bad chars")
        desc = fm.get("description", "")
        if not desc.startswith("Use when"): errs.append("description must start 'Use when'")
        if len(m.group(1)) > 1024: errs.append("frontmatter > 1024 chars (%d)" % len(m.group(1)))
        if len(desc) > 500: errs.append("description > 500 chars (%d)" % len(desc))
    words = len(s.split())
    if words > 700: errs.append("%d words (aim < 500, hard cap 700)" % words)
    for ref in re.findall(r"`([\w.]+\.py)` in this folder", s):
        if not os.path.exists(os.path.join(os.path.dirname(f), ref)): errs.append("missing tool " + ref)
    print(("FAIL " if errs else "ok   ") + d.ljust(36) + "%4d words" % words + ("  " + "; ".join(errs) if errs else ""))
    bad += bool(errs)
sys.exit(1 if bad else 0)
