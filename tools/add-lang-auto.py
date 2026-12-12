#!/usr/bin/env python3
"""Inserisce lang-auto.js nell'<head> di tutte le pagine che hanno versioni in altre lingue (link hreflang). Idempotente.
Uso dalla radice, dopo i generatori:  python3 tools/add-lang-auto.py"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
TAG = '  <script src="/lang-auto.js"></script>\n'
n = 0
for p in ROOT.rglob("*.html"):
    rel = p.relative_to(ROOT).parts
    if rel[0] in ("tmp", "docs", "tools", "node_modules") or p.name.startswith("google"): continue
    s = p.read_text(encoding="utf-8")
    if 'rel="alternate" hreflang=' not in s or "lang-auto.js" in s or "</head>" not in s: continue
    p.write_text(s.replace("</head>", TAG + "</head>", 1), encoding="utf-8"); n += 1
print("pagine aggiornate:", n)
