#!/usr/bin/env python3
"""Objective checks for the match page (the Reviewer runs this; CI-style).

  1. <html lang>, <meta name="viewport">, and the exact <title>
  2. exactly one <h1>; heading levels never skip (h2 -> h4)
  3. no external URLs (http/https, //cdn) anywhere: the page is self-contained
  4. every colour literal in the page comes from design/tokens.css
  5. the six required sections appear in order (by their ids)

usage: python3 scripts/check_page.py output/design/draft/index.html
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = "TRIVELA · Arsenal vs Everton preview"
SECTIONS = ["header", "outlook", "key-numbers", "form", "preview", "data-note"]
tokens = (ROOT / "design/tokens.css").read_text().lower()
allowed = set(re.findall(r"#[0-9a-f]{3,8}\b", tokens)) | set(re.sub(r"\s", "", x) for x in re.findall(r"rgba?\([^)]*\)", tokens))

page = pathlib.Path(sys.argv[1]).read_text()
low = page.lower()
fails = []
if not re.search(r"<html[^>]*\blang=", low): fails.append("missing <html lang>")
if 'name="viewport"' not in low: fails.append("missing viewport meta (phone layout)")
m = re.search(r"<title>(.*?)</title>", page, re.S)
if not m or m.group(1).strip().replace("&middot;", "·") != TITLE: fails.append(f"title must be exactly '{TITLE}'")
h = [int(x) for x in re.findall(r"<h([1-6])\b", low)]
if h.count(1) != 1: fails.append(f"needs exactly one <h1> (found {h.count(1)})")
for a, b in zip(h, h[1:]):
    if b > a + 1: fails.append(f"heading level skips from h{a} to h{b}"); break
for u in re.findall(r"(?:https?:)?//[\w.-]+\.[a-z]{2,}[^\s\"')]*", page):
    fails.append(f"external URL: {u[:60]}")
for c in set(re.findall(r"#[0-9a-f]{3,8}\b", low)):
    if c not in allowed: fails.append(f"colour {c} is not a token (use var(--...))")
for c in set(re.sub(r"\s", "", x) for x in re.findall(r"rgba?\([^)]*\)", low)):
    if c not in allowed: fails.append(f"colour {c} is not a token (use var(--...))")
pos = [low.find(f'id="{s}"') for s in SECTIONS]
missing = [s for s, p in zip(SECTIONS, pos) if p < 0]
if missing: fails.append(f"missing section ids: {', '.join(missing)}")
elif pos != sorted(pos): fails.append("sections out of order (expected " + " > ".join(SECTIONS) + ")")
for f in fails: print("FAIL", f)
print("page checks: PASS" if not fails else f"page checks: {len(fails)} failed")
sys.exit(1 if fails else 0)
