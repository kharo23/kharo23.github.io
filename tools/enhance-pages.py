#!/usr/bin/env python3
"""Aggiunge/aggiorna le sezioni v2 (fatti, galleria, passi, per chi e', dati e privacy, app correlate, CTA) in TUTTE le pagine prodotto
(IT/EN/ES) senza toccare il resto del contenuto (demo, funzioni, prezzi, FAQ). Idempotente: rilanciabile quando cambiano i dati.
Uso dalla radice del repo, dopo build-shots.py e build-facili.py:  python3 tools/enhance-pages.py"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from demos_v2 import DEMOS, demo_block
from v2_sections import ROOT, SHOTS, STORES, balanced, facts, wrap, gallery, related_cta, steps_who_privacy, strip

FEAT = re.compile(r'<section class="section-wrapper" id="(?:funzionalita|features|funciones|bento-features)">')
PLANS = re.compile(r'<section class="(?:container|section-wrapper)" id="(?:piani|plans|planes|prezzi)">')
SLUGS = ["preventivi-facili", "rapportini-facili", "manutenzioni-facili", "giustafirma", "parcella-facile", "saltworth", "padel-match-manager", "aegis", "flipeven"]


def set_screenshots(s, slug, lang):
    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if d.get("@type") != "SoftwareApplication":
            return m.group(0)
        pre = {"it": "", "en": "en/", "es": "es/"}[lang]
        st = STORES[slug]
        if "play" in st:  # app mobile: sempre iOS + Android, con i due link ufficiali
            d["operatingSystem"] = "iOS, Android"
            d["installUrl"] = f"https://play.google.com/store/apps/details?id={st['play']}"
        d["screenshot"] = [f"https://kharonte.dev/{slug}/shots/{lang}/{x['file']}" for x in SHOTS[slug][lang]]
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + "\n  </script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)


def enhance(slug, lang):
    path = ROOT / slug / ("index.html" if lang == "it" else f"{lang}/index.html")
    s = strip(path.read_text())
    # 1. fatti sotto i pulsanti dell'hero
    i = s.index('<div class="store-buttons-container">'); j = balanced(s, i)
    s = s[:j] + facts(slug, lang) + s[j:]
    # 2. galleria prima delle funzioni, passi/per chi/privacy prima dei piani, correlate+CTA a fine pagina
    mf, mp = FEAT.search(s), PLANS.search(s)
    assert mf and mp and "</main>" in s, (slug, lang)
    s = s[:mp.start()] + steps_who_privacy(slug, lang).lstrip("\n") + "\n    " + s[mp.start():]
    if slug in DEMOS:
        s = s[:mf.start()] + wrap('demo', demo_block(slug, lang, '../' if lang == 'it' else '../../')) + s[mf.start():]
        mf = FEAT.search(s)
    s = s[:mf.start()] + gallery(slug, lang).lstrip("\n") + "\n    " + s[mf.start():]
    s = s.replace("</main>", related_cta(slug, lang).lstrip("\n") + "  </main>", 1)
    s = set_screenshots(s, slug, lang)
    path.write_text(s)


if __name__ == "__main__":
    for slug in SLUGS:
        for lang in ("it", "en", "es"):
            enhance(slug, lang)
        print("ok", slug)
