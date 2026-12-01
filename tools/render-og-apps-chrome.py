#!/usr/bin/env python3
"""Immagini social (assets/og/<slug>-<lingua>.jpg) di Rapportini, Manutenzioni e Giustafirma con Chrome headless
(alternativa a render-og-apps.py quando Playwright non e' installato). Legge i file locali (file://), nessun server.
Uso dalla radice del repo: python3 tools/render-og-apps-chrome.py"""
import html, os, pathlib, re, subprocess, tempfile, urllib.parse
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
APPS = {'rapportini-facili': ('Rapportini Facili', '#14b8a6'), 'manutenzioni-facili': ('Manutenzioni Facili', '#f59e0b'),
        'giustafirma': ('Giustafirma', '#60a5fa'), 'parcella-facile': ('Parcella Facile', '#fb923c')}
os.chdir(ROOT)
for slug, (name, ac) in APPS.items():
    for lang in ('it', 'en', 'es'):
        path = f'{slug}/index.html' if lang == 'it' else f'{slug}/{lang}/index.html'
        s = open(path).read()
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)
        h1 = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<br\s*/?>', ' ', h1))).split())
        q = dict(nm=name, ac=ac, ic=f'../{slug}/icon.png', sh=f'../{slug}/screenshot-{lang}.webp', h=h1)
        if slug == 'parcella-facile': q.update(wide='1', plat='Mac · Windows')
        out = f'assets/og/{slug}-{lang}.jpg'
        png = tempfile.mktemp(suffix='.png')
        url = (ROOT / 'tools' / 'og-app.html').as_uri() + '?' + urllib.parse.urlencode(q)
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                        '--window-size=1200,630', '--virtual-time-budget=4000', f'--screenshot={png}', url],
                       check=True, capture_output=True)
        Image.open(png).convert('RGB').resize((1200, 630)).save(out, quality=86)
        os.remove(png)
        print('ok', out)
