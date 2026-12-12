#!/usr/bin/env python3
"""Genera la pagina Contatti (contatti.html, en/contact.html, es/contacto.html) partendo dalle pagine Servizi gia' generate
(stessi head/header/footer). Il modulo compone un messaggio e apre il programma di posta dell'utente (mailto): nessun server,
nessun tracker. Uso (dopo build-landing): python3 tools/build-contatti.py"""
import html, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAIL = "kharonte.appdev@gmail.com"
E = html.escape
T = {
 "it": dict(src="servizi.html", out="contatti.html", url="https://kharonte.dev/contatti.html", title="Contatti — Kharonte Studio",
  desc="Scrivi a Davide (Kharonte Studio): assistenza sulle app, uso aziendale di Rapportini Facili o un progetto da raccontare. Risposta entro 2 giorni lavorativi.",
  h1="Scrivimi", sub="Sono Davide e rispondo personalmente a ogni messaggio. Scegli il motivo: assistenza su un'app, uso aziendale di Rapportini Facili, oppure un progetto o una collaborazione da raccontarmi.",
  reasons=["Assistenza su un'app", "Uso aziendale di Rapportini Facili", "Progetto o collaborazione", "Altro"],
  lab=dict(reason="Motivo", name="Il tuo nome", email="La tua email", msg="Messaggio", send="Apri la mail pronta"),
  micro="Bastano poche righe: cosa ti serve, chi lo userebbe e, se vuoi essere richiamato, un numero di telefono. Il pulsante apre il tuo programma di posta con il messaggio già scritto: non viene inviato niente da questo sito.",
  priv="I dati che scrivi servono solo a risponderti. Non li uso per newsletter né li cedo a terzi. Rispondo entro 2 giorni lavorativi.",
  direct="Oppure scrivi direttamente a", sup="Assistenza sulle app", supl="/support.html", subj="Messaggio dal sito: ", nm="Nome: ", em="Email: ", bc="Contatti"),
 "en": dict(src="en/services.html", out="en/contact.html", url="https://kharonte.dev/en/contact.html", title="Contact — Kharonte Studio",
  desc="Write to Davide (Kharonte Studio): app support, company use of Work Orders or a project to tell me about. Reply within 2 working days.",
  h1="Write to me", sub="I'm Davide and I answer every message personally. Pick the reason: help with an app, company use of Work Orders, or a project or collaboration to tell me about.",
  reasons=["Help with an app", "Company use of Work Orders", "Project or collaboration", "Other"],
  lab=dict(reason="Reason", name="Your name", email="Your email", msg="Message", send="Open the ready-made email"),
  micro="A few lines are enough: what you need, who would use it and, if you want a call back, a phone number. The button opens your mail app with the message already written: nothing is sent from this site.",
  priv="What you write is used only to reply to you. I don't use it for newsletters or share it with third parties. I reply within 2 working days.",
  direct="Or write directly to", sup="App support", supl="/en/support.html", subj="Message from the site: ", nm="Name: ", em="Email: ", bc="Contact"),
 "es": dict(src="es/servicios.html", out="es/contacto.html", url="https://kharonte.dev/es/contacto.html", title="Contacto — Kharonte Studio",
  desc="Escribe a Davide (Kharonte Studio): soporte de las apps, uso en empresa de Partes de Trabajo o un proyecto que contarme. Respuesta en 2 días laborables.",
  h1="Escríbeme", sub="Soy Davide y respondo personalmente a cada mensaje. Elige el motivo: soporte de una app, uso en empresa de Partes de Trabajo, o un proyecto o colaboración que contarme.",
  reasons=["Soporte de una app", "Uso en empresa de Partes de Trabajo", "Proyecto o colaboración", "Otro"],
  lab=dict(reason="Motivo", name="Tu nombre", email="Tu correo", msg="Mensaje", send="Abrir el correo ya redactado"),
  micro="Bastan unas líneas: qué necesitas, quién lo usaría y, si quieres que te llame, un teléfono. El botón abre tu programa de correo con el mensaje ya escrito: este sitio no envía nada.",
  priv="Lo que escribes sirve solo para responderte. No lo uso para boletines ni lo cedo a terceros. Respondo en 2 días laborables.",
  direct="O escribe directamente a", sup="Soporte de las apps", supl="/es/support.html", subj="Mensaje desde la web: ", nm="Nombre: ", em="Correo: ", bc="Contacto"),
}
OLD = {"it": "https://kharonte.dev/servizi.html", "en": "https://kharonte.dev/en/services.html", "es": "https://kharonte.dev/es/servicios.html"}
for lang, t in T.items():
    s = (ROOT / t["src"]).read_text(encoding="utf-8")
    for l, old in OLD.items(): s = s.replace(old, T[l]["url"])
    for l, old in (("it", "/servizi.html"), ("en", "/en/services.html"), ("es", "/es/servicios.html")):
        s = s.replace('href="%s"' % old, 'href="%s"' % T[l]["url"].replace("https://kharonte.dev", ""))
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % E(t["title"]), s, count=1)
    s = re.sub(r'(name="description" content=")[^"]*', lambda m: m.group(1) + E(t["desc"], quote=True), s, count=1)
    s = re.sub(r'(property="og:title" content=")[^"]*', lambda m: m.group(1) + E(t["title"], quote=True), s, count=1)
    s = re.sub(r'(property="og:description" content=")[^"]*', lambda m: m.group(1) + E(t["desc"], quote=True), s, count=1)
    s = re.sub(r'(name="twitter:title" content=")[^"]*', lambda m: m.group(1) + E(t["title"], quote=True), s, count=1)
    s = re.sub(r'(name="twitter:description" content=")[^"]*', lambda m: m.group(1) + E(t["desc"], quote=True), s, count=1)
    # JSON-LD: tieni solo WebPage, aggiorna nome/descrizione; sostituisci breadcrumb con 2 livelli
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    for b in blocks: s = s.replace('<script type="application/ld+json">' + b + '</script>\n', "").replace('<script type="application/ld+json">' + b + '</script>', "")
    web = {"@context": "https://schema.org", "@type": "ContactPage", "@id": t["url"] + "#webpage", "url": t["url"], "name": t["title"], "description": t["desc"], "inLanguage": lang,
           "isPartOf": {"@id": "https://kharonte.dev/#website"}, "about": {"@id": "https://kharonte.dev/#org"}}
    home = "https://kharonte.dev/" + ("" if lang == "it" else lang + "/")
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": home}, {"@type": "ListItem", "position": 2, "name": t["bc"], "item": t["url"]}]}
    ld = "".join('  <script type="application/ld+json">\n%s\n  </script>\n' % json.dumps(x, ensure_ascii=False, indent=2) for x in (web, bc))
    s = s.replace("</head>", ld + "</head>", 1)
    opts = "".join('<option>%s</option>' % E(r) for r in t["reasons"])
    L = t["lab"]
    main = f'''<main id="main">
    <section class="hero">
      <div class="container">
        <h1 class="hero-heading">{E(t["h1"])}</h1>
        <p class="hero-subtext">{E(t["sub"])}</p>
      </div>
    </section>
    <section class="section-wrapper" id="modulo">
      <div class="container">
        <form class="bento-card col-12" id="contact-form" style="max-width:720px;margin:0 auto;display:grid;gap:16px;">
          <label for="cf-reason">{L["reason"]}</label>
          <select id="cf-reason" style="padding:14px;border-radius:10px;border:1px solid var(--border-highlight);background:#06080e;color:white;font:inherit">{opts}</select>
          <label for="cf-name">{L["name"]}</label>
          <input id="cf-name" autocomplete="name" style="padding:14px;border-radius:10px;border:1px solid var(--border-highlight);background:#06080e;color:white;font:inherit">
          <label for="cf-email">{L["email"]}</label>
          <input id="cf-email" type="email" autocomplete="email" style="padding:14px;border-radius:10px;border:1px solid var(--border-highlight);background:#06080e;color:white;font:inherit">
          <label for="cf-msg">{L["msg"]}</label>
          <textarea id="cf-msg" rows="6" style="padding:14px;border-radius:10px;border:1px solid var(--border-highlight);background:#06080e;color:white;font:inherit"></textarea>
          <button class="cta-btn-primary" type="submit" style="cursor:pointer"><span>{L["send"]}</span> <span aria-hidden="true">→</span></button>
          <p class="minor" style="margin:0">{E(t["micro"])}</p>
          <p class="minor" style="margin:0">{E(t["priv"])}</p>
          <p class="minor" style="margin:0">{t["direct"]} <a style="color:var(--text-main);font-weight:600" href="mailto:{MAIL}">{MAIL}</a> · <a style="color:var(--text-main);font-weight:600" href="{t["supl"]}">{E(t["sup"])}</a></p>
        </form>
      </div>
    </section>
    <script>
    document.getElementById('contact-form').addEventListener('submit',function(e){{e.preventDefault();
      var g=function(i){{return document.getElementById(i).value}};
      var body={json.dumps(t["nm"])}+g('cf-name')+'\\n'+{json.dumps(t["em"])}+g('cf-email')+'\\n\\n'+g('cf-msg');
      location.href='mailto:{MAIL}?subject='+encodeURIComponent({json.dumps(t["subj"])}+g('cf-reason'))+'&body='+encodeURIComponent(body);}});
    </script>
  </main>'''
    s = re.sub(r"<main id=\"main\">.*?</main>", lambda m: main, s, count=1, flags=re.S)
    (ROOT / t["out"]).write_text(s, encoding="utf-8"); print("ok", t["out"])
