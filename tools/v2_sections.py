# -*- coding: utf-8 -*-
"""Genera le sezioni 'v2' (fatti, galleria, passi, per chi e', dati e privacy, correlate, CTA) di una pagina prodotto.
Usato da build-facili.py (pagine generate) e da enhance-pages.py (pagine esistenti)."""
import html, json, pathlib, re
from apps_v2 import (ALT, CHIP_LINKS, COMPANY, DATA_POINT, FACTS, NAMES, OPT_OUT, RELATED, SERVICE_ROLE, SERVICES, STEPS, STORES, TAGLINE, UI2, WHO)

ROOT = pathlib.Path(__file__).resolve().parent.parent
_aegis = (ROOT / "aegis" / "index.html").read_text()
APPLE_SVG = re.search(r'(<svg viewBox="0 0 170 170".*?</svg>)', _aegis, re.S).group(1)
PLAY_SVG = re.search(r'(<svg viewBox="0 0 512 512".*?</svg>)', _aegis, re.S).group(1)
WIN_SVG = '<svg viewBox="0 0 88 88" aria-hidden="true"><path fill="#00a4ef" d="M0 12.4 35.7 7.6V42H0zM40 6.9 88 0v41.8H40zM0 46h35.7v34.4L0 75.6zM40 46h48v42L40 81.3z"/></svg>'
SHOTS = json.loads((ROOT / "tools" / "shots.json").read_text())
ICON = {"preventivi-facili": "preventivi", "rapportini-facili": "rapportini", "manutenzioni-facili": "manutenzioni", "giustafirma": "giustafirma",
        "parcella-facile": "parcella", "saltworth": "saltworth", "padel-match-manager": "padel", "aegis": "aegis", "flipeven": "flipeven"}
E = html.escape
GUIDE_FOR = {"preventivi-facili": "come-fare-un-preventivo", "rapportini-facili": "rapportino-di-cantiere", "manutenzioni-facili": ("scadenze-manutenzione-impianti", "libretto-impianto-controlli-caldaia"),
             "giustafirma": ("dichiarazione-conformita-dm-37-08", "dichiarazione-di-rispondenza-dm-37-08"), "parcella-facile": "parcella-proforma-cassa-iva-ritenuta", "saltworth": "food-cost",
             "padel-match-manager": "torneo-americano-padel", "aegis": "respirazione-box-4-7-8", "flipeven": "prezzo-minimo-rivendita"}
GUIDE_LBL = {"it": ("GUIDA PRATICA", "Leggi la guida →"), "en": ("PRACTICAL GUIDE", "Read the guide →"), "es": ("GUÍA PRÁCTICA", "Leer la guía →")}
IDX = {"it": 0, "en": 1, "es": 2}
MARK = re.compile(r"\n?[ \t]*<!-- v2:(\w+) -->.*?<!-- /v2:\1 -->\n?", re.S)


def paths(lang):
    """(up, root, prefix): dalla pagina alla cartella app, alla radice del sito, suffisso lingua degli URL."""
    return ("" if lang == "it" else "../"), ("../" if lang == "it" else "../../"), {"it": "", "en": "en/", "es": "es/"}[lang]


def wrap(name, body):
    return f"\n    <!-- v2:{name} -->\n{body}    <!-- /v2:{name} -->\n"


def store_links(slug, lang):
    s = STORES[slug]
    ios = f'https://apps.apple.com/{"it/" if lang == "it" else ""}app/id{s["ios"]}?ct=kharo23_site'
    play = f'https://play.google.com/store/apps/details?id={s["play"]}&hl={lang}&referrer=utm_source%3Dkharo23_site%26utm_medium%3Dlanding%26utm_campaign%3Ddirect' if "play" in s else None
    ms = s.get("ms", "") + {"it": "?hl=it-IT&gl=IT", "en": "?hl=en-US&gl=US", "es": "?hl=es-ES&gl=ES"}[lang] if "ms" in s else None
    return ios, play, ms


def buttons(slug, lang):
    u, (ios, play, ms) = UI2[lang], store_links(slug, lang)
    desktop = ms is not None
    out = f'''<a class="apple-store-btn" href="{E(ios, quote=True)}" target="_blank" rel="noopener noreferrer">{APPLE_SVG}<div class="btn-typography"><span class="store-tagline">{u["get"]}</span><span class="store-name">{"Mac App Store" if desktop else "App Store"}</span></div></a>
          '''
    if desktop:
        out += f'<a class="google-play-btn" href="{E(ms, quote=True)}" target="_blank" rel="noopener noreferrer">{WIN_SVG}<div class="btn-typography"><span class="store-tagline">{u["ms"]}</span><span class="store-name">Microsoft Store</span></div></a>'
    else:
        out += f'<a class="google-play-btn" href="{E(play, quote=True)}" target="_blank" rel="noopener noreferrer">{PLAY_SVG}<div class="btn-typography"><span class="store-tagline">{u["play"]}</span><span class="store-name">Google Play</span></div></a>'
    return out


def facts(slug, lang):
    items = "".join(f"<li>{E(x)}</li>" for x in FACTS[slug][lang])
    return wrap("facts", f'    <ul class="v2-facts">{items}</ul>\n')


def gallery(slug, lang):
    u, (up, root, prefix) = UI2[lang], paths(lang)
    name = NAMES[slug][IDX[lang]]
    shots = SHOTS[slug][lang]
    wide = shots and shots[0]["w"] > 700
    lis = ""
    for i, sh in enumerate(shots):
        alt = ALT.get(sh["token"], ("schermata", "screen", "pantalla"))[IDX[lang]]
        lis += f'          <li><img src="{up}shots/{lang}/{sh["file"]}" alt="{E(name)}: {E(alt)}" width="{sh["w"]}" height="{sh["h"]}" loading="lazy" decoding="async"></li>\n'
    body = f'''    <section class="section-wrapper v2-gallery{" wide" if wide else ""}" id="schermate" aria-label="{E(u["gal_t"], quote=True)}">
      <div class="container">
        <div class="section-title-area">
          <span class="section-label">{u["gal_l"]}</span>
          <h2 class="section-title">{E(u["gal_t"])}</h2>
        </div>
      </div>
      <div class="v2-shots" role="region" aria-label="{E(u["gal_aria"], quote=True)}" tabindex="0">
        <ul class="v2-shots-track">
{lis}        </ul>
      </div>
    </section>
'''
    return wrap("gallery", body)


def privacy_points(slug, lang):
    i = IDX[lang]
    pts = [DATA_POINT[slug][i]]
    svc = SERVICES.get(slug)
    if svc:
        roles = [f"{n} ({SERVICE_ROLE[n][i]})" for n in svc]
        j = {"it": " e ", "en": " and ", "es": " y "}[lang]
        lst = ", ".join(roles[:-1]) + j + roles[-1] if len(roles) > 1 else roles[0]
        t3 = {"it": f"Servizi di terze parti: {lst}. Non ricevono il contenuto che inserisci.",
              "en": f"Third-party services: {lst}. They do not receive the content you enter.",
              "es": f"Servicios de terceros: {lst}. No reciben el contenido que introduces."}[lang]
        pts.append(t3)
        if slug in OPT_OUT:
            pts.append({"it": "Le statistiche d’uso si disattivano nell’app con l’interruttore «Statistiche di utilizzo».",
                        "en": "Usage statistics can be switched off in the app with the “Usage statistics” switch.",
                        "es": "Las estadísticas de uso se desactivan en la app con el interruptor «Estadísticas de uso»."}[lang])
    else:
        pts.append({"it": "Per gli acquisti l’app usa gli store ufficiali; i dettagli sono nell’informativa sulla privacy.",
                    "en": "Purchases go through the official stores; details are in the privacy policy.",
                    "es": "Las compras pasan por las tiendas oficiales; los detalles están en la política de privacidad."}[lang])
    return pts


def steps_who_privacy(slug, lang):
    u, i = UI2[lang], IDX[lang]
    _up, _root, prefix = paths(lang)
    st = STEPS[slug][lang]
    cards = "".join(f'''          <article class="bento-card col-4 v2-step">
            <span class="feature-number">{n:02d}</span>
            <h3 class="bento-title">{E(t)}</h3>
            <p class="bento-text">{E(p)}</p>
          </article>
''' for n, (t, p) in enumerate(st, 1))
    steps = f'''    <section class="section-wrapper v2-steps" id="come-funziona">
      <div class="container">
        <div class="section-title-area">
          <span class="section-label">{u["steps_l"]}</span>
          <h2 class="section-title">{E(u["steps_t"])}</h2>
        </div>
        <div class="bento-grid">
{cards}        </div>
      </div>
    </section>
'''
    WHO_T = {'preventivi-facili': {'it': 'Per idraulici, elettricisti e artigiani che preventivano.', 'en': 'For plumbers, electricians and tradespeople who quote jobs.', 'es': 'Para fontaneros, electricistas y autónomos que hacen presupuestos.'}, 'rapportini-facili': {'it': 'Fatta per tecnici, posatori e squadre.', 'en': 'For technicians, fitters and teams who report jobs.', 'es': 'Para técnicos, instaladores y equipos que hacen partes de trabajo.'}, 'manutenzioni-facili': {'it': 'Per termoidraulici e manutentori con molte scadenze.', 'en': 'For heating engineers and maintenance technicians with many service dates.', 'es': 'Para técnicos de calefacción y mantenimiento con muchas revisiones.'}, 'giustafirma': {'it': 'Per installatori che compilano la DiCo in cantiere.', 'en': 'For installers who fill in the declaration of conformity on site.', 'es': 'Para instaladores que rellenan la declaración de conformidad en obra.'}, 'saltworth': {'it': 'Per chef, ristoratori, pizzerie e bar che controllano il food cost.', 'en': 'For chefs, restaurateurs, pizzerias and bars who watch food cost.', 'es': 'Para chefs, restauradores, pizzerías y bares que controlan el food cost.'}, 'padel-match-manager': {'it': 'Per circoli e organizzatori di tornei di padel.', 'en': 'For padel clubs and tournament organisers.', 'es': 'Para clubes y organizadores de torneos de pádel.'}, 'aegis': {'it': 'Per chi vuole fermarsi un momento, respirare e dormire meglio.', 'en': 'For anyone who wants to pause, breathe and sleep better.', 'es': 'Para quien quiere parar un momento, respirar y dormir mejor.'}, 'flipeven': {'it': 'Per chi rivende su Vinted, eBay, Wallapop e Subito.', 'en': 'For anyone reselling on Vinted, eBay, Wallapop and Subito.', 'es': 'Para quien revende en Vinted, eBay, Wallapop y Subito.'}, 'parcella-facile': {'it': 'Per geometri, architetti, ingegneri e freelance.', 'en': 'For surveyors, architects, engineers and freelancers.', 'es': 'Para aparejadores, arquitectos, ingenieros y autónomos.'}}
    PREV_VERTICALS = {0: "idraulici", 1: "elettricisti"}
    def _chip(i, x):
        if slug == "preventivi-facili" and i in PREV_VERTICALS:
            return f'<li><a href="{_up}{PREV_VERTICALS[i]}/{prefix}">{E(x)}</a></li>'
        href = CHIP_LINKS.get((slug, lang), {}).get(x)
        return f'<li><a href="{href}">{E(x)}</a></li>' if href else f"<li>{E(x)}</li>"
    chips = "".join(_chip(i, x) for i, x in enumerate(WHO[slug][lang]))
    who = f'''    <section class="container v2-who" id="per-chi">
      <span class="section-label">{u["who_l"]}</span>
      <h2 class="v2-h2">{E(WHO_T.get(slug, {}).get(lang) or u["who_t"])}</h2>
      <ul class="v2-chips">{chips}</ul>
    </section>
'''
    pts = "".join(f"<li>{E(x)}</li>" for x in privacy_points(slug, lang))
    priv = f'''    <section class="container" id="dati-e-privacy">
      <div class="product-plans v2-privacy">
        <div>
          <span class="section-label">{u["priv_l"]}</span>
          <h2>{E(u["priv_t"])}</h2>
          <a href="{STORES[slug]["privacy"]}" class="hub-link" target="_blank" rel="noopener noreferrer">{u["priv_link"]}</a>
        </div>
        <ul class="v2-checks">{pts}</ul>
      </div>
    </section>
'''
    return wrap("steps", steps + who + COMPANY.get(slug, {}).get(lang, "") + priv)


def related_cta(slug, lang):
    u, i = UI2[lang], IDX[lang]
    up, root, prefix = paths(lang)
    import guides_data
    gl, gcta = GUIDE_LBL[lang]
    _slugs = GUIDE_FOR[slug] if isinstance(GUIDE_FOR[slug], tuple) else (GUIDE_FOR[slug],)
    _items = ""
    for _gs in _slugs:
        g = guides_data.GUIDES[_gs][lang]
        _items += f'''      <a class="v2-guide" href="{root}guide/{_gs}/{prefix}">
        <span class="section-label">{gl}</span>
        <strong>{E(g["slug_title"])}</strong>
        <span>{E(g["desc"])}</span>
        <span class="v2-guide-go">{gcta}</span>
      </a>
'''
    guide = f'''    <section class="container v2-guide-wrap" id="guida">
{_items}    </section>
'''
    cards = ""
    for r in RELATED[slug]:
        cards += f'''          <a class="bento-card col-4 v2-rel" href="{root}{r}/{prefix}">
            <img src="{root}assets/app-icons/{ICON[r]}-128.webp" alt="" width="56" height="56" loading="lazy" decoding="async">
            <h3 class="bento-title">{E(NAMES[r][i])}</h3>
            <p class="bento-text">{E(TAGLINE[r][i])}</p>
            <span class="v2-rel-open">{u["rel_open"]}</span>
          </a>
'''
    rel = f'''    <section class="section-wrapper v2-related" id="altre-app">
      <div class="container">
        <div class="section-title-area">
          <span class="section-label">{u["rel_l"]}</span>
          <h2 class="section-title">{E(u["rel_t"])}</h2>
        </div>
        <div class="bento-grid">
{cards}        </div>
      </div>
    </section>
'''
    name = NAMES[slug][i]
    plat = u["plat_desktop"] if "ms" in STORES[slug] else u["plat_mobile"]
    cta = f'''    <section class="container v2-cta-wrap" id="scarica-ora">
      <div class="v2-cta">
        <span class="section-label">{u["cta_l"]}</span>
        <h2>{E(u["cta_t"].format(name=name))}</h2>
        <p>{E(u["cta_p"].format(plat=plat))}</p>
        <div class="store-buttons-container">
          {buttons(slug, lang)}
        </div>
      </div>
    </section>
'''
    return wrap("related", guide + rel + cta)


def strip(html_text):
    """Toglie i blocchi v2 gia' presenti (rigenerazione idempotente)."""
    return re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", MARK.sub("\n", html_text))


def balanced(s, start, tag="div"):
    """Indice subito dopo la chiusura del <tag> che inizia in `start`."""
    depth, pos = 0, start
    rx = re.compile(rf"<(/?){tag}\b")
    for m in rx.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s.index(">", m.start()) + 1
    raise ValueError("tag non bilanciato")
