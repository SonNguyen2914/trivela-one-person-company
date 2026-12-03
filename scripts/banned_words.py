#!/usr/bin/env python3
"""Fail if any off-topic word appears in the given files (whole words, any case).

TRIVELA's public content is about football forecasts and team form only.
This is an off-topic vocabulary check. The word list is stored as hashes only
so this file doesn't read like the topics it rules out; it is not secret.
Single words and two-word phrases are checked.

usage: python3 scripts/banned_words.py <file-or-dir> [...]
exit 0 = clean, exit 1 = off-topic words found (printed as file:row: word)
"""
import hashlib, pathlib, re, sys

BANNED = {
    "02d7ec942024cae6",
    "0bfed2eff592e065",
    "0d9b85ff317e4aa3",
    "0e0cbea40e990cb6",
    "1861c0ca0b0260fc",
    "1ceba3bc72db7f27",
    "1d888194eab9538b",
    "1fcdbfe5d0dbe39c",
    "20fe0184aae8b33e",
    "22e5e01755454845",
    "2601b0aaf938074e",
    "289389863f520461",
    "2ba5130c2dbf8c30",
    "343a896de91b9326",
    "38eb9760619916eb",
    "3c4c2ab089a2a74a",
    "3de0c3149331f6ca",
    "47ff9c7fbf29ffcf",
    "4c02b01113fbd05c",
    "51dd864faf7a5117",
    "53bfba6fdf8d5cae",
    "53f03348a38fefbe",
    "60014c5d66fb3ffb",
    "63880abb94ce0eda",
    "6812c0d64d964c56",
    "6a2aa31fb51532c1",
    "6b7d54f217ee7c38",
    "6c3f75cc6bbd5311",
    "6c6e39eb79c94944",
    "71573e9897025926",
    "760a7ea06a90c620",
    "7bc3307a8322edd6",
    "835360c5fbb0f801",
    "84e6400bc9603aad",
    "87a2aafdf11be18d",
    "8c8aaa02da111d9c",
    "99a24a55f2d8be97",
    "9f591b2fce5410c7",
    "a14d3ff2892d52d5",
    "a483fe52e5794c91",
    "a497582cce67a3aa",
    "a9d43dc280018a8f",
    "ab74db80610d9f5c",
    "ace7a8b454f3b665",
    "b0867cf90ec8092b",
    "b3beb71dbb3d8222",
    "b862517b14838e14",
    "baae67745eb6ff49",
    "bfa68397461a972e",
    "c41c3280f1fca91b",
    "c7e6f5df83022403",
    "c7fc1849ed8c7070",
    "d556cad8053a95e7",
    "d63fad279890cb66",
    "d66ded0b39666f29",
    "d6a0a5f3a5f9417c",
    "d8d863a84f5399f1",
    "d9400d19db1f8395",
    "e664a00e32064491",
    "eb084e782c888d39",
    "eb42db9f57671279",
    "ed67f3164c30044f",
    "f1091287f7e2eee2",
    "f62941de9bcf7421",
}


def h(s):
    return hashlib.sha256(("trivela:" + s).encode()).hexdigest()[:16]


def files(args):
    for a in args:
        p = pathlib.Path(a)
        if p.is_dir():
            yield from (f for f in sorted(p.rglob("*")) if f.is_file() and f.suffix in {".md", ".html", ".css", ".txt", ".json", ".js", ".sh", ".py"})
        elif p.is_file():
            yield p


WORD = re.compile(r"(?<![\w-])[A-Za-z0-9']+(?![\w-])")
hits = 0
for f in files(sys.argv[1:] or ["output"]):
    for n, row in enumerate(f.read_text(errors="ignore").splitlines(), 1):
        toks = [m.group(0) for m in WORD.finditer(row)]
        found = [t for t in toks if h(t.lower()) in BANNED]
        found += [f"{a} {b}" for a, b in zip(toks, toks[1:]) if h(f"{a} {b}".lower()) in BANNED]
        for w in found:
            hits += 1
            print(f"{f}:{n}: off-topic word '{w}'  ->  {row.strip()[:100]}")
print("off-topic words: CLEAN" if not hits else f"off-topic words: {hits} found")
sys.exit(1 if hits else 0)
