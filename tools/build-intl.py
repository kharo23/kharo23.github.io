#!/usr/bin/env python3
"""Lingue aggiuntive del sito (fr, de, pt): genera le pagine app che esistono davvero in quella lingua (Saltworth fr/de/pt, Padel fr/de,
Wynd fr/de) e una home per lingua, poi estende selettori di lingua e hreflang delle pagine it/en/es dello stesso gruppo.
Idempotente. Uso dalla radice del repo, DOPO build-home.py e build-wynd.py:  python3 tools/build-intl.py
Testi in tools/intl_data.py. Le app non disponibili in quella lingua rimandano alla scheda inglese."""
import html, importlib.util, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import intl_data as D
spec = importlib.util.spec_from_file_location("bf", ROOT / "tools" / "build-facili.py"); bf = importlib.util.module_from_spec(spec); spec.loader.exec_module(bf)
E = html.escape
BASE = "https://kharonte.dev"
ALL_APPS = ["preventivi-facili", "rapportini-facili", "manutenzioni-facili", "giustafirma", "saltworth", "padel-match-manager", "aegis", "flipeven", "wynd", "parcella-facile"]
NAMES = {"preventivi-facili": "Preventivi Facili", "rapportini-facili": "Work Orders (Rapportini Facili)", "manutenzioni-facili": "Maintenance (Manutenzioni Facili)", "giustafirma": "Giustafirma",
         "saltworth": "Saltworth", "padel-match-manager": "Padel Match Manager", "aegis": "Aegis", "flipeven": "FlipEven", "wynd": "Wynd", "parcella-facile": "Parcella Facile"}
ICONS = {"preventivi-facili": "preventivi-128.webp", "rapportini-facili": "rapportini-128.webp", "manutenzioni-facili": "manutenzioni-128.webp", "giustafirma": "giustafirma-128.webp", "saltworth": "saltworth-128.webp",
         "padel-match-manager": "padel-128.webp", "aegis": "aegis-128.webp", "flipeven": "flipeven-128.webp", "wynd": "wynd-128.webp", "parcella-facile": "parcella-128.webp"}
BASE_LANGS = ["it", "en", "es"]
HOME_LABEL = {"fr": "Accueil", "de": "Startseite", "pt": "Início"}
GL = {"fr": "Guides pratiques : food cost et tournois de padel", "de": "Praktische Ratgeber: Wareneinsatz und Padel-Turniere", "pt": "Guias práticos: custo dos pratos"}


def langs_for(slug):  # lingue esistenti per un gruppo (slug None = home)
    return BASE_LANGS + (D.APPS[slug]["langs"] if slug in D.APPS else ["fr", "de", "pt"])


def url(slug, lang):
    p = ("" if slug is None else slug + "/") + ("" if lang == "it" else lang + "/")
    return f"{BASE}/{p}"


def hreflang_block(slug):
    ls = langs_for(slug)
    rows = [f'  <link rel="alternate" hreflang="{l}" href="{url(slug, l)}">' for l in ls] + [f'  <link rel="alternate" hreflang="x-default" href="{url(slug, "it")}">']
    return "\n".join(rows) + "\n"


def rel(slug, frm, to):  # percorso relativo dalla cartella della pagina (frm) a quella della lingua (to)
    def d(l): return "" if l == "it" else l
    if slug is None:
        a = {"it": "./", "en": "./en/", "es": "./es/"}.get(to, f"./{to}/") if frm == "it" else ("../" if to == "it" else (f"../{to}/" if to != frm else "./"))
        return a
    if frm == "it": return "./" if to == "it" else f"./{to}/"
    return "../" if to == "it" else ("./" if to == frm else f"../{to}/")


def switcher_app(slug, cur):
    return "\n".join(f'          <a href="{rel(slug, cur, l)}" class="lang-link{" active" if l == cur else ""}"' + (' aria-current="page"' if l == cur else "") + f'>{l.upper()}</a>' for l in langs_for(slug)) + "\n        "


def switcher_home(cur):
    return "".join(f'<a href="{rel(None, cur, l)}"' + (' class="on" aria-current="page"' if l == cur else "") + f'>{l.upper()}</a>' for l in langs_for(None))


def extend(path, slug, cur):
    """Estende hreflang e selettori di lingua di una pagina esistente (it/en/es) o appena generata."""
    s = path.read_text(encoding="utf-8"); o = s
    s = re.sub(r'(?:  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n)+', hreflang_block(slug), s, count=1)
    if slug is None:
        s = re.sub(r'(<div class="lang"[^>]*>)(.*?)(</div>)', lambda m: m.group(1) + switcher_home(cur) + m.group(3), s, count=1, flags=re.S)
    else:
        s = re.sub(r'(<div class="lang-switch"[^>]*>)(.*?)(</div>)', lambda m: m.group(1) + "\n" + switcher_app(slug, cur) + m.group(3), s, flags=re.S)
    if s != o: path.write_text(s, encoding="utf-8")


def nbsp_fr(s):
    """Tipografia francese: spazio non separabile prima di : ; ! ? e dentro « » (solo nei nodi di testo)."""
    def fix(m):
        t = re.sub(r"(?<=\S) ([:;!?])", "\u00a0\\1", m.group(2))
        t = t.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
        return m.group(1) + t + m.group(3)
    return re.sub(r"(>)([^<>]*)(<)", fix, s)


def studio_base(s):
    """Da pagina Wynd a modello neutro: senza preload e logo di Wynd; nel footer il link a Wynd va alla sua scheda."""
    s = re.sub(r'  <link rel="preload"[^>]*>\n', "", s)
    s = s.replace("/assets/app-icons/wynd-128.webp", "/assets/studio-icon.png")
    return s.replace('<li><a href="./">Wynd</a></li>', '<li><a href="../../wynd/en/">Wynd</a></li>')


def preload(s, hero):
    if 'rel="preload"' in s: return s
    pre = '  <link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>\n  <link rel="preload" href="/assets/fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>\n'
    if hero: pre += f'  <link rel="preload" as="image" href="{hero}">\n'
    i = s.index('  <link rel="stylesheet"'); return s[:i] + pre + s[i:]


def app_page(slug, lang):
    a = D.APPS[slug]; t = D.T[(slug, lang)]; u = D.UI[lang]
    bf.UI["en"] = u
    bf.APPS[slug] = dict(name=a["name"], cls=a["cls"], accent=a["accent"], category=a["category"], ios=a["ios"], appid=a["appid"], play=a["play"] or "none", privacy=a["privacy"], support=a["support"], en=t)
    if slug not in [x[0] for x in bf.OTHERS]: bf.OTHERS.append((slug, a["name"]))
    s = bf.page(slug, "en")
    s = s.replace('<html lang="en">', f'<html lang="{lang}">')
    s = s.replace(f"{BASE}/{slug}/en/", url(slug, lang))
    s = re.sub(r'(?:  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n)+', hreflang_block(slug), s, count=1)
    s = s.replace('content="en_US"', f'content="{u["locale"]}"').replace('"inLanguage": "en"', f'"inLanguage": "{lang}"')
    s = s.replace(f"hl=en&", f"hl={lang}&").replace("hl=en-US", f"hl={lang}")
    s = re.sub(r'(<div class="lang-switch"[^>]*>)(.*?)(</div>)', lambda m: m.group(1) + "\n" + switcher_app(slug, lang) + m.group(3), s, flags=re.S)
    s = s.replace('href="../../en/"', f'href="../../{lang}/"')
    # link alle altre app: scheda nella stessa lingua se esiste, altrimenti inglese
    for o in ALL_APPS:
        if o == slug: continue
        target = lang if (o in D.APPS and lang in D.APPS[o]["langs"]) else "en"
        s = s.replace(f'href="../../{o}/en/"', f'href="../../{o}/{target}/"')
    s = re.sub(r'src="[^"]*icon\.png"', f'src="/assets/app-icons/{a["icon"]}"', s)
    if not a["play"]:
        s = re.sub(r'<a class="google-play-btn".*?</a>\s*', "", s, flags=re.S)
        def ld(m):
            d = json.loads(m.group(1))
            if d.get("@type") == "SoftwareApplication": d["operatingSystem"] = "iOS"; d.pop("installUrl", None)
            return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n  </script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)
    m = re.search(r'class="hero-screenshot[^"]*" src="([^"]+)"', s)
    s = preload(s, m.group(1) if m else None)
    s = s.replace('"name": "Home"', f'"name": "{HOME_LABEL[lang]}"')
    s = s.replace("products.css?v=20261212x", "products.css?v=20261212x")
    if lang == "fr": s = nbsp_fr(s)
    out = ROOT / slug / lang / "index.html"; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding="utf-8"); return out


def home_page(lang):
    h = D.HOME[lang]; u = D.UI[lang]
    D.APPS["wynd"]["play"]  # noqa
    bf.UI["en"] = u
    base = D.T[("wynd", "fr" if lang != "de" else "de")]
    bf.APPS["wynd"] = dict(name="Wynd", cls="wynd", accent="#ff5a1f", category="BusinessApplication", ios=D.APPS["wynd"]["ios"], appid=D.APPS["wynd"]["appid"], play="none", privacy=D.APPS["wynd"]["privacy"], support=D.APPS["wynd"]["support"], en=base)
    s = studio_base(bf.page("wynd", "en"))
    if lang in D.APPS["wynd"]["langs"]: s = s.replace('href="../../wynd/en/">Wynd<', f'href="../../wynd/{lang}/">Wynd<')
    s = s.replace('<html lang="en">', f'<html lang="{lang}">')
    s = s.replace('"../../', '"../')                       # dalla cartella /xx/ alla radice
    s = s.replace(f"{BASE}/wynd/en/", url(None, lang)).replace("../icon.png", "/assets/studio-icon.png")
    s = re.sub(r'(?:  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n)+', hreflang_block(None), s, count=1)
    s = re.sub(r"<title>.*?</title>", f"<title>{E(h['title'])}</title>", s, count=1)
    for pat, val in ((r'(name="description" content=")[^"]*', h["desc"]), (r'(property="og:description" content=")[^"]*', h["desc"]), (r'(name="twitter:description" content=")[^"]*', h["desc"]),
                     (r'(property="og:title" content=")[^"]*', h["title"]), (r'(name="twitter:title" content=")[^"]*', h["title"])):
        s = re.sub(pat, lambda m, v=val: m.group(1) + E(v, quote=True), s, count=1)
    s = s.replace('content="en_US"', f'content="{u["locale"]}"').replace("assets/og/wynd-en.jpg", "assets/og-card-en.jpg")
    s = s.replace('property="og:site_name" content="Wynd"', 'property="og:site_name" content="Kharonte Studio"')
    s = re.sub(r'(og:image:alt" content=")[^"]*', lambda m: m.group(1) + E(h["h1a"] + " " + h["h1b"], quote=True), s)
    s = re.sub(r'(twitter:image:alt" content=")[^"]*', lambda m: m.group(1) + E(h["h1a"] + " " + h["h1b"], quote=True), s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", s, flags=re.S)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": url(None, lang) + "#webpage", "url": url(None, lang), "name": h["title"], "description": h["desc"], "inLanguage": lang,
          "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#org"}}
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": h["sec_t"], "itemListElement": [{"@type": "ListItem", "position": i, "name": NAMES[x], "url": url(x, lang if (x in D.APPS and lang in D.APPS[x]["langs"]) else "en")} for i, x in enumerate(ALL_APPS, 1)]}
    s = s.replace("</head>", "".join('  <script type="application/ld+json">\n%s\n  </script>\n' % json.dumps(x, ensure_ascii=False, indent=2) for x in (ld, items)) + "</head>", 1)
    s = re.sub(r'(<div class="lang-switch"[^>]*>)(.*?)(</div>)', lambda m: m.group(1) + "\n" + "\n".join(f'          <a href="{"../" if l == "it" else "../" + l + "/"}" class="lang-link{" active" if l == lang else ""}"' + (' aria-current="page"' if l == lang else "") + f'>{l.upper()}</a>' for l in langs_for(None)) + "\n        " + m.group(3), s, flags=re.S)
    s = re.sub(r'<li><a class="nav-item-link" href="#funzionalita">[^<]*</a></li>\s*<li><a class="nav-item-link" href="#faq">[^<]*</a></li>',
              f'<li><a class="nav-item-link" href="#apps">{E(h["sec_t"])}</a></li>\n        <li><a class="nav-item-link" href="#contact">{E(h["cta"])}</a></li>', s, count=1)
    s = s.replace('class="brand-name">Wynd</span>', 'class="brand-name">Kharonte <span>Studio</span></span>')
    cards = ""
    for i, x in enumerate(ALL_APPS, 1):
        local = x in D.APPS and lang in D.APPS[x]["langs"]
        href = f"../{x}/{lang if local else 'en'}/"
        tag = h["fr"] if local else (h["it_only"] if x in ("preventivi-facili", "rapportini-facili", "manutenzioni-facili", "giustafirma", "parcella-facile") else h["en"])
        cards += f'''          <article class="bento-card col-4">
            <img src="/assets/app-icons/{ICONS[x]}" alt="" width="48" height="48" style="border-radius:12px;margin-bottom:14px" loading="lazy">
            <h3 class="bento-title">{E(NAMES[x])}</h3>
            <p class="bento-text">{E(h["apps"][x])}</p>
            <a class="hub-link" href="{href}">{E(tag)} →</a>
          </article>
'''
    main = f'''<main id="main">
    <section class="hero">
      <div class="container">
        <h1 class="hero-heading">{E(h["h1a"])}<br><span class="hero-gradient-text">{E(h["h1b"])}</span></h1>
        <p class="hero-subtext">{E(h["sub"])}</p>
      </div>
    </section>
    <section class="section-wrapper" id="apps">
      <div class="container">
        <div class="section-title-area">
          <h2 class="section-title">{E(h["sec_t"])}</h2>
          <p class="section-description">{E(h["sec_p"])}</p>
        </div>
        <div class="bento-grid">
{cards}        </div>
        <p style="text-align:center;margin-top:28px"><a class="hub-link" href="/guide/{lang}/">{E(GL[lang])} →</a></p>
      </div>
    </section>
    <section class="section-wrapper" id="contact">
      <div class="container">
        <article class="bento-card col-12" style="text-align:center">
          <p class="bento-text">{E(h["about"])}</p>
          <h2 class="about-cta-title">{E(h["cta_t"])}</h2>
          <p><a class="cta-btn-primary" href="mailto:{D.MAIL}"><span>{E(h["cta"])}</span> <span aria-hidden="true">→</span></a></p>
        </article>
      </div>
    </section>
  </main>'''
    s = re.sub(r'<main id="main">.*?</main>', lambda m: main, s, count=1, flags=re.S)
    s = re.sub(r'<link rel="preload" as="image"[^>]*>\n', "", s)
    if lang == "fr": s = nbsp_fr(s)
    out = ROOT / lang / "index.html"; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding="utf-8"); return out


if __name__ == "__main__":
    made = []
    for (slug, lang) in D.T: made.append(app_page(slug, lang))
    for lang in D.LANGS: made.append(home_page(lang))
    for slug in D.APPS:
        for cur in BASE_LANGS:
            p = ROOT / slug / ("index.html" if cur == "it" else f"{cur}/index.html")
            extend(p, slug, cur)
            s = p.read_text(encoding="utf-8"); m = re.search(r'class="hero-screenshot[^"]*" src="([^"]+)"', s)
            s2 = preload(s, m.group(1) if m else None)
            if s2 != s: p.write_text(s2, encoding="utf-8")
    for cur in BASE_LANGS: extend(ROOT / ("index.html" if cur == "it" else f"{cur}/index.html"), None, cur)
    for m in made: print("ok", m.relative_to(ROOT))
