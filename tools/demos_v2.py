# -*- coding: utf-8 -*-
"""Sezione 'Provalo qui' (calcolatori dimostrativi) per le pagine di Rapportini, Manutenzioni, Giustafirma e Parcella.
La logica sta in /app-demos.js; qui solo marcatura e testi (it/en/es). Nessun dato lascia la pagina."""
import html
E = html.escape
IDX = {"it": 0, "en": 1, "es": 2}
HEAD = {"it": ("PROVALO QUI", "Una prova veloce, senza installare nulla.", "Calcolo dimostrativo: i dati restano nella pagina e non vengono inviati."),
        "en": ("TRY IT HERE", "A quick try, with nothing to install.", "Demo calculation: the data stays on the page and is never sent."),
        "es": ("PRUÉBALO AQUÍ", "Una prueba rápida, sin instalar nada.", "Cálculo de demostración: los datos se quedan en la página y no se envían.")}


def f_text(k, label, value, mode="decimal"):
    return f'<label>{E(label)}<input type="text" inputmode="{mode}" autocomplete="off" data-in="{k}" value="{value}"></label>'


def f_type(k, label, kind, value):
    return f'<label>{E(label)}<input type="{kind}" data-in="{k}" value="{value}"></label>'


def out(k, label, big=False):
    return f'<p class="v2-out{" big" if big else ""}"><span>{E(label)}</span><strong data-out="{k}">—</strong></p>'


DEMOS = {
 "rapportini-facili": dict(kind="hours",
    title=("Calcola ore e manodopera", "Work out hours and labour", "Calcula horas y mano de obra"),
    lead=("Imposta orari, pausa e tariffa: il totale si aggiorna da solo, come in un rapportino dell'app.", "Set times, break and rate: the total updates by itself, as in an app report.", "Ajusta horarios, pausa y tarifa: el total se actualiza solo, como en un parte de la app."),
    fields=lambda l: "".join([f_type("start", ("Inizio", "Start", "Inicio")[IDX[l]], "time", "08:30"), f_type("end", ("Fine", "End", "Fin")[IDX[l]], "time", "11:30"),
                              f_text("pause", ("Pausa (minuti)", "Break (minutes)", "Pausa (minutos)")[IDX[l]], "0"), f_text("rate", ("Tariffa oraria (€)", "Hourly rate (€)", "Tarifa por hora (€)")[IDX[l]], "45")]),
    outs=lambda l: out("net", ("Ore nette", "Net hours", "Horas netas")[IDX[l]]) + out("labour", ("Manodopera", "Labour", "Mano de obra")[IDX[l]], True)),
 "manutenzioni-facili": dict(kind="service",
    title=("Calcola la prossima scadenza", "Work out the next service date", "Calcula la próxima revisión"),
    lead=("Indica l'ultimo intervento e l'intervallo: ottieni la scadenza e le date dei promemoria.", "Enter the last service and the interval: you get the due date and the reminder dates.", "Indica la última intervención y el intervalo: obtienes la fecha y las fechas de los avisos."),
    fields=lambda l: f_type("last", ("Ultimo intervento", "Last service", "Última intervención")[IDX[l]], "date", "2026-03-15") + '<label>' + E(("Intervallo", "Interval", "Intervalo")[IDX[l]]) + '<select data-in="interval">' + "".join(f'<option value="{m}"{" selected" if m == 12 else ""}>{m} {("mesi", "months", "meses")[IDX[l]]}</option>' for m in (6, 12, 24)) + '</select></label>',
    outs=lambda l: out("due", ("Prossima scadenza", "Next due date", "Próxima fecha")[IDX[l]], True) + out("r30", ("Primo promemoria (30 giorni prima)", "First reminder (30 days before)", "Primer aviso (30 días antes)")[IDX[l]]) + out("r7", ("Secondo promemoria (7 giorni prima)", "Second reminder (7 days before)", "Segundo aviso (7 días antes)")[IDX[l]])),
 "giustafirma": dict(kind="letter",
    title=("Trova la lettera del tuo impianto", "Find your system's letter", "Encuentra la letra de tu instalación"),
    lead=("Scegli il tipo di impianto: vedi la lettera dell'art. 1 del D.M. 37/08 e le prove che di solito si registrano.", "Pick the type of system: see the letter of Article 1 of D.M. 37/08 and the tests that are usually recorded.", "Elige el tipo de instalación: ves la letra del art. 1 del D.M. 37/08 y las pruebas que suelen registrarse."),
    fields=lambda l: '<label>' + E(("Tipo di impianto", "Type of system", "Tipo de instalación")[IDX[l]]) + '<select data-in="type">' + "".join(
        f'<option data-letter="{L}" data-tests="{E(T[IDX[l]], quote=True)}">{E(N[IDX[l]])}</option>' for L, N, T in [
         ("A", ("Elettrico, fotovoltaico, automazione cancelli", "Electrical, photovoltaic, gate automation", "Eléctrico, fotovoltaico, automatización de puertas"), ("continuità dei conduttori di protezione, resistenza di isolamento, intervento dei differenziali", "continuity of protective conductors, insulation resistance, RCD tripping", "continuidad de los conductores de protección, resistencia de aislamiento, disparo de los diferenciales")),
         ("B", ("Radiotelevisivo, antenne, segnali tv, telefono e dati", "Radio/TV, antennas, TV, phone and data signals", "Radio/TV, antenas, señales de TV, teléfono y datos"), ("dipendono dall'impianto", "depend on the system", "dependen de la instalación")),
         ("C", ("Riscaldamento, climatizzazione, canne fumarie", "Heating, air conditioning, flues", "Calefacción, climatización, chimeneas"), ("misura di tiraggio e verifica della ventilazione", "flue draught measurement and ventilation check", "medición del tiro y comprobación de la ventilación")),
         ("D", ("Idrico e sanitario", "Water and sanitary", "Agua y saneamiento"), ("pressione dell'impianto idraulico", "water system pressure", "presión de la instalación de agua")),
         ("E", ("Gas (metano o GPL)", "Gas (natural gas or LPG)", "Gas (natural o GLP)"), ("prova di tenuta del gas e verifica della ventilazione", "gas tightness test and ventilation check", "prueba de estanqueidad del gas y comprobación de la ventilación")),
         ("F", ("Sollevamento (ascensori, montacarichi)", "Lifting (lifts, hoists)", "Elevación (ascensores, montacargas)"), ("dipendono dall'impianto", "depend on the system", "dependen de la instalación")),
         ("G", ("Antincendio", "Fire protection", "Protección contra incendios"), ("dipendono dall'impianto", "depend on the system", "dependen de la instalación"))]) + '</select></label>'
        + f'<p class="demo-note">{E(("Orientativo: la scelta delle prove spetta all’impresa e al Responsabile Tecnico.", "Indicative only: the choice of tests is up to the company and the Technical Manager.", "Orientativo: la elección de las pruebas corresponde a la empresa y al Responsable Técnico.")[IDX[l]])}</p>',
    outs=lambda l: out("letter", ("Lettera dell'articolo 1", "Letter of Article 1", "Letra del artículo 1")[IDX[l]], True) + out("tests", ("Prove di solito registrate", "Tests usually recorded", "Pruebas que suelen registrarse")[IDX[l]])),
 "parcella-facile": dict(kind="fee",
    title=("Calcola cassa, IVA e ritenuta", "Work out contribution, VAT and withholding", "Calcula cotización, IVA y retención"),
    lead=("Inserisci il compenso e le aliquote: ottieni totale e netto da pagare, come nell'app.", "Enter the fee and the rates: you get the total and the net amount payable, as in the app.", "Introduce los honorarios y los tipos: obtienes el total y el neto a pagar, como en la app."),
    fields=lambda l: "".join([f_text("fee", ("Compenso (€)", "Fee (€)", "Honorarios (€)")[IDX[l]], "2920"), f_text("cassa", ("Cassa previdenziale (%)", "Social-security contribution (%)", "Cotización a la caja (%)")[IDX[l]], "4"),
                              f_text("iva", ("IVA (%)", "VAT (%)", "IVA (%)")[IDX[l]], "22"), f_text("ritenuta", ("Ritenuta d'acconto (%)", "Withholding tax (%)", "Retención (%)")[IDX[l]], "20")])
        + f'<p class="demo-note">{E(("Esempio illustrativo: aliquote e basi di calcolo dipendono dalla tua categoria e dal regime. Chiedi al tuo commercialista.", "Illustrative example: rates and calculation bases depend on your category and regime. Ask your accountant.", "Ejemplo ilustrativo: los tipos y las bases de cálculo dependen de tu categoría y régimen. Consulta a tu asesor.")[IDX[l]])}</p>',
    outs=lambda l: "".join([out("cassa", ("Cassa", "Contribution", "Cotización")[IDX[l]]), out("base", ("Imponibile IVA", "VAT base", "Base del IVA")[IDX[l]]), out("iva", "IVA" if l != "en" else "VAT"),
                            out("total", ("Totale", "Total", "Total")[IDX[l]]), out("ritenuta", ("Ritenuta d'acconto", "Withholding tax", "Retención")[IDX[l]]), out("net", ("Netto da pagare", "Net payable", "Neto a pagar")[IDX[l]], True)])),
}


def demo_block(slug, lang, root):
    d = DEMOS[slug]; i = IDX[lang]; label, sub, note = HEAD[lang]
    return f'''    <section class="container v2-demo-wrap" id="prova">
      <div class="product-demo v2-demo" data-demo="{d["kind"]}">
        <div>
          <span class="section-label">{label}</span>
          <h2>{E(d["title"][i])}</h2>
          <p>{E(d["lead"][i])}</p>
          {d["fields"](lang)}
        </div>
        <div class="demo-result v2-results" aria-live="polite">
          {d["outs"](lang)}
          <small>{E(note)}</small>
        </div>
      </div>
    </section>
    <script src="{root}app-demos.js?v=20261201" defer></script>
'''
