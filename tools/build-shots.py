#!/usr/bin/env python3
"""Prepara le gallerie di screenshot reali (webp) per le pagine prodotto: <app>/shots/<lingua>/NN.webp + shots.json.
Fonte: le schermate pubblicate sugli store nei repository delle app. Esclude paywall, iPad e immagini non pubblicabili.
Uso dalla radice del repo: python3 tools/build-shots.py"""
import json, os, pathlib, re
from PIL import Image
W = pathlib.Path('/Users/davide/Documents/workspace-personal-project')
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = {
 'preventivi-facili': 'preventivi-facili/fastlane/ios_screenshots', 'rapportini-facili': 'rapportini-facili/fastlane/ios_screenshots',
 'manutenzioni-facili': 'manutenzioni-facili/fastlane/ios_screenshots', 'giustafirma': 'dico-facile/fastlane/ios_screenshots',
 'saltworth': 'food-cost-pro/ios/fastlane/screenshots', 'padel-match-manager': 'padel-match-manager/ios/fastlane/screenshots',
 'aegis': 'mindfulness/ios/fastlane/screenshots', 'flipeven': 'flipeven/ios/fastlane/screenshots',
}
LOC = {'it': ['it'], 'en': ['en-US', 'en-GB'], 'es': ['es-ES', 'en-US']}
BAD = re.compile(r'paywall|ipad|NON_USARE|iban', re.I)
out = {}
for slug, src in list(SRC.items()) + [('parcella-facile', None)]:
    out[slug] = {}
    for lang in ('it', 'en', 'es'):
        if slug == 'parcella-facile':
            d = W / 'parcella-facile/store/macos' / ('screenshots' if lang == 'it' else 'screenshots_en'); width = 1000
        else:
            d = next((W / src / l for l in LOC[lang] if (W / src / l).is_dir()), None); width = 560
        files = sorted(f for f in os.listdir(d) if f.lower().endswith('.png') and not BAD.search(f))
        dst = ROOT / slug / 'shots' / lang; dst.mkdir(parents=True, exist_ok=True)
        for old in dst.glob('[0-9][0-9].webp'): old.unlink()  # le immagini aggiunte a mano restano
        names = []
        for i, f in enumerate(files, 1):
            im = Image.open(d / f).convert('RGB'); h = round(im.height * width / im.width)
            im.resize((width, h), Image.LANCZOS).save(dst / f'{i:02d}.webp', 'WEBP', quality=78, method=6)
            names.append({'file': f'{i:02d}.webp', 'token': re.sub(r'^\d+_', '', f[:-4]), 'w': width, 'h': h})
        if (dst / 'pdf-firma.webp').exists():  # aggiunta a mano: resta seconda in galleria
            w, h = Image.open(dst / 'pdf-firma.webp').size
            names.insert(1, {'file': 'pdf-firma.webp', 'token': 'pdf_firma', 'w': w, 'h': h})
        out[slug][lang] = names
        print(slug, lang, len(names), sum(os.path.getsize(dst / n['file']) for n in names) // 1024, 'KB')
json.dump(out, open(ROOT / 'tools' / 'shots.json', 'w'), indent=1)
