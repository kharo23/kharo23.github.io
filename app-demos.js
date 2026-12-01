/* Calcolatori dimostrativi delle pagine app (Rapportini, Manutenzioni, Giustafirma, Parcella). Nessun dato lascia la pagina. */
(function () {
  var lang = (document.documentElement.lang || 'it').slice(0, 2), loc = { it: 'it-IT', en: 'en-GB', es: 'es-ES' }[lang] || 'it-IT';
  function num(v) { v = String(v).replace(/\s/g, '').replace(',', '.'); var n = parseFloat(v); return isFinite(n) ? n : NaN; }
  function money(n) { return isFinite(n) ? n.toLocaleString(loc, { style: 'currency', currency: 'EUR' }) : '—'; }
  function r2(n) { return Math.round((n + Number.EPSILON) * 100) / 100; }
  function set(root, k, v) { var e = root.querySelector('[data-out="' + k + '"]'); if (e) e.textContent = v; }
  function val(root, k) { var e = root.querySelector('[data-in="' + k + '"]'); return e ? e.value : ''; }
  function fmtDate(d) { return d.toLocaleDateString(loc, { day: '2-digit', month: '2-digit', year: 'numeric', timeZone: 'UTC' }); }
  function addMonths(d, m) { var y = d.getUTCFullYear(), mo = d.getUTCMonth() + m, day = d.getUTCDate(); var last = new Date(Date.UTC(y, mo + 1, 0)).getUTCDate(); return new Date(Date.UTC(y, mo, Math.min(day, last))); }
  var calc = {
    hours: function (r) {
      var s = val(r, 'start').split(':'), e = val(r, 'end').split(':'), pause = num(val(r, 'pause')) || 0, rate = num(val(r, 'rate'));
      var a = +s[0] * 60 + +s[1], b = +e[0] * 60 + +e[1], mins = b - a - pause;
      if (!(mins >= 0) || isNaN(mins)) { set(r, 'net', '—'); set(r, 'labour', '—'); return; }
      var h = Math.floor(mins / 60), m = mins % 60;
      set(r, 'net', h + ' h' + (m ? ' ' + String(m).padStart(2, '0') + ' min' : ''));
      set(r, 'labour', money(r2((mins / 60) * rate)));
    },
    service: function (r) {
      var p = val(r, 'last').split('-'), months = parseInt(val(r, 'interval'), 10);
      if (p.length !== 3 || !months) return;
      var last = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])), due = addMonths(last, months);
      set(r, 'due', fmtDate(due));
      set(r, 'r30', fmtDate(new Date(due.getTime() - 30 * 864e5)));
      set(r, 'r7', fmtDate(new Date(due.getTime() - 7 * 864e5)));
    },
    letter: function (r) {
      var sel = r.querySelector('[data-in="type"]'), o = sel.options[sel.selectedIndex];
      set(r, 'letter', o.getAttribute('data-letter')); set(r, 'tests', o.getAttribute('data-tests'));
    },
    fee: function (r) {
      var fee = num(val(r, 'fee')), cp = num(val(r, 'cassa')), vp = num(val(r, 'iva')), wp = num(val(r, 'ritenuta'));
      if ([fee, cp, vp, wp].some(isNaN)) { ['cassa', 'base', 'iva', 'total', 'ritenuta', 'net'].forEach(function (k) { set(r, k, '—'); }); return; }
      var cassa = r2(fee * cp / 100), base = r2(fee + cassa), iva = r2(base * vp / 100), total = r2(base + iva), wh = r2(fee * wp / 100), net = r2(total - wh);
      set(r, 'cassa', money(cassa)); set(r, 'base', money(base)); set(r, 'iva', money(iva)); set(r, 'total', money(total)); set(r, 'ritenuta', '− ' + money(wh)); set(r, 'net', money(net));
    }
  };
  Array.prototype.forEach.call(document.querySelectorAll('[data-demo]'), function (root) {
    var f = calc[root.getAttribute('data-demo')]; if (!f) return;
    root.addEventListener('input', function () { f(root); }); root.addEventListener('change', function () { f(root); }); f(root);
  });
})();
