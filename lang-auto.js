/* Kharonte Studio: lingua automatica e scelta manuale.
   - Legge la lingua preferita del browser (navigator.languages), non l'indirizzo IP: nessuna richiesta a terzi.
   - Cambia pagina solo se esiste la versione nella lingua giusta (link hreflang della pagina), una volta per sessione.
   - La scelta manuale (selettore di lingua) vince sempre e viene ricordata sul dispositivo (localStorage 'kh-lang').
   - Non agisce sui crawler. Per disattivarla su un link: aggiungere ?nolang alla URL. */
(function () {
  try {
    var ua = navigator.userAgent || '';
    if (/bot|crawl|spider|slurp|facebookexternalhit|embedly|preview|lighthouse|pagespeed|gtmetrix|validator/i.test(ua)) return;
    var SUP = ['it', 'en', 'es', 'fr', 'de', 'pt'];
    var cur = (document.documentElement.lang || 'it').slice(0, 2).toLowerCase();
    var alts = {};
    var links = document.querySelectorAll('link[rel="alternate"][hreflang]');
    for (var i = 0; i < links.length; i++) {
      var h = links[i].getAttribute('hreflang').toLowerCase();
      if (h !== 'x-default') alts[h.slice(0, 2)] = links[i].href;
    }
    if (!alts[cur]) return; // pagina senza versioni in altre lingue
    var norm = function (u) { try { var x = new URL(u, location.href); return x.pathname.replace(/index\.html$/, '').replace(/\/?$/, '/'); } catch (e) { return u; } };
    var save = function (l) { try { localStorage.setItem('kh-lang', l); } catch (e) {} };
    // scelta manuale: clic su un link che porta a una versione alternativa della stessa pagina
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
      if (!a) return;
      var n = norm(a.href);
      for (var k in alts) { if (norm(alts[k]) === n) { save(k); return; } }
    }, true);
    if (/[?&]nolang\b/.test(location.search)) return;
    var pref = null;
    try { pref = localStorage.getItem('kh-lang'); } catch (e) {}
    var want = null;
    if (pref && SUP.indexOf(pref) > -1) want = pref;
    else {
      var bl = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || 'en'];
      for (var j = 0; j < bl.length && !want; j++) { var c = String(bl[j]).slice(0, 2).toLowerCase(); if (SUP.indexOf(c) > -1) want = c; }
      if (!want) want = 'en';
    }
    var chain = { it: ['it'], en: ['en'], es: ['es', 'en'], fr: ['fr', 'en'], de: ['de', 'en'], pt: ['pt', 'en'] }[want] || ['en'];
    var target = null;
    for (var t = 0; t < chain.length && !target; t++) if (alts[chain[t]]) target = chain[t];
    if (!target || target === cur) return;
    // una sola redirezione automatica per sessione (evita rimbalzi se l'utente torna indietro)
    try { if (sessionStorage.getItem('kh-auto')) return; sessionStorage.setItem('kh-auto', '1'); } catch (e) {}
    var dest = new URL(alts[target]).pathname; // stesso dominio della pagina corrente (utile anche in anteprima)
    location.replace(dest + location.search.replace(/^\?$/, '') + location.hash);
  } catch (e) {}
})();
