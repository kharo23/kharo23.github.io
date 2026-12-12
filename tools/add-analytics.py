#!/usr/bin/env python3
"""Misura delle visite senza cookie con Umami Cloud (piano gratuito) e dei clic sui pulsanti degli store, dei PDF e del modulo contatti.
Legge tools/analytics.json: finche' 'umami_website_id' e' vuoto non viene inserito nessuno script (gli attributi data-umami-event sui link sono inerti).
Idempotente. Dopo tutti i generatori e add-lang-auto.py:  python3 tools/add-analytics.py
Eventi: store_click (store, app), pdf_download (file), contact_submit, contact_mailto."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from apps_v2 import STORES
CFG = json.loads((ROOT / "tools" / "analytics.json").read_text())
APP_BY_IOS = {v["ios"]: k for k, v in STORES.items() if "ios" in v}
APP_BY_PLAY = {v["play"]: k for k, v in STORES.items() if "play" in v}
APP_BY_PLAY["com.kharonte.wynd"] = "wynd"; APP_BY_IOS["6841507800"] = "wynd"
LINK = re.compile(r'<a ([^>]*?href="(https://(?:apps\.apple\.com|play\.google\.com|apps\.microsoft\.com)[^"]*)"[^>]*)>')


def store_attrs(href):
    if "apps.apple.com" in href:
        store = "app_store"; m = re.search(r"id(\d{6,})", href); app = APP_BY_IOS.get(m.group(1), "other") if m else "other"
    elif "play.google.com" in href:
        store = "google_play"; m = re.search(r"id=([\w.]+)", href); app = APP_BY_PLAY.get(m.group(1), "other") if m else "other"
    else:
        store = "microsoft_store"; app = "parcella-facile"
    return f'data-umami-event="store_click" data-umami-event-store="{store}" data-umami-event-app="{app}"'


def process(s):
    s = LINK.sub(lambda m: m.group(0) if "data-umami-event" in m.group(1) else f'<a {m.group(1)} {store_attrs(m.group(2))}>', s)
    s = re.sub(r'<a (class="guide-dl" href="([^"]*)" download)>', lambda m: f'<a {m.group(1)} data-umami-event="pdf_download" data-umami-event-file="{m.group(2).rsplit("/", 1)[-1]}">', s)
    s = re.sub(r'<button class="cta-btn-primary" type="submit"', r'<button class="cta-btn-primary" type="submit" data-umami-event="contact_submit"', s) if 'data-umami-event="contact_submit"' not in s else s
    s = re.sub(r'<a class="(cta-btn-primary|btn solid)" href="(mailto:kharonte\.appdev@gmail\.com[^"]*)"(?! data-umami)', r'<a class="\1" href="\2" data-umami-event="contact_mailto"', s)
    wid = CFG.get("umami_website_id", "").strip()
    if wid and "data-website-id" not in s and "</head>" in s:
        tag = f'  <script defer src="{CFG["umami_script"]}" data-website-id="{wid}" data-domains="{CFG["domains"]}" data-do-not-track="true"></script>\n'
        s = s.replace("</head>", tag + "</head>", 1)
    return s


n = 0
for p in ROOT.rglob("*.html"):
    rel = p.relative_to(ROOT).parts
    if rel[0] in ("tmp", "docs", "tools", "node_modules") or p.name.startswith("google"): continue
    s = p.read_text(encoding="utf-8"); t = process(s)
    if t != s: p.write_text(t, encoding="utf-8"); n += 1
print("pagine aggiornate:", n, "| script Umami:", "attivo" if CFG.get("umami_website_id", "").strip() else "NON attivo (manca l'ID)")
