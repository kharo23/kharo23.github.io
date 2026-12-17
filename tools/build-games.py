#!/usr/bin/env python3
"""Genera la sezione Giochi: /giochi/, /en/games/, /bastion-draft/ (IT+EN), terms, app-ads.txt."""
import os, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UMAMI = '<script defer src="https://cloud.umami.is/script.js" data-website-id="2c95929e-861c-4d13-8719-ee7d8b24a6df" data-domains="kharonte.dev" data-do-not-track="true"></script>'
CSS = """:root{--ink:#0a0b0d;--bone:#ece6d8;--amber:#ffb347;--mut:#a39d8f;--line:#2a2c30;--c:#d9a441}
*{box-sizing:border-box}html{scroll-behavior:smooth}
@font-face{font-family:F;src:url(/assets/fonts/fraunces.woff2) format("woff2");font-display:swap}
@font-face{font-family:J;src:url(/assets/fonts/jakarta.woff2) format("woff2");font-display:swap}
body{margin:0;background:var(--ink);color:var(--bone);font:17px/1.65 J,system-ui,sans-serif}
a{color:var(--amber)}.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--bone);color:var(--ink);padding:.5rem;z-index:9}
header.top{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1rem 1.25rem;max-width:68rem;margin:0 auto}
header.top a{text-decoration:none;color:var(--bone)}header.top nav{display:flex;gap:1.1rem;flex-wrap:wrap;font-size:.95rem}
main{max-width:68rem;margin:0 auto;padding:1rem 1.25rem 4rem}
h1,h2,h3{font-family:F,Georgia,serif;font-weight:340;line-height:1.15;margin:0 0 .6rem}
h1{font-size:clamp(2.2rem,6vw,3.8rem)}h1 em{color:var(--c)}h2{font-size:clamp(1.5rem,3.5vw,2.1rem);margin-top:3rem}
.lead{font-size:1.2rem;color:#d8d2c3;max-width:42rem}.tag{font:600 .75rem/1 ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:2rem;align-items:center;padding:2rem 0}
.hero img.ic{width:96px;height:96px;border-radius:22px;margin-bottom:1rem}
.btn{display:inline-block;padding:.8rem 1.3rem;border-radius:999px;background:var(--amber);color:var(--ink);text-decoration:none;font-weight:600;margin:.4rem .6rem .4rem 0}
.btn.ghost{background:none;color:var(--bone);border:1px solid var(--line)}.soon{display:inline-block;border:1px solid var(--c);color:var(--c);border-radius:999px;padding:.25rem .8rem;font-size:.85rem}
.shots{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.5rem 0 1rem}
.shots img{width:min(88vw,760px);height:auto;border-radius:18px;scroll-snap-align:start;border:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem}
.card{border:1px solid var(--line);border-radius:16px;padding:1.2rem;background:#101215}.card h3{font-size:1.2rem}.card p{margin:.3rem 0;color:#cfc9ba;font-size:.97rem}
.game{display:flex;gap:1.2rem;align-items:center;text-decoration:none;color:inherit}.game img{width:88px;height:88px;border-radius:20px;flex:none}
footer{border-top:1px solid var(--line);padding:2rem 1.25rem;text-align:center;color:var(--mut);font-size:.9rem}footer a{color:var(--mut)}
@media(max-width:760px){.hero{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""

def page(lang, path, title, desc, body, alt, ld='', og='/assets/og/bastion-draft.jpg', rel='../'):
    base = 'https://kharonte.dev'
    hl = ''.join(f'<link rel="alternate" hreflang="{l}" href="{base}{p}">' for l, p in alt)
    hl += f'<link rel="alternate" hreflang="x-default" href="{base}{alt[0][1]}">'
    nav = {'it': ('Giochi', '/giochi/', 'App', '/apps.html', 'Contatti', '/contatti.html', 'Salta al contenuto'),
           'en': ('Games', '/en/games/', 'Apps', '/en/', 'Contact', '/contatti.html', 'Skip to content')}[lang]
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="index, follow, max-image-preview:large">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{base}{path}">{hl}
<meta property="og:type" content="website"><meta property="og:site_name" content="Kharonte Studio"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{base}{path}"><meta property="og:image" content="{base}{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{'it_IT' if lang=='it' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{base}{og}">
<link rel="icon" href="/favicon.ico"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><meta name="theme-color" content="#0a0b0d">
<link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>{ld}{UMAMI}</head><body>
<a class="skip" href="#main">{nav[6]}</a>
<header class="top"><a href="/"><strong>Kharonte Studio</strong></a><nav aria-label="Menu"><a href="{nav[1]}">{nav[0]}</a><a href="{nav[3]}">{nav[2]}</a><a href="{nav[5]}">{nav[4]}</a></nav></header>
<main id="main">{body}</main>
<footer><p>© 2026 Kharonte Studio · <a href="/privacy.html">Privacy</a> · <a href="/bastion-draft/privacy.html">Bastion Draft Privacy</a> · <a href="/bastion-draft/terms.html">{'Termini' if lang=='it' else 'Terms'}</a> · <a href="mailto:kharonte.appdev@gmail.com">kharonte.appdev@gmail.com</a></p></footer>
</body></html>"""

T = {
 'it': dict(
  tag='Gioco per smartphone · iOS e Android', soon='In arrivo sugli store', h1='Bastion Draft: <em>draft, costruisci, difendi</em>',
  lead='Un tower defense roguelite in 3D su mappe esagonali. A ogni ondata scegli una reliquia, posiziona le torri, combina gli elementi e guida gli eroi contro i boss. Si gioca offline, senza account.',
  cta1='Privacy', cta2='Scrivimi', shots='Schermate',
  feats=[('Draft di reliquie','Tre reliquie a ogni scelta: ogni partita costruisce una strategia diversa.'),
         ('Torri e combo elementali','Arcieri, gelo, catapulte, tesla e altro: i vicini si potenziano a vicenda.'),
         ('Eroi con incantesimi','Eroi con abilità attive da lanciare al momento giusto, boss con fasi proprie.'),
         ('Mondi e biomi','Costa di smeraldo, fiordi gelati, dune, caldere e santuari: ognuno con la sua atmosfera.'),
         ('Offline, senza account','Nessun login. Pubblicità facoltative con ricompensa, rimosse dal Royal Pass.'),
         ('Pensato per il telefono','Controlli a una mano, interfaccia leggibile, risparmio energetico.')],
  faq_h='Domande frequenti',
  faq=[('Serve internet?','No. Il gioco funziona offline. La connessione serve solo per acquisti, ripristino e annunci con ricompensa.'),
       ('Ci sono pubblicità?','Solo video facoltativi con ricompensa, mai a sorpresa. Il Royal Pass li rimuove.'),
       ('Cosa succede ai miei dati?','I progressi restano sul dispositivo. Dettagli nella <a href="/bastion-draft/privacy.html">informativa privacy</a>.'),
       ('Quando esce?','È in fase di test finale. Gli store saranno linkati qui appena disponibile.')],
  hub_t='Giochi · Kharonte Studio', hub_d='I giochi di Kharonte Studio: Bastion Draft, tower defense roguelite 3D per iOS e Android, offline e senza account.',
  hub_h1='I <em>giochi</em> dello studio', hub_lead='Giochi piccoli, rifiniti e rispettosi: si giocano offline, senza account e senza pubblicità invadenti.',
  hub_sub='Bastion Draft — tower defense roguelite 3D', t='Bastion Draft — Tower defense roguelite 3D per iOS e Android',
  d='Bastion Draft: tower defense roguelite in 3D su mappe esagonali. Draft di reliquie, combo elementali, eroi e boss. Offline, senza account.'),
 'en': dict(
  tag='Mobile game · iOS and Android', soon='Coming soon to the stores', h1='Bastion Draft: <em>draft, build, defend</em>',
  lead='A 3D roguelite tower defense on hex maps. Every wave you pick a relic, place towers, chain elements and lead heroes against bosses. Plays offline, no account.',
  cta1='Privacy', cta2='Contact me', shots='Screenshots',
  feats=[('Relic drafting','Three relics per pick: every run builds a different strategy.'),
         ('Towers and elemental combos','Archers, frost, catapults, tesla and more: neighbours power each other up.'),
         ('Heroes with spells','Heroes with active abilities to time well, bosses with their own phases.'),
         ('Worlds and biomes','Emerald coast, frozen fjords, dunes, calderas and sanctums, each with its own mood.'),
         ('Offline, no account','No login. Optional rewarded ads, removed by the Royal Pass.'),
         ('Built for the phone','One-handed controls, readable interface, battery friendly.')],
  faq_h='FAQ',
  faq=[('Do I need internet?','No. The game works offline. A connection is only needed for purchases, restore and rewarded ads.'),
       ('Are there ads?','Only optional rewarded videos, never forced. The Royal Pass removes them.'),
       ('What about my data?','Progress stays on your device. Details in the <a href="/bastion-draft/privacy.html">privacy policy</a>.'),
       ('When is it out?','It is in final testing. Store links will appear here as soon as it is available.')],
  hub_t='Games · Kharonte Studio', hub_d='Games by Kharonte Studio: Bastion Draft, a 3D roguelite tower defense for iOS and Android, offline and with no account.',
  hub_h1='The studio <em>games</em>', hub_lead='Small, polished, respectful games: offline, no account, no intrusive ads.',
  hub_sub='Bastion Draft — 3D roguelite tower defense', t='Bastion Draft — 3D roguelite tower defense for iOS and Android',
  d='Bastion Draft: 3D roguelite tower defense on hex maps. Relic drafting, elemental combos, heroes and bosses. Offline, no account.')}

def game_page(l):
    x = T[l]; p = '/bastion-draft/' if l == 'it' else '/bastion-draft/en/'
    imgs = ''.join(f'<img src="/bastion-draft/shots/{l}/0{i}.webp" width="960" height="442" alt="Bastion Draft — {i}/7" loading="{"eager" if i==1 else "lazy"}" decoding="async">' for i in range(1, 8))
    feats = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in x['feats'])
    faq = ''.join(f'<details class="card"><summary><strong>{q}</strong></summary><p>{a}</p></details>' for q, a in x['faq'])
    import json
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "VideoGame", "name": "Bastion Draft", "url": "https://kharonte.dev" + p, "description": x['d'], "genre": ["Tower defense", "Roguelite", "Strategy"], "gamePlatform": ["iOS", "Android"], "operatingSystem": "iOS, Android", "applicationCategory": "GameApplication", "inLanguage": ["en", "it"], "image": "https://kharonte.dev/bastion-draft/icon.png", "publisher": {"@type": "Organization", "name": "Kharonte Studio", "url": "https://kharonte.dev/"}}, ensure_ascii=False) + '</script>'
    body = f"""<section class="hero"><div><img class="ic" src="/bastion-draft/icon.png" width="96" height="96" alt="Bastion Draft"><p class="tag">{x['tag']}</p><h1>{x['h1']}</h1><p class="lead">{x['lead']}</p><p><span class="soon">{x['soon']}</span></p><p><a class="btn" href="/bastion-draft/privacy.html">{x['cta1']}</a><a class="btn ghost" href="mailto:kharonte.appdev@gmail.com?subject=Bastion%20Draft">{x['cta2']}</a></p></div>
<div><img src="/bastion-draft/shots/{l}/02.webp" width="960" height="442" alt="Bastion Draft" fetchpriority="high" style="width:100%;height:auto;border-radius:20px;display:block"></div></section>
<h2>{x['shots']}</h2><div class="shots">{imgs}</div>
<div class="grid" style="margin-top:2rem">{feats}</div><h2>{x['faq_h']}</h2><div class="grid">{faq}</div>"""
    alt = [('it', '/bastion-draft/'), ('en', '/bastion-draft/en/')]
    return page(l, p, x['t'], x['d'], body, alt, ld)

def hub(l):
    x = T[l]; p = '/giochi/' if l == 'it' else '/en/games/'; gp = '/bastion-draft/' if l == 'it' else '/bastion-draft/en/'
    body = f"""<section style="padding:2rem 0"><p class="tag">Kharonte Studio</p><h1>{x['hub_h1']}</h1><p class="lead">{x['hub_lead']}</p></section>
<div class="grid"><a class="card game" href="{gp}"><img src="/bastion-draft/icon.png" width="88" height="88" alt="Bastion Draft"><div><h3>Bastion Draft</h3><p>{x['hub_sub'].split('— ')[1]}</p><span class="soon">{x['soon']}</span></div></a></div>"""
    return page(l, p, x['hub_t'], x['hub_d'], body, [('it', '/giochi/'), ('en', '/en/games/')])

def w(path, s):
    os.makedirs(os.path.dirname(os.path.join(R, path)), exist_ok=True)
    open(os.path.join(R, path), 'w').write(s)

w('giochi/index.html', hub('it')); w('en/games/index.html', hub('en'))
w('bastion-draft/index.html', game_page('it')); w('bastion-draft/en/index.html', game_page('en'))
w('app-ads.txt', 'google.com, pub-7105947705156476, DIRECT, f08c47fec0942fa0\n')

# Terms (bilingual toggle, same look as the privacy page)
terms = open(os.path.join(R, 'bastion-draft/privacy.html')).read()
head = terms.split('<main>')[0].replace('Privacy Policy · Bastion Draft', 'Terms of Use · Bastion Draft').replace('privacy.html', 'terms.html').replace('Privacy policy of the mobile game Bastion Draft.', 'Terms of use of the mobile game Bastion Draft.')
tail = '</main>' + terms.split('</main>')[1]
en = ['Terms of Use', 'Effective date: 17 December 2026',
 [('1. Agreement', 'By installing or playing Bastion Draft you accept these terms. If you do not agree, do not use the game. The game is published by Kharonte Software Studio.'),
  ('2. Licence', 'We grant you a personal, non-exclusive, non-transferable licence to use the game on your own devices. You may not copy, resell, reverse engineer or modify it, except where the law allows it.'),
  ('3. Purchases', 'Optional purchases (for example heroes, packs and the Royal Pass) are one-time purchases processed by Apple or Google under their terms. Digital items have no cash value, are tied to your store account and can be restored with the restore function. Refunds are handled by Apple or Google.'),
  ('4. Rewarded ads', 'Some versions show optional rewarded video ads. You choose whether to watch them. See the privacy policy for details.'),
  ('5. Fair use', 'Do not use cheats, modified apps or tools that alter the game or the purchase process.'),
  ('6. Availability', 'The game is provided as is. We may update, change or discontinue features. Progress is stored on your device: back it up through your platform tools.'),
  ('7. Liability', 'To the extent allowed by law, Kharonte Software Studio is not liable for indirect damages arising from the use of the game. Your statutory consumer rights are not affected.'),
  ('8. Contact', 'Write to kharonte.appdev@gmail.com.')]]
it = ['Termini d\'uso', 'Data di efficacia: 17 dicembre 2026',
 [('1. Accordo', 'Installando o giocando a Bastion Draft accetti questi termini. Se non li accetti non usare il gioco. Il gioco è pubblicato da Kharonte Software Studio.'),
  ('2. Licenza', 'Ti concediamo una licenza personale, non esclusiva e non trasferibile per usare il gioco sui tuoi dispositivi. Non puoi copiarlo, rivenderlo, decompilarlo o modificarlo, salvo dove la legge lo consente.'),
  ('3. Acquisti', 'Gli acquisti facoltativi (per esempio eroi, pacchetti e Royal Pass) sono acquisti una tantum elaborati da Apple o Google secondo i loro termini. Gli elementi digitali non hanno valore in denaro, sono legati al tuo account dello store e si recuperano con la funzione di ripristino. I rimborsi sono gestiti da Apple o Google.'),
  ('4. Annunci con ricompensa', 'Alcune versioni mostrano video pubblicitari facoltativi con ricompensa. Scegli tu se guardarli. Dettagli nella privacy policy.'),
  ('5. Uso corretto', 'Non usare trucchi, app modificate o strumenti che alterano il gioco o il processo di acquisto.'),
  ('6. Disponibilità', 'Il gioco è fornito così com\'è. Possiamo aggiornare, modificare o interrompere funzioni. I progressi sono salvati sul dispositivo: fai una copia con gli strumenti della tua piattaforma.'),
  ('7. Responsabilità', 'Nei limiti consentiti dalla legge Kharonte Software Studio non risponde di danni indiretti derivanti dall\'uso del gioco. I diritti di legge del consumatore restano invariati.'),
  ('8. Contatti', 'Scrivi a kharonte.appdev@gmail.com.')]]
def sec(i, d, h, lang):
    s = f'<section id="{i}" lang="{i}"{" hidden" if i=="it" else ""}><h1>{d[0]}</h1><p class="date">{d[1]}</p>'
    for a, b in d[2]: s += f'<h2>{a}</h2><p>{html.escape(b)}</p>'
    return s + '</section>'
w('bastion-draft/terms.html', head + '<main>' + head.split('<main>')[0][0:0] + '' + terms.split('<main>')[1].split('<section id="en"')[0] + sec('en', en, 0, 'en') + sec('it', it, 0, 'it') + tail)
print('ok')
