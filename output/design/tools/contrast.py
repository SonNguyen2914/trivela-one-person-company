#!/usr/bin/env python3
"""WCAG contrast ratios for TRIVELA tokens, read from design/tokens.css.
rgba() tokens are blended over the background they sit on.
usage: python3 output/design/tools/contrast.py
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]
css = (ROOT / "design/tokens.css").read_text()
tok = {}
for k, v in re.findall(r"--([\w-]+):\s*([^;]+);", css):
    v = v.strip()
    if v.startswith("#"):
        tok[k] = (tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)), 1.0)
    elif v.startswith("rgba"):
        r, g, b, a = [float(x) for x in re.findall(r"[\d.]+", v)]
        tok[k] = ((r, g, b), a)

def solid(name, over):
    (c, a), base = tok[name], solid(over, None)[0] if over else None
    if a < 1:
        c = tuple(a * x + (1 - a) * y for x, y in zip(c, base))
    return c, 1.0

def lum(c):
    c = [x / 255 for x in c]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def ratio(fg, bg, bg_under=None):
    b = solid(bg, bg_under)[0]
    f = tok[fg][0] if tok[fg][1] == 1 else tuple(tok[fg][1] * x + (1 - tok[fg][1]) * y for x, y in zip(tok[fg][0], b))
    a, c = lum(f), lum(b)
    return (max(a, c) + 0.05) / (min(a, c) + 0.05)

ROWS = [
    # element, token, background
    ("candidate Everton fill", "loss-square", "surface"), ("candidate Everton fill", "loss-square", "raised"),
    ("candidate Everton fill", "ink-hi", "surface"), ("candidate Everton fill", "ink-hi", "raised"),
    ("candidate Everton fill", "ink-mid", "surface"), ("candidate Everton fill", "ink-low", "surface"),
    (".seg-home bar", "accent", "surface"), (".seg-draw bar", "ink-faint", "surface"), (".seg-away bar (new)", "ink-hi", "surface"),
    (".sw-home swatch", "accent", "surface"), (".sw-home swatch", "accent", "raised"),
    (".sw-away swatch (new)", "ink-hi", "surface"), (".sw-away swatch (new)", "ink-hi", "raised"),
    (".res-w badge", "up", "raised"), (".res-d badge", "ink-faint", "raised"), (".res-l badge", "neg", "raised"),
    ("segment vs segment: home|draw", "accent", "ink-faint"), ("segment vs segment: draw|away (old)", "ink-faint", "loss-square"),
    ("segment vs segment: draw|away (new)", "ink-faint", "ink-hi"), ("segment vs segment: draw|away (ink-mid)", "ink-faint", "ink-mid"),
    ("segment vs segment: draw|away (ink-low)", "ink-faint", "ink-low"),
    ("card border --line", "--line", "bg"), ("outlook border --accent-dim", "accent-dim", "bg"), ("list divider --line", "--line", "raised"),
    ("card fill: surface vs page", "surface", "bg"), ("card fill: raised vs surface", "raised", "surface"),
]
for name, fg, bg in ROWS:
    print(f"{name:42} {fg:12} on {bg:12} {ratio(fg.lstrip('-'), bg):5.2f}")
