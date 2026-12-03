#!/usr/bin/env python3
"""Readability checks for fan-facing text (markdown).

Rules (from the Doc Lead's quality bar):
  1. At most 4 numbers in any one paragraph (fans skim; number walls lose them).
  2. Average sentence length of the body is at most 20 words.
  3. Numbers use the fact sheet's `say as` form (e.g. 1.05, not 1.045).
  4. No 4-word phrase repeated in the body.

usage: python3 scripts/readability.py output/docs/preview.md
exit 0 = pass, exit 1 = problems listed
"""
import collections, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
facts = {f["id"]: f for f in json.load(open(ROOT / "input/factsheet.json"))["facts"]}
NUM = re.compile(r"(?<![\w.\[F])\d+(?:[.,]\d+)*%?")
problems = []
for arg in sys.argv[1:]:
    text = pathlib.Path(arg).read_text()
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip() and not p.lstrip().startswith(("#", "-", "*"))]
    body = " ".join(paras)
    for i, p in enumerate(paras, 1):
        nums = NUM.findall(re.sub(r"\[F\d+\]", "", p))
        if len(nums) > 4:
            problems.append(f"{arg}: paragraph {i} has {len(nums)} numbers (max 4): {' '.join(nums)}")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\[F\d+\]", "", body)) if s.strip()]
    if sentences:
        avg = sum(len(s.split()) for s in sentences) / len(sentences)
        if avg > 20:
            problems.append(f"{arg}: average sentence length {avg:.1f} words (max 20)")
    for m in re.finditer(r"(\d+(?:\.\d+)?%?)\s*\[(F\d+)\]", text):
        f = facts.get(m.group(2))
        if f and m.group(1) != f["say_as"]:
            problems.append(f"{arg}: {m.group(1)} [{m.group(2)}] should be written as {f['say_as']}")
    words = re.findall(r"[a-z']+", re.sub(r"\[F\d+\]", "", body.lower()))
    grams = collections.Counter(" ".join(words[i:i + 4]) for i in range(len(words) - 3))
    for g, c in grams.items():
        if c > 1:
            problems.append(f"{arg}: phrase repeated {c}x: \"{g}\"")
for p in problems:
    print(p)
print("readability: PASS" if not problems else f"readability: {len(problems)} problems")
sys.exit(1 if problems else 0)
