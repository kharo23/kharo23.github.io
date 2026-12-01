#!/usr/bin/env python3
"""Aggiorna <lastmod> del sitemap con la data reale dell'ultima modifica di ogni pagina:
ultimo commit che ha toccato il file (git log) oppure oggi se il file ha modifiche non ancora committate.
Google ignora lastmod se non e' affidabile: non impostarlo in blocco. Uso dalla radice del repo: python3 tools/update-lastmod.py"""
import datetime
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://kharonte.dev'
TODAY = datetime.date.today().isoformat()


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


dirty = {l[3:].strip().strip('"') for l in git('status', '--porcelain').splitlines()}
sm = (ROOT / 'sitemap.xml').read_text()
changed = 0


def fix(m):
    global changed
    loc = m.group(2)
    p = loc.replace(BASE, '').lstrip('/')
    f = p + 'index.html' if (p == '' or p.endswith('/')) else p
    if not (ROOT / f).exists():
        return m.group(0)
    when = TODAY if f in dirty else (git('log', '-1', '--format=%cs', '--', f) or TODAY)
    if when != m.group(4):
        changed += 1
    return m.group(1) + loc + m.group(3) + when + m.group(5)


sm2 = re.sub(r'(<loc>)([^<]+)(</loc>\s*<lastmod>)([^<]+)(</lastmod>)', fix, sm)
(ROOT / 'sitemap.xml').write_text(sm2)
print('lastmod aggiornati:', changed)
