#!/usr/bin/env python3
"""Render output/docs/preview.md into the #preview section of the draft page.

Citations like "51% chance [F1]" become <span data-fact="F1">51%</span> chance,
so they stay traceable in the source without showing brackets to fans.
The Doc Lead's file is only read, never changed. Safe to re-run.
usage: python3 output/design/tools/pull_preview.py
"""
import html, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]
md = (ROOT / "output/docs/preview.md").read_text()
page_p = ROOT / "output/design/draft/index.html"
page = page_p.read_text()

def inline(t):
    t = html.escape(t, quote=False)
    # number ... [F#]  -> wrap the nearest preceding number with the citation
    def cite(m):
        return m.group(1) + f'<span data-fact="{m.group(3)}">{m.group(2)}</span>' + m.group(4)
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"(.*?)(?<![\w\">.])(\d[\d.,]*%?)(?![^<]*</span>)([^\[<]*?)\s*\[(F\d+)\]",
                   lambda m: m.group(1) + f'<span data-fact="{m.group(4)}">{m.group(2)}</span>' + m.group(3), t, count=1)
    t = re.sub(r"\s*\[(F\d+)\]", lambda m: f'<span data-fact="{m.group(1)}"></span>', t)  # word-only facts
    return t

out, items = [], []
def flush():
    if items:
        out.append("      <ul>\n" + "".join(f"        <li>{i}</li>\n" for i in items) + "      </ul>")
        items.clear()
for row in md.splitlines():
    s = row.strip()
    if not s:
        flush(); continue
    if s.startswith("- "):
        items.append(inline(s[2:])); continue
    flush()
    if s.startswith("#"):
        out.append(f"      <h3>{inline(s.lstrip('#').strip())}</h3>")
    else:
        out.append(f"      <p>{inline(s)}</p>")
flush()
body = "\n".join(out)
start = '<div class="prose">'
i = page.index(start) + len(start)
j = page.index("</div>", i)
block = "\n      <!-- PREVIEW-COPY: rendered from output/docs/preview.md (Doc Lead) by tools/pull_preview.py -->\n" + body + "\n    "
page_p.write_text(page[:i] + block + page[j:])
print("preview copy pulled:", len(out), "blocks")
