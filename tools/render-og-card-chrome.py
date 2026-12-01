#!/usr/bin/env python3
"""Immagini social della home (assets/og-card-<lingua>.jpg) con Chrome headless e file locali (nessun server).
Uso dalla radice del repo: python3 tools/render-og-card-chrome.py"""
import os, pathlib, subprocess, tempfile
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent; os.chdir(ROOT)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for lang in ('it', 'en', 'es'):
    png = tempfile.mktemp(suffix='.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1200,630',
                    '--virtual-time-budget=4000', f'--screenshot={png}', (ROOT / 'tools' / 'og-card.html').as_uri() + f'?lang={lang}'], check=True, capture_output=True)
    Image.open(png).convert('RGB').resize((1200, 630)).save(f'assets/og-card-{lang}.jpg', quality=88); os.remove(png); print('ok', lang)
