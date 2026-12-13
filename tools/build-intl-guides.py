#!/usr/bin/env python3
"""Guide in fr/de/pt (dati in tools/intl_guides.py) + indice guide per lingua; estende hreflang e selettore lingua delle guide it/en/es.
Idempotente. Dopo build-intl.py e prima di add-lang-auto.py:  python3 tools/build-intl-guides.py"""
import html, importlib.util, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import intl_data as D, intl_guides as IG
spec = importlib.util.spec_from_file_location("bi", ROOT / "tools" / "build-intl.py"); bi = importlib.util.module_from_spec(spec); spec.loader.exec_module(bi)
bf = bi.bf; E = html.escape; BASE = bi.BASE
BASE_LANGS = ["it", "en", "es"]
EXIST = {"food-cost": ["it", "en", "es"], "torneo-americano-padel": ["it", "en", "es"]}  # guide base
IT_SLUG_TITLE = {}


def glangs(slug): return BASE_LANGS + [l for (s, l) in IG.G if s == slug]
def hub_langs(): return BASE_LANGS + [l for l in D.LANGS if any(k[1] == l for k in IG.G)]
def gurl(slug, l): return f"{BASE}/guide/{slug}/" + ("" if l == "it" else l + "/")
def hurl(l): return f"{BASE}/guide/" + ("" if l == "it" else l + "/")


def hreflang(urlf, ls): return "".join(f'  <link rel="alternate" hreflang="{l}" href="{urlf(l)}">\n' for l in ls) + f'  <link rel="alternate" hreflang="x-default" href="{urlf("it")}">\n'


def switcher(urlf, ls, cur):
    return "\n" + "\n".join(f'          <a href="{urlf(l)[len(BASE):]}" class="lang-link{" active" if l == cur else ""}"' + (' aria-current="page"' if l == cur else "") + f'>{l.upper()}</a>' for l in ls) + "\n        "


def patch_existing(path, urlf, ls, cur):
    s = path.read_text(encoding="utf-8"); o = s
    s = re.sub(r'(?:  <link rel="alternate" hreflang="[^"]*" href="[^"]*" ?/?>\n)+', hreflang(urlf, ls), s, count=1)
    s = re.sub(r'(<div class="lang-switch"[^>]*>)(.*?)(</div>)', lambda m: m.group(1) + switcher(urlf, ls, cur) + m.group(3), s, flags=re.S)
    if s != o: path.write_text(s, encoding="utf-8")


def shell(lang, ld_blocks, title, desc, canon, urlf, ls):
    u = D.UI[lang]; bf.UI["en"] = u
    base = D.T[("wynd", "de" if lang == "de" else "fr")]
    bf.APPS["wynd"] = dict(name="Wynd", cls="wynd", accent="#ff5a1f", category="BusinessApplication", ios=D.APPS["wynd"]["ios"], appid=D.APPS["wynd"]["appid"], play="none", privacy=D.APPS["wynd"]["privacy"], support=D.APPS["wynd"]["support"], en=base)
    s = bi.studio_base(bf.page("wynd", "en"))
    s = s.replace('<html lang="en">', f'<html lang="{lang}">').replace('"../../', '"../../../')
    s = s.replace("../icon.png", "/assets/studio-icon.png")
    s = re.sub(r'(?:  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n)+', hreflang(urlf, ls), s, count=1)
    s = re.sub(r"<title>.*?</title>", f"<title>{E(title)}</title>", s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', s, count=1)
    for pat, val in ((r'(name="description" content=")[^"]*', desc), (r'(property="og:description" content=")[^"]*', desc), (r'(name="twitter:description" content=")[^"]*', desc), (r'(property="og:title" content=")[^"]*', title), (r'(name="twitter:title" content=")[^"]*', title), (r'(property="og:url" content=")[^"]*', canon)):
        s = re.sub(pat, lambda m, v=val: m.group(1) + E(v, quote=True), s, count=1)
    s = s.replace('content="en_US"', f'content="{u["locale"]}"').replace("assets/og/wynd-en.jpg", "assets/og-card-en.jpg")
    s = s.replace('property="og:site_name" content="Wynd"', 'property="og:site_name" content="Kharonte Studio"')
    s = re.sub(r'(og:image:alt" content=")[^"]*', lambda m: m.group(1) + E(title, quote=True), s)
    s = re.sub(r'(twitter:image:alt" content=")[^"]*', lambda m: m.group(1) + E(title, quote=True), s)
    s = s.replace('"name": "Home"', '"name": "%s"' % bi.HOME_LABEL[lang])
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", s, flags=re.S)
    s = s.replace("</head>", "".join('  <script type="application/ld+json">\n%s\n  </script>\n' % json.dumps(x, ensure_ascii=False, indent=2) for x in ld_blocks) + "</head>", 1)
    s = re.sub(r'(<div class="lang-switch"[^>]*>)(.*?)(</div>)', lambda m: m.group(1) + switcher(urlf, ls, lang) + m.group(3), s, flags=re.S)
    s = s.replace('class="brand-name">Wynd</span>', 'class="brand-name">Kharonte <span>Studio</span></span>')
    s = s.replace('href="./"', f'href="/{lang}/"')
    s = re.sub(r'<link rel="preload" as="image"[^>]*>\n', "", s)
    s = re.sub(r'<li><a class="nav-item-link" href="#funzionalita">[^<]*</a></li>\s*<li><a class="nav-item-link" href="#faq">[^<]*</a></li>',
              f'<li><a class="nav-item-link" href="/guide/{lang}/">{E(IG.LAB[lang]["guides"])}</a></li>', s, count=1)
    return s


def blocks(bs, lang):
    out = ""; C = IG.CALC.get(lang)
    for b in bs:
        k = b[0]
        if k == "p": out += f"          <p>{b[1]}</p>\n"
        elif k == "ol": out += "          <ol>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ol>\n"
        elif k == "table":
            hd, rows, note = b[1], b[2], b[3]
            out += f'          <div class="landing-table-wrap" tabindex="0" role="region" aria-label="{E(note, quote=True)}"><table class="landing-table"><thead><tr>' + "".join(f"<th>{E(c)}</th>" for c in hd) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in rows) + f'</tbody></table></div>\n          <p class="minor guide-note">{E(note)}</p>\n'
        elif k == "calc":
            out += f'''          <div class="food-cost-calculator" data-locale="{C["locale"]}">
            <div class="food-calc-inputs">
              <label>{E(C["cost"])}<input type="text" inputmode="decimal" name="ingredient-cost" autocomplete="off" value="1,40" data-food-cost aria-describedby="food-calc-help"></label>
              <label>{E(C["price"])}<input type="text" inputmode="decimal" name="selling-price" autocomplete="off" value="7,73" data-food-price aria-describedby="food-calc-help"></label>
              <label>{E(C["target"])}<span class="food-calc-suffix"><input type="text" inputmode="decimal" name="target-food-cost" autocomplete="off" value="30" data-food-target aria-describedby="food-calc-help"><span aria-hidden="true">%</span></span></label>
            </div>
            <p class="food-calc-help" id="food-calc-help">{E(C["help"])}</p>
            <div class="food-calc-results" aria-live="polite">
              <p><span>{E(C["result"])}</span><strong data-food-result>18,1%</strong></p>
              <p><span>{E(C["suggested"])}</span><strong data-food-suggested>4,67 EUR</strong></p>
            </div>
            <noscript><p class="minor">{E(C["noscript"])}</p></noscript>
          </div>
'''
    return out


def guide_page(slug, lang):
    g = IG.G[(slug, lang)]; L = IG.LAB[lang]; ls = glangs(slug); urlf = lambda l: gurl(slug, l); canon = urlf(lang)
    app = D.APPS.get(g["app"]); applang = lang if (app and lang in app["langs"]) else "en"
    ld = [{"@context": "https://schema.org", "@type": "Article", "@id": canon + "#article", "headline": g["slug_title"], "description": g["desc"], "inLanguage": lang, "datePublished": IG.UPD, "dateModified": IG.UPD,
           "mainEntityOfPage": canon, "author": {"@id": BASE + "/#author"}, "publisher": {"@id": BASE + "/#org"}, "image": BASE + "/assets/og-card-en.jpg",
           "about": {"@type": "SoftwareApplication", "name": bi.NAMES[g["app"]], "url": bi.url(g["app"], applang)}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": L["home"], "item": f"{BASE}/{lang}/"}, {"@type": "ListItem", "position": 2, "name": L["guides"], "item": hurl(lang)}, {"@type": "ListItem", "position": 3, "name": g["slug_title"], "item": canon}]}]
    s = shell(lang, ld, g["title"], g["desc"], canon, urlf, ls)
    secs = "".join(f'        <section class="guide-sec">\n          <h2>{E(h)}</h2>\n{blocks(bs, lang)}        </section>\n' for h, bs in g["secs"])
    faq = "".join(f'        <details class="product-faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>\n' for q, a in g["faq"])
    faqh = {"fr": "Questions fréquentes", "de": "Häufige Fragen", "pt": "Perguntas frequentes"}[lang]
    ios = f'https://apps.apple.com/app/id{app["ios"]}?ct=kharo23_guide'
    stores = f'<a class="cta-btn-secondary" href="{E(ios)}" target="_blank" rel="noopener noreferrer">App Store</a>'
    if app["play"]:
        pl = f'https://play.google.com/store/apps/details?id={app["play"]}&hl={lang}&referrer=utm_source%3Dkharo23_site%26utm_medium%3Dguide%26utm_campaign%3D{slug}'
        stores += f'<a class="cta-btn-secondary" href="{E(pl)}" target="_blank" rel="noopener noreferrer">Google Play</a>'
    other = [(s2, l2) for (s2, l2) in IG.G if l2 == lang and s2 != slug]
    links = f'<li><a href="/{g["app"]}/{applang}/">{E(bi.NAMES[g["app"]])}</a></li>' + "".join(f'<li><a href="/guide/{s2}/{lang}/">{E(IG.G[(s2, l2)]["slug_title"])}</a></li>' for s2, l2 in other) + f'<li><a href="/guide/{lang}/">{E(L["all"])}</a></li>'
    main = f'''<main id="main">
    <section class="hero">
      <div class="container">
        <div class="pill-badge"><span class="pill-dot"></span>{E(L["hub_label"])}</div>
        <h1 class="hero-heading">{E(g["h1"])}</h1>
        <p class="hero-subtext">{g["lead"]}</p><p class="minor">{L["updated"]} {IG.UPD_TXT[lang]} · {L["by"]}</p>
      </div>
    </section>
    <section class="section-wrapper">
      <div class="container guide-body">
{secs}        <section class="guide-sec">
          <h2>{faqh}</h2>
          <div class="product-faq-list">
{faq}          </div>
        </section>
      </div>
    </section>
    <section class="section-wrapper"><div class="container"><article class="bento-card col-12 about-cta-banner" style="text-align:center;"><h2 class="about-cta-title">{E(L["try_app"])}: {E(bi.NAMES[g["app"]])}</h2><p class="guide-stores">{stores}</p><p class="minor">{E(L["more"])}:</p><ul class="landing-links">{links}</ul></article></div></section>
    {'<script src="/guide-calculator.js?v=20261009" defer></script>' if any(b[0] == "calc" for _, bs in g["secs"] for b in bs) else ""}
  </main>'''
    s = re.sub(r'<main id="main">.*?</main>', lambda m: main, s, count=1, flags=re.S)
    if lang == "fr": s = bi.nbsp_fr(s)
    out = ROOT / "guide" / slug / lang / "index.html"; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding="utf-8"); return out


def hub_page(lang):
    L = IG.LAB[lang]; urlf = hurl; ls = hub_langs(); canon = hurl(lang)
    title = f"{L['hub_label']} — Kharonte Studio"; desc = L["hub_sub"]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "@id": canon + "#webpage", "url": canon, "name": title, "description": desc, "inLanguage": lang, "isPartOf": {"@id": BASE + "/#website"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": L["home"], "item": f"{BASE}/{lang}/"}, {"@type": "ListItem", "position": 2, "name": L["guides"], "item": canon}]}]
    s = shell(lang, ld, title, desc, canon, urlf, ls).replace('"../../../', '"../../')  # indice a profondità 2
    cards = "".join(f'          <article class="bento-card col-6"><h2 class="bento-title">{E(IG.G[k]["slug_title"])}</h2><p class="bento-text">{E(IG.G[k]["desc"])}</p><a class="hub-link" href="/guide/{k[0]}/{lang}/">{E(L["read"])} →</a></article>\n' for k in IG.G if k[1] == lang)
    main = f'''<main id="main">
    <section class="hero">
      <div class="container">
        <div class="pill-badge"><span class="pill-dot"></span>{E(L["hub_label"])}</div>
        <h1 class="hero-heading">{E(L["hub_h1"])}</h1>
        <p class="hero-subtext">{E(L["hub_sub"])}</p>
      </div>
    </section>
    <section class="section-wrapper">
      <div class="container">
        <div class="bento-grid">
{cards}        </div>
      </div>
    </section>
  </main>'''
    s = re.sub(r'<main id="main">.*?</main>', lambda m: main, s, count=1, flags=re.S)
    if lang == "fr": s = bi.nbsp_fr(s)
    out = ROOT / "guide" / lang / "index.html"; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding="utf-8"); return out


if __name__ == "__main__":
    made = [guide_page(s, l) for (s, l) in IG.G] + [hub_page(l) for l in D.LANGS if any(k[1] == l for k in IG.G)]
    # hub senza guide nella lingua non esistono: l'hreflang dei hub deve elencare solo i hub esistenti
    for slug in ("food-cost", "torneo-americano-padel"):
        for cur in BASE_LANGS:
            patch_existing(ROOT / "guide" / slug / ("index.html" if cur == "it" else f"{cur}/index.html"), (lambda l, s=slug: gurl(s, l)), glangs(slug), cur)
    for cur in BASE_LANGS:
        patch_existing(ROOT / "guide" / ("index.html" if cur == "it" else f"{cur}/index.html"), hurl, (BASE_LANGS + [l for l in D.LANGS if any(k[1] == l for k in IG.G)]), cur)
    for m in made: print("ok", m.relative_to(ROOT))
