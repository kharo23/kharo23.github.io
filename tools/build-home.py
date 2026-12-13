#!/usr/bin/env python3
"""Genera la home inglese (en/index.html) e spagnola (es/index.html) a partire da index.html (italiano).

La home italiana e' la fonte di verita': ogni modifica si fa li', poi si rilancia
    python3 tools/build-home.py
Ogni stringa italiana della tabella TR deve comparire ALMENO una volta nel sorgente
(altrimenti lo script si ferma): cosi' una frase modificata in italiano non resta
silenziosamente non tradotta.
"""
import re, sys, json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / "index.html").read_text()

# (italiano, inglese, spagnolo) — sottostringhe esatte del sorgente HTML
TR = [
 # ---- head ----
 ('<title>Kharonte Studio — App native iOS e Android indipendenti</title>', '<title>Kharonte Studio — Independent native iOS &amp; Android apps</title>', '<title>Kharonte Studio — Apps nativas independientes iOS y Android</title>'),
 ('Dieci app: Preventivi, Rapportini, Manutenzioni, Giustafirma, Saltworth, Padel, Aegis, FlipEven, Wynd (iOS e Android; Wynd solo iOS) e Parcella Facile (Mac e Windows). Kharonte Studio.', 'Ten apps: Preventivi, Work Orders, Maintenance, Giustafirma, Saltworth, Padel, Aegis, FlipEven, Wynd (iOS, Android; Wynd iOS only) & Parcella Facile (Mac, Windows). Kharonte Studio.', 'Diez apps: Preventivi, Partes de Trabajo, Mantenimiento, Giustafirma, Saltworth, Padel, Aegis, FlipEven, Wynd (iOS, Android; Wynd solo iOS) y Parcella Facile (Mac, Windows).'),
 ('content="Kharonte Studio — App native iOS e Android indipendenti"', 'content="Kharonte Studio — Independent native iOS &amp; Android apps"', 'content="Kharonte Studio — Apps nativas independientes iOS y Android"'),
 ('App native per lavoro, sport e benessere create da @kharonteAppDev per iOS e Android.', 'Native apps for productivity, sports, and daily mindfulness by @kharonteAppDev.', 'Apps nativas para productividad, deporte y bienestar creadas por @kharonteAppDev para iOS y Android.'),
 ('"description": "Kharonte Studio crea app native indipendenti, veloci e senza abbonamenti nascosti per lavoro, sport e benessere."',
  '"description": "Kharonte Studio builds independent, fast native apps with no hidden subscriptions for work, sport and wellbeing."',
  '"description": "Kharonte Studio crea apps nativas independientes y rápidas, sin suscripciones ocultas, para trabajo, deporte y bienestar."'),
 # ---- accessibilita / nav ----
 ('Vai al contenuto', 'Skip to content', 'Ir al contenido'),
 ('aria-label="Navigazione principale"', 'aria-label="Main navigation"', 'aria-label="Navegación principal"'),
 ('>Prodotti</a>', '>Products</a>', '>Productos</a>'),
 ('>Chi sono</a>', '>About</a>', '>Sobre mí</a>'),
 ('Contattami ↗', 'Contact me ↗', 'Contáctame ↗'),
 # ---- hero ----
 ('aria-label="Dieci app. Una sola mano."', 'aria-label="Ten apps. One maker."', 'aria-label="Diez apps. Una sola mano."'),
 ('<span class="w">Dieci app.</span>', '<span class="w">Ten apps.</span>', '<span class="w">Diez apps.</span>'),
 ('<span class="w">Una sola <em>mano.</em></span>', '<span class="w">One <em>maker.</em></span>', '<span class="w">Una sola <em>mano.</em></span>'),
 ('<strong>Design, codice, store. Tutto da solo.</strong> Dieci prodotti reali per lavoro, sport e benessere. Non ti chiedo di crederci: qui sotto ne puoi provare cinque dal vivo.',
  '<strong>Design, code, store. All by myself.</strong> Ten real products for work, sport and wellbeing. I won\'t ask you to take my word for it: down below, you can try five of them live.',
  '<strong>Diseño, código, tiendas. Todo en solitario.</strong> Diez productos reales para trabajo, deporte y bienestar. No te pido que me creas: aquí abajo puedes probar cinco en directo.'),
 ('Prova le app <span', 'Try the apps <span', 'Prueba las apps <span'),
 ('Il codice su GitHub ↗', 'Code on GitHub ↗', 'El código en GitHub ↗'),
 ('aria-label="Le app in orbita attorno a Caronte. Scegline una per provarla o aprirne la scheda."', 'aria-label="The apps orbiting Charon. Pick one to try it or open its page."', 'aria-label="Las apps orbitando Caronte. Elige una para probarla o abrir su ficha."'),
 ("Tocca un'app per provarla", 'Tap an app to try it', 'Toca una app para probarla'),
 ('Non leggere. Prova.', "Don't read. Try.", 'No leer. Probar.'),
 # ---- banco di prova ----
 ('aria-label="Il banco di prova"', 'aria-label="The test bench"', 'aria-label="El banco de pruebas"'),
 ('Il banco <em>di prova.</em>', 'The test <em>bench.</em>', 'El banco <em>de pruebas.</em>'),
 ('Ogni app è qui in miniatura e funziona sul serio: calcola, genera, respira. Tutto gira nel tuo browser, nessun dato lascia questa pagina.',
  'Every app is here in miniature, and it works for real: it calculates, generates, breathes. Everything runs in your browser, no data leaves this page.',
  'Cada app está aquí en miniatura y funciona de verdad: calcula, genera, respira. Todo se ejecuta en tu navegador, ningún dato sale de esta página.'),
 ('aria-label="Scegli un\'app"', 'aria-label="Choose an app"', 'aria-label="Elige una app"'),
 ('<small>Genera un PDF</small>', '<small>Generate a PDF</small>', '<small>Genera un PDF</small>'),
 ('<small>Calcola il margine</small>', '<small>Work out the margin</small>', '<small>Calcula el margen</small>'),
 ('<small>Organizza un torneo</small>', '<small>Run a tournament</small>', '<small>Organiza un torneo</small>'),
 ('<small>Respira con me</small>', '<small>Breathe with me</small>', '<small>Respira conmigo</small>'),
 ('<small>Vendi senza perdere</small>', '<small>Never sell at a loss</small>', '<small>Vende sin pérdidas</small>'),
 ('Preventivi in PDF dal telefono, anche senza rete. Quanto ci metti a farne uno?', 'Quotes as PDF straight from your phone, even without a signal. How long does it take you to make one?', 'Presupuestos en PDF desde el móvil, incluso sin conexión. ¿Cuánto tardas en hacer uno?'),
 ('secondi · parte alla prima battuta', 'seconds · starts at your first keystroke', 'segundos · empieza con la primera pulsación'),
 ('<label for="pv-client">Cliente</label>', '<label for="pv-client">Client</label>', '<label for="pv-client">Cliente</label>'),
 ('panel-label">Voci</span>', 'panel-label">Items</span>', 'panel-label">Conceptos</span>'),
 ('+ Aggiungi voce', '+ Add item', '+ Añadir concepto'),
 ('<label for="pv-vat">IVA</label>', '<label for="pv-vat">VAT</label>', '<label for="pv-vat">IVA</label>'),
 ('>Esente</option>', '>Exempt</option>', '>Exento</option>'),
 ('Genera il PDF ↓', 'Generate the PDF ↓', 'Generar el PDF ↓'),
 ('>Ricomincia</button>', '>Start over</button>', '>Empezar de nuevo</button>'),
 ('Il PDF viene creato sul tuo dispositivo, nessun server coinvolto.', 'The PDF is created on your device, no server involved.', 'El PDF se crea en tu dispositivo, sin ningún servidor.'),
 ('aria-label="Anteprima del preventivo"', 'aria-label="Quote preview"', 'aria-label="Vista previa del presupuesto"'),
 ('PREVENTIVO N. 104', 'QUOTE NO. 104', 'PRESUPUESTO N.º 104'),
 ('<th>Descrizione</th><th>Q.tà</th><th>Importo</th>', '<th>Description</th><th>Qty</th><th>Amount</th>', '<th>Descripción</th><th>Cant.</th><th>Importe</th>'),
 ('<span>Imponibile</span>', '<span>Subtotal</span>', '<span>Base imponible</span>'),
 ('<span id="pv-vatl">IVA 22%</span>', '<span id="pv-vatl">VAT 22%</span>', '<span id="pv-vatl">IVA 22%</span>'),
 ('<span>Totale</span>', '<span>Total</span>', '<span>Total</span>'),
 ("Nell'app: archivio clienti, firma, logo, PDF. Qui solo l'assaggio.", 'In the app: client archive, signature, logo, PDF. Here, just a taste.', 'En la app: archivo de clientes, firma, logo, PDF. Aquí, solo un adelanto.'),
 ("Com'è nell'app", 'See it in the app', 'Cómo es en la app'),
 ('alt="Schermata reale dell\'app"', 'alt="Real screenshot of the app"', 'alt="Captura real de la app"'),
 ('Scopri Preventivi Facili →', 'Discover Preventivi Facili →', 'Descubre Preventivi Facili →'),
 ('Scheda completa di Preventivi Facili →', 'Full details of Preventivi Facili →', 'Ficha completa de Preventivi Facili →'),
 ('Scopri Rapportini Facili →', 'Discover Rapportini Facili →', 'Descubre Rapportini Facili →'),
 ('Scopri Giustafirma →', 'Discover Giustafirma →', 'Descubre Giustafirma →'),
 ('Scopri Manutenzioni Facili →', 'Discover Manutenzioni Facili →', 'Descubre Manutenzioni Facili →'),
 ('Scheda completa di Saltworth →', 'Full details of Saltworth →', 'Ficha completa de Saltworth →'),
 ('Scheda completa di Padel Match Manager →', 'Full details of Padel Match Manager →', 'Ficha completa de Padel Match Manager →'),
 ('Scheda completa di Aegis →', 'Full details of Aegis →', 'Ficha completa de Aegis →'),
 ('Scheda completa di FlipEven →', 'Full details of FlipEven →', 'Ficha completa de FlipEven →'),
 ('Food cost reale, margini e menu engineering per chef, bar e ristoranti. Muovi i prezzi e guarda cosa succede.', 'Real food cost, margins and menu engineering for chefs, bars and restaurants. Move the prices and see what happens.', 'Food cost real, márgenes e ingeniería de menú para chefs, bares y restaurantes. Mueve los precios y mira qué pasa.'),
 ('panel-label">Scegli un piatto</span>', 'panel-label">Pick a dish</span>', 'panel-label">Elige un plato</span>'),
 ('>Costo ingredienti</label>', '>Ingredient cost</label>', '>Coste de ingredientes</label>'),
 ('>Prezzo in carta (IVA incl.)</label>', '>Menu price (VAT incl.)</label>', '>Precio en carta (IVA incl.)</label>'),
 ('<span class="mono">margine</span>', '<span class="mono">margin</span>', '<span class="mono">margen</span>'),
 ('<span>Margine lordo / piatto</span>', '<span>Gross margin / dish</span>', '<span>Margen bruto / plato</span>'),
 ('<span>Prezzo al 30%</span>', '<span>Price at 30%</span>', '<span>Precio al 30%</span>'),
 ("Nell'app: ricette, fornitori, schede tecniche, menu engineering.", 'In the app: recipes, suppliers, spec sheets, menu engineering.', 'En la app: recetas, proveedores, fichas técnicas, ingeniería de menú.'),
 ('Americano senza fogli e calcolatrice. Scegli i giocatori: ogni coppia gioca insieme una volta sola.', 'Americano without paper sheets or a calculator. Pick the players: each pair plays together only once.', 'Americano sin hojas ni calculadora. Elige los jugadores: cada pareja juega junta una sola vez.'),
 ('panel-label">Giocatori</span>', 'panel-label">Players</span>', 'panel-label">Jugadores</span>'),
 ('aria-label="Numero di giocatori"', 'aria-label="Number of players"', 'aria-label="Número de jugadores"'),
 ('Genera i turni</button>', 'Generate rounds</button>', 'Generar rondas</button>'),
 ('Simula il torneo</button>', 'Simulate the tournament</button>', 'Simular el torneo</button>'),
 ("Nell'app: Mexicano, gironi, classifica live, condivisione.", 'In the app: Mexicano, group stages, live standings, sharing.', 'En la app: Mexicano, grupos, clasificación en vivo, compartir.'),
 ('Respirazione guidata, suoni e diario privato. Segui il fiore di loto: tutta la scena respira con te.', 'Guided breathing, sounds and a private journal. Follow the lotus: the whole scene breathes with you.', 'Respiración guiada, sonidos y diario privado. Sigue el círculo: toda la escena respira contigo.'),
 ('<span id="ae-phase">Pronto</span>', '<span id="ae-phase">Ready</span>', '<span id="ae-phase">Listo</span>'),
 ('aria-label="Schema di respiro"', 'aria-label="Breathing pattern"', 'aria-label="Patrón de respiración"'),
 ('>Inizia a respirare</button>', '>Start breathing</button>', '>Empezar a respirar</button>'),
 ('Cicli completati: 0', 'Cycles completed: 0', 'Ciclos completados: 0'),
 ("Nell'app: suoni, diario, statistiche. Zero pubblicità.", 'In the app: sounds, journal, stats. No ads.', 'En la app: sonidos, diario, estadísticas. Sin publicidad.'),
 ('Prima di comprare, scopri a che prezzo devi rivendere. Basta vendite in perdita.', 'Before you buy, find out the price you need to resell at. No more selling at a loss.', 'Antes de comprar, descubre a qué precio debes revender. Se acabaron las ventas con pérdidas.'),
 ('>Acquisto €</label>', '>Purchase €</label>', '>Compra €</label>'),
 ('>Vendita €</label>', '>Sale €</label>', '>Venta €</label>'),
 ('>Spedizione €</label>', '>Shipping €</label>', '>Envío €</label>'),
 ('panel-label">Commissione piattaforma</span>', 'panel-label">Platform fee</span>', 'panel-label">Comisión de plataforma</span>'),
 ("Percentuali di esempio: nell'app imposti quelle reali di ogni piattaforma.", 'Example percentages: in the app you set the real ones for each platform.', 'Porcentajes de ejemplo: en la app configuras los reales de cada plataforma.'),
 ('panel-label">Utile netto</span>', 'panel-label">Net profit</span>', 'panel-label">Beneficio neto</span>'),
 ('></i>Acquisto</span>', '></i>Purchase</span>', '></i>Compra</span>'),
 ('></i>Spedizione</span>', '></i>Shipping</span>', '></i>Envío</span>'),
 ('></i>Commissione</span>', '></i>Fee</span>', '></i>Comisión</span>'),
 ('></i>Utile</span>', '></i>Profit</span>', '></i>Beneficio</span>'),
 ('<span>Pareggio</span>', '<span>Break-even</span>', '<span>Equilibrio</span>'),
 ('<span>Margine</span>', '<span>Margin</span>', '<span>Margen</span>'),
 ("Nell'app: inventario, storico vendite, cataloghi.", 'In the app: inventory, sales history, catalogs.', 'En la app: inventario, historial de ventas, catálogos.'),
 # ---- manifesto ----
 ('aria-label="Manifesto"', 'aria-label="Manifesto"', 'aria-label="Manifiesto"'),
 ("mani-lead rv\">Chi c'è dietro</p>", "mani-lead rv\">Who's behind it</p>", 'mani-lead rv\">Quién hay detrás</p>'),
 ("Un designer, uno sviluppatore e chi gestisce gli store. Sono la stessa persona. Per questo ogni app è piccola, veloce, privata e finita fino all'ultimo pixel.",
  'A designer, a developer and whoever manages the app stores. They are the same person. That is why every app is small, fast, private and finished down to the last pixel.',
  'Un diseñador, un desarrollador y quien gestiona las tiendas de apps. Son la misma persona. Por eso cada app es pequeña, rápida, privada y está acabada hasta el último píxel.'),
 # ---- sugli store ----
 ('aria-label="Le app sul telefono"', 'aria-label="The apps on your phone"', 'aria-label="Las apps en tu móvil"'),
 ('Così appaiono <em>sul telefono.</em>', 'This is how they look <em>on your phone.</em>', 'Así se ven <em>en tu móvil.</em>'),
 ('Schermate reali, non mockup. Trascina per scorrere e tocca per aprire la scheda.', 'Real screenshots, not mockups. Drag to scroll and tap to open the page.', 'Capturas reales, no mockups. Arrastra para desplazarte y toca para abrir la ficha.'),
 ('aria-label="Scorri le schermate"', 'aria-label="Scroll the screenshots"', 'aria-label="Desplazar las capturas"'),
 ('aria-label="Precedente"', 'aria-label="Previous"', 'aria-label="Anterior"'),
 ('aria-label="Successiva"', 'aria-label="Next"', 'aria-label="Siguiente"'),
 ('alt="Preventivi Facili: dettaglio di un preventivo con voci e totali"', 'alt="Preventivi Facili: quote detail with items and totals"', 'alt="Preventivi Facili: importe aceptado y presupuestos recientes"'),
 ('alt="Saltworth: food cost e margini"', 'alt="Saltworth: food cost and margins"', 'alt="Saltworth: food cost y márgenes"'),
 ('alt="Padel Match Manager: torneo in corso"', 'alt="Padel Match Manager: tournament in progress"', 'alt="Padel Match Manager: torneo en curso"'),
 ('alt="Aegis: respirazione guidata"', 'alt="Aegis: guided breathing"', 'alt="Aegis: respiración guiada"'),
 ('alt="Rapportini Facili: ore lavorate e rapportini da firmare"', 'alt="Work Orders: hours worked and reports to sign"', 'alt="Partes de Trabajo: horas trabajadas y partes por firmar"'),
 ('alt="Manutenzioni Facili: scadenze degli impianti"', 'alt="Maintenance: equipment service dates"', 'alt="Mantenimiento: revisiones de instalaciones"'),
 ('alt="Giustafirma: dichiarazione di conformità in PDF"', 'alt="Giustafirma: declaration of conformity in PDF"', 'alt="Giustafirma: declaración de conformidad en PDF"'),
 ('<span class="mono">Cantieri</span>', '<span class="mono">Job sites</span>', '<span class="mono">Obras</span>'),
 ('<span class="mono">Scadenze</span>', '<span class="mono">Service dates</span>', '<span class="mono">Revisiones</span>'),
 ('<span class="mono">Lavoro</span>', '<span class="mono">Work</span>', '<span class="mono">Trabajo</span>'),
 ('<span class="mono">Cucina</span>', '<span class="mono">Kitchen</span>', '<span class="mono">Cocina</span>'),
 ('<span class="mono">Reselling</span>', '<span class="mono">Reselling</span>', '<span class="mono">Reventa</span>'),
 ('FlipEven · Reselling', 'FlipEven · Reselling', 'FlipEven · Reventa'),
 ('<span class="mono">Sport</span>', '<span class="mono">Sport</span>', '<span class="mono">Deporte</span>'),
 ('aria-label="FlipEven: guadagno netto reale +65,00 € su una vendita a 110 €"', 'aria-label="FlipEven: real net profit of €65.00 on a €110 sale"', 'aria-label="FlipEven: beneficio neto real de 65,00 € en una venta de 110 €"'),
 ('<strong>Sai quanto<br>guadagni davvero</strong>', '<strong>Know what<br>you really earn</strong>', '<strong>Sabe cuánto<br>ganas de verdad</strong>'),
 ('<span class="mono">Mac e Windows</span>', '<span class="mono">Mac and Windows</span>', '<span class="mono">Mac y Windows</span>'),
 ('Food cost, margini e menu engineering per chi cucina.', 'Food cost, margins and menu engineering for kitchens.', 'Food cost, márgenes e ingeniería de menú para cocinas.'),
 ('Tornei di padel Americano e Mexicano, senza fogli di calcolo.', 'Americano and Mexicano padel tournaments, no spreadsheets.', 'Torneos de pádel Americano y Mexicano, sin hojas de cálculo.'),
 ('Respirazione guidata, meditazioni e diario privato.', 'Guided breathing, meditations and a private journal.', 'Respiración guiada, meditaciones y diario privado.'),
 ('Prezzo di pareggio e guadagno netto per chi rivende.', 'Break-even price and net profit for resellers.', 'Precio de equilibrio y beneficio neto para quien revende.'),
 ('Preventivi e parcelle proforma per professionisti, su Mac e Windows.', 'Quotes and pro-forma fees for professionals, on Mac and Windows.', 'Presupuestos y minutas proforma para profesionales, en Mac y Windows.'),
 ('aria-label="Le app per chi lavora sul campo"', 'aria-label="Apps for people who work in the field"', 'aria-label="Apps para quien trabaja en campo"'),
 ('Dal preventivo al richiamo: <em>il lavoro, in quattro app.</em>', 'From quote to call-back: <em>the job, in four apps.</em>', 'Del presupuesto al aviso: <em>el trabajo, en cuatro apps.</em>'),
 ('Per artigiani, impiantisti e tecnici: ognuna funziona da sola, insieme coprono tutto il giro del lavoro. Offline, senza account, dal telefono.', 'For tradespeople, installers and technicians: each one works on its own, together they cover the whole job cycle. Offline, no account, from your phone.', 'Para profesionales, instaladores y técnicos: cada una funciona sola y juntas cubren todo el ciclo del trabajo. Sin conexión, sin cuenta, desde el móvil.'),
 ('Anche per i liberi professionisti: <a href="./parcella-facile/">Parcella Facile</a>, preventivi e parcelle proforma su Mac e Windows →', 'Also for freelancers: <a href="./parcella-facile/">Parcella Facile</a>, quotes and pro-forma fees on Mac and Windows →', 'También para autónomos: <a href="./parcella-facile/">Parcella Facile</a>, presupuestos y minutas proforma en Mac y Windows →'),
 ('Le app per artigiani <span', 'Apps for tradespeople <span', 'Apps para profesionales <span'),
 ('Le altre app <em>dello studio.</em>', 'The studio\'s <em>other apps.</em>', 'Las <em>otras apps</em> del estudio.'),
 ('Per professionisti, cucina, sport, respiro, rivendita e riunioni. Ognuna ha la sua scheda.', 'For professionals, kitchens, sport, breathing and resale. Each one has its own page.', 'Para profesionales, cocina, deporte, respiración, reventa y reuniones. Cada una tiene su propia ficha.'),
 ('aria-label="Le altre app"', 'aria-label="The other apps"', 'aria-label="Las otras apps"'),
 ('1 · Prima del lavoro', '1 · Before the job', '1 · Antes del trabajo'),
 ('Preventivi PDF in 30 secondi, con logo, IVA e firma.', 'PDF quotes in 30 seconds, with logo, VAT and signature.', 'Presupuestos PDF en 30 segundos, con logo, IVA y firma.'),
 ('2 · Durante il lavoro', '2 · During the job', '2 · Durante el trabajo'),
 ('Ore, materiali, foto prima e dopo e firma del cliente sullo schermo.', 'Hours, materials, before and after photos and the client’s on-screen signature.', 'Horas, materiales, fotos antes y después y firma del cliente en pantalla.'),
 ('3 · A fine lavori', '3 · When the job is done', '3 · Al terminar la obra'),
 ('La dichiarazione di conformità D.M. 37/08 in PDF, compilata in cantiere.', 'The Italian D.M. 37/08 declaration of conformity in PDF, filled in on site.', 'La declaración de conformidad italiana D.M. 37/08 en PDF, rellenada en la obra.'),
 ('4 · Dopo il lavoro', '4 · After the job', '4 · Después del trabajo'),
 ('Scadenze degli impianti e promemoria WhatsApp per richiamare i clienti.', 'Equipment service dates and WhatsApp reminders to call clients back.', 'Revisiones de las instalaciones y avisos por WhatsApp para volver a llamar a los clientes.'),
 ('Guide e modelli gratuiti per il tuo lavoro: <a href="./guide/rapportino-di-cantiere/">rapportino di cantiere</a>, <a href="./guide/scadenze-manutenzione-impianti/">scadenzario manutenzioni</a>, <a href="./guide/dichiarazione-conformita-dm-37-08/">dichiarazione di conformità D.M. 37/08</a> →',
  'Free guides and templates for your work: <a href="./guide/rapportino-di-cantiere/">job report</a>, <a href="./guide/scadenze-manutenzione-impianti/">service scheduler</a>, <a href="./guide/dichiarazione-conformita-dm-37-08/">D.M. 37/08 declaration of conformity</a> →',
  'Guías y plantillas gratuitas para tu trabajo: <a href="./guide/rapportino-di-cantiere/">parte de trabajo</a>, <a href="./guide/scadenze-manutenzione-impianti/">calendario de revisiones</a>, <a href="./guide/dichiarazione-conformita-dm-37-08/">declaración de conformidad D.M. 37/08</a> →'),
 ('alt="FlipEven: calcolo del guadagno netto di una vendita"', 'alt="FlipEven: net profit calculation for a sale"', 'alt="FlipEven: cálculo del beneficio neto de una venta"'),
 # ---- tre mestieri ----
 ('aria-label="Tre mestieri, una persona"', 'aria-label="Three jobs, one person"', 'aria-label="Tres oficios, una persona"'),
 ('Tre mestieri, <em>una persona.</em>', 'Three jobs, <em>one person.</em>', 'Tres oficios, <em>una persona.</em>'),
 ('Scegli un cappello e guarda lo stesso prodotto da tre lati: come lo disegno, come lo scrivo, come lo porto sugli store.', 'Pick a hat and look at the same product from three sides: how I design it, how I write it, how I bring it to the stores.', 'Elige un sombrero y mira el mismo producto desde tres lados: cómo lo diseño, cómo lo escribo, cómo lo llevo a las tiendas.'),
 ('aria-label="Scegli un mestiere"', 'aria-label="Choose a job"', 'aria-label="Elige un oficio"'),
 ('<strong>Design</strong>', '<strong>Design</strong>', '<strong>Diseño</strong>'),
 ('Ogni schermata è pensata per il gesto che farai davvero, con il pollice, in piedi, di fretta.', "Every screen is made for the gesture you'll really make: thumb in hand, standing up, in a hurry.", 'Cada pantalla está pensada para el gesto que harás de verdad: con el pulgar, de pie, con prisa.'),
 ('<strong>Codice</strong>', '<strong>Code</strong>', '<strong>Código</strong>'),
 ('App native, offline, con i calcoli sul telefono. I tuoi contenuti restano sul dispositivo.', 'Native apps, offline, with the calculations on your phone. Your content stays on your device.', 'Apps nativas, offline, con los cálculos en el móvil. Tus contenidos se quedan en el dispositivo.'),
 ('<strong>Store</strong>', '<strong>Store</strong>', '<strong>Tiendas</strong>'),
 ('Build, test, revisione, scheda, screenshot, assistenza. Rispondo io, direttamente.', 'Build, testing, review, listing, screenshots, support. I reply directly.', 'Compilación, pruebas, revisión, ficha, capturas, soporte. Respondo yo, directamente.'),
 ('alt="Saltworth: schermata principale"', 'alt="Saltworth: main screen"', 'alt="Saltworth: pantalla principal"'),
 ('<em>Un solo dato in primo piano</em>', '<em>One number up front</em>', '<em>Un solo dato en primer plano</em>'),
 ('<em>Etichette piccole, numeri grandi</em>', '<em>Small labels, big numbers</em>', '<em>Etiquetas pequeñas, números grandes</em>'),
 ('<em>Azioni in basso, a portata di pollice</em>', '<em>Actions at the bottom, within thumb reach</em>', '<em>Acciones abajo, al alcance del pulgar</em>'),
 ('<em>Colore = stato: verde bene, rosso attenzione</em>', '<em>Color = status: green good, red warning</em>', '<em>Color = estado: verde bien, rojo atención</em>'),
 ('La logica della demo di Saltworth, semplificata', 'Saltworth demo logic, simplified', 'La lógica de la demo de Saltworth, simplificada'),
 ('aria-label="Codice di esempio"', 'aria-label="Example code"', 'aria-label="Código de ejemplo"'),
 ('''<span class="c">// Il calcolo che hai appena visto</span>
<span class="k">double</span> <span class="f">margine</span>(<span class="k">double</span> costo, <span class="k">double</span> prezzo) {
  <span class="k">final</span> netto = prezzo / <span class="n">1.10</span>; <span class="c">// IVA 10%</span>
  <span class="k">return</span> (netto - costo) / netto * <span class="n">100</span>;
}

<span class="k">if</span> (costo / netto &gt; <span class="n">0.30</span>) {
  <span class="f">avvisa</span>(<span class="s">'Stai regalando margine'</span>);
}''',
  '''<span class="c">// The calculation you just saw</span>
<span class="k">double</span> <span class="f">margin</span>(<span class="k">double</span> cost, <span class="k">double</span> price) {
  <span class="k">final</span> net = price / <span class="n">1.10</span>; <span class="c">// 10% VAT</span>
  <span class="k">return</span> (net - cost) / net * <span class="n">100</span>;
}

<span class="k">if</span> (cost / net &gt; <span class="n">0.30</span>) {
  <span class="f">warn</span>(<span class="s">'You are giving away margin'</span>);
}''',
  '''<span class="c">// El cálculo que acabas de ver</span>
<span class="k">double</span> <span class="f">margen</span>(<span class="k">double</span> coste, <span class="k">double</span> precio) {
  <span class="k">final</span> neto = precio / <span class="n">1.10</span>; <span class="c">// IVA 10%</span>
  <span class="k">return</span> (neto - coste) / neto * <span class="n">100</span>;
}

<span class="k">if</span> (coste / neto &gt; <span class="n">0.30</span>) {
  <span class="f">avisa</span>(<span class="s">'Estás regalando margen'</span>);
}'''),
 ('Prova: costo <output', 'Try it: cost <output', 'Pruébalo: coste <output'),
 ('· prezzo € 16,00</label>', '· price €16.00</label>', '· precio 16,00 €</label>'),
 ('<span>margine(<b id="try-c">', '<span>margin(<b id="try-c">', '<span>margen(<b id="try-c">'),
 ('<span class="chip soon">Dati sul dispositivo</span>', '<span class="chip soon">Data on device</span>', '<span class="chip soon">Datos en el dispositivo</span>'),
 ('<span class="chip soon">Nessuna pubblicità</span>', '<span class="chip soon">No ads</span>', '<span class="chip soon">Sin publicidad</span>'),
 ('<span>Build</span>', '<span>Build</span>', '<span>Compilación</span>'),
 ('<span>Test su dispositivo</span>', '<span>Device testing</span>', '<span>Pruebas en dispositivo</span>'),
 ('<span>Revisione store</span>', '<span>Store review</span>', '<span>Revisión de tienda</span>'),
 ('<span>Pubblicata</span>', '<span>Published</span>', '<span>Publicada</span>'),
 ('<span>Food cost, margini e menu engineering</span>', '<span>Food cost, margins and menu engineering</span>', '<span>Food cost, márgenes e ingeniería de menú</span>'),
 ('class="get" href="./saltworth/">Scheda</a>', 'class="get" href="./saltworth/">Details</a>', 'class="get" href="./saltworth/">Ficha</a>'),
 ('alt="Wynd: elenco delle registrazioni trascritte"', 'alt="Wynd: list of transcribed recordings"', 'alt="Wynd: lista de grabaciones transcritas"'),
 ('Wynd <span class="mono">Appunti</span>', 'Wynd <span class="mono">Notes</span>', 'Wynd <span class="mono">Notas</span>'),
 ('<span class="mono">Appunti · iOS</span>', '<span class="mono">Notes · iOS</span>', '<span class="mono">Notas · iOS</span>'),
 ('Riunioni e vocali trascritti e riassunti sul telefono.', 'Meetings and voice notes transcribed and summarised on your phone.', 'Reuniones y notas de voz transcritas y resumidas en el móvil.'),
 # ---- FAQ e social ----
 ('Domande <em>frequenti.</em>', 'Frequently asked <em>questions.</em>', 'Preguntas <em>frecuentes.</em>'),
 ('Le risposte brevi a quello che mi chiedono più spesso.', 'Short answers to what people ask me most.', 'Respuestas breves a lo que más me preguntan.'),
 ('aria-label="Domande frequenti"', 'aria-label="Frequently asked questions"', 'aria-label="Preguntas frecuentes"'),
 ("Chi c'è dietro Kharonte Studio?", 'Who is behind Kharonte Studio?', '¿Quién está detrás de Kharonte Studio?'),
 ("Kharonte Studio è uno studio indipendente di una sola persona (@kharonteAppDev): progetto, sviluppo e pubblico ogni app, dall'interfaccia agli store.", 'Kharonte Studio is an independent one-person studio (@kharonteAppDev): I design, build and publish every app, from the interface to the stores.', 'Kharonte Studio es un estudio independiente de una sola persona (@kharonteAppDev): diseño, desarrollo y publico cada app, desde la interfaz hasta las tiendas.'),
 ('Su quali piattaforme sono disponibili le app?', 'Which platforms are the apps available on?', '¿En qué plataformas están disponibles las apps?'),
 ('Preventivi Facili, Rapportini Facili, Manutenzioni Facili, Giustafirma, Saltworth, Padel Match Manager, Aegis e FlipEven sono su App Store e Google Play. Parcella Facile è per Mac e Windows. Wynd è su App Store (Android non ancora pubblico).', 'Preventivi Facili, Rapportini Facili, Manutenzioni Facili, Giustafirma, Saltworth, Padel Match Manager, Aegis and FlipEven are on the App Store and Google Play. Parcella Facile is for Mac and Windows. Wynd is on the App Store (Android not public yet).', 'Preventivi Facili, Rapportini Facili, Manutenzioni Facili, Giustafirma, Saltworth, Padel Match Manager, Aegis y FlipEven están en App Store y Google Play. Parcella Facile es para Mac y Windows. Wynd está en la App Store (Android aún no es público).'),
 ('Le app funzionano offline e rispettano la privacy?', 'Do the apps work offline and respect privacy?', '¿Las apps funcionan sin conexión y respetan la privacidad?'),
 ("Sono progettate per tenere i tuoi contenuti sul dispositivo e funzionare anche offline: Preventivi Facili salva preventivi e clienti solo sul telefono, Padel Match Manager gestisce i tornei offline e Aegis non ha pubblicità. Alcune app raccolgono eventi d'uso e diagnostica pseudonimi e limitati (per esempio sugli acquisti o sui crash): i dettagli sono nell'informativa privacy di ciascuna app. Questo sito non usa cookie né profilazione: misura le visite in forma aggregata con Umami, un servizio senza cookie.", "They are designed to keep your content on your device and to work offline too: Preventivi Facili stores quotes and clients only on the phone, Padel Match Manager runs tournaments offline, and Aegis has no ads. Some apps collect limited, pseudonymous usage events and diagnostics (for example about purchases or crashes): details are in each app's privacy policy. This site uses no cookies and no profiling: it measures visits in aggregate with Umami, a cookie-free service.", "Están pensadas para mantener tus contenidos en el dispositivo y funcionar también sin conexión: Preventivi Facili guarda presupuestos y clientes solo en el móvil, Padel Match Manager gestiona los torneos sin conexión y Aegis no tiene publicidad. Algunas apps recogen eventos de uso y diagnósticos pseudónimos y limitados (por ejemplo sobre compras o fallos): los detalles están en la política de privacidad de cada app. Este sitio no usa cookies ni elaboración de perfiles: mide las visitas de forma agregada con Umami, un servicio sin cookies."),
 ('Le app sono gratuite?', 'Are the apps free?', '¿Las apps son gratuitas?'),
  ("Le app già pubblicate si scaricano gratuitamente. Il modello cambia da app ad app: Preventivi Facili ha un acquisto singolo a vita, senza canoni; Aegis offre abbonamenti mensili e annuali; FlipEven un abbonamento o un acquisto a vita; Giustafirma lo sblocco del singolo documento o un piano annuale. Per le altre app le opzioni Pro sono indicate nello store e nell'app. Prezzi e condizioni aggiornati sono sempre negli store.",
  'The published apps can be downloaded for free. The model changes from app to app: Preventivi Facili has a one-time lifetime purchase with no recurring fees; Aegis offers monthly and annual subscriptions; FlipEven a subscription or a lifetime purchase; Giustafirma a single-document unlock or an annual plan. For the other apps the Pro options are listed in the store and in the app. Current prices and terms are always in the stores.',
  'Las apps ya publicadas se descargan gratis. El modelo cambia de una app a otra: Preventivi Facili ofrece una compra única de por vida, sin cuotas; Aegis ofrece suscripciones mensuales y anuales; FlipEven una suscripción o una compra de por vida; Giustafirma el desbloqueo de un documento o un plan anual. En las demás apps las opciones Pro figuran en la tienda y en la app. Los precios y condiciones actualizados siempre están en las tiendas.'),
 ('Accetti progetti e collaborazioni?', 'Do you take on projects and collaborations?', '¿Aceptas proyectos y colaboraciones?'),
 ('Valuto volentieri progetti e collaborazioni coerenti con le app che pubblico, caso per caso. Scrivimi a kharonte.appdev@gmail.com con poche righe: il problema, chi userebbe lo strumento e le scadenze. Rispondo entro 2 giorni lavorativi.', 'I am happy to consider projects and collaborations consistent with the apps I publish, case by case. Write to me at kharonte.appdev@gmail.com with a few lines: the problem, who would use the tool and the deadlines. I reply within 2 working days.', 'Valoro con gusto proyectos y colaboraciones coherentes con las apps que publico, caso por caso. Escríbeme a kharonte.appdev@gmail.com con unas líneas: el problema, quién usaría la herramienta y los plazos. Respondo en 2 días laborables.'),
 ('Kharonte Studio: dieci app, una sola mano', 'Kharonte Studio: ten apps, one maker', 'Kharonte Studio: diez apps, una sola mano'),
 # ---- oltre le app ----
 ('aria-label="Non solo app"', 'aria-label="Beyond apps"', 'aria-label="No solo apps"'),
 ('Non solo app: <em>web, backend e IA.</em>', 'Not just apps: <em>web, backend and AI.</em>', 'No solo apps: <em>web, backend e IA.</em>'),
 ('Le stesse mani che pubblicano queste app costruiscono anche piattaforme web, servizi backend e integrazioni di intelligenza artificiale per altri.', 'The same hands that ship these apps also build web platforms, backend services and artificial intelligence integrations for others.', 'Las mismas manos que publican estas apps también construyen plataformas web, servicios backend e integraciones de inteligencia artificial para otros.'),
 ('01 · Web', '01 · Web', '01 · Web'),
 ('Piattaforme web full-stack</h3>', 'Full-stack web platforms</h3>', 'Plataformas web full-stack</h3>'),
 ('Frontend reattivi e accessibili, curati nei dettagli e nella velocità, collegati a un backend pensato per crescere con il prodotto.', 'Responsive, accessible front ends, crafted for detail and speed, connected to a backend designed to grow with the product.', 'Frontends ágiles y accesibles, cuidados en el detalle y la velocidad, conectados a un backend pensado para crecer con el producto.'),
 ('02 · Backend', '02 · Backend', '02 · Backend'),
 ('API sicure e database</h3>', 'Secure APIs and databases</h3>', 'APIs seguras y bases de datos</h3>'),
 ('Backend robusto, API sicure, gestione efficiente dei database e architetture che reggono il carico quando il prodotto cresce.', 'Robust backends, secure APIs, efficient database management and architectures that hold up as the product grows.', 'Backends robustos, APIs seguras, gestión eficiente de bases de datos y arquitecturas que aguantan la carga cuando el producto crece.'),
 ('03 · IA', '03 · AI', '03 · IA'),
 ('Intelligenza artificiale pratica</h3>', 'Practical artificial intelligence</h3>', 'Inteligencia artificial práctica</h3>'),
 ('Modelli linguistici, visione artificiale ed elaborazione semantica integrati nei flussi di lavoro, in cloud o sul dispositivo, dove portano un vantaggio concreto.', 'Language models, computer vision and semantic processing woven into real workflows, in the cloud or on the device, where they bring a concrete benefit.', 'Modelos de lenguaje, visión artificial y procesamiento semántico integrados en los flujos de trabajo, en la nube o en el dispositivo, donde aportan una ventaja concreta.'),
 ('Scopri i servizi <span', 'Explore services <span', 'Descubre los servicios <span'),
 # ---- guide e scritti ----
 ('<li><a href="./guide/">Guide</a></li>', '<li><a href="./guide/">Guides</a></li>', '<li><a href="./guide/">Guías</a></li>'),
 ('<li><a href="./scritti.html">Scritti</a></li>', '<li><a href="./scritti.html">Writing</a></li>', '<li><a href="./scritti.html">Escritos</a></li>'),
 ('>Leggi gli scritti tecnici</a>', '>Read the technical writing</a>', '>Lee los escritos técnicos</a>'),
 # ---- contatti / footer ----
 ('>Progetti</a>', '>Projects</a>', '>Proyectos</a>'),
 ('>Progetti e collaborazioni</a><a class="btn ghost" href="./contatti.html">Contatti</a>', '>Projects and collaborations</a><a class="btn ghost" href="/en/contact.html">Contact</a>', '>Proyectos y colaboraciones</a><a class="btn ghost" href="/es/contacto.html">Contacto</a>'),
 ('aria-label="Contatti"', 'aria-label="Contact"', 'aria-label="Contacto"'),
 ('>Progetti e collaborazioni</p>', '>Projects and collaborations</p>', '>Proyectos y colaboraciones</p>'),
 ("Hai un'idea?<br><em>Parliamone</em>", "Got an idea?<br><em>Let's talk</em>", '¿Tienes una idea?<br><em>Hablemos</em>'),
 ('>Scrivimi</a>', '>Write to me</a>', '>Escríbeme</a>'),
 ('>Assistenza e FAQ</a>', '>Support &amp; FAQ</a>', '>Soporte y FAQ</a>'),
 ('Applicazioni indipendenti per iOS, Android, Mac e Windows. Prodotti veloci, curati nel dettaglio e senza abbonamenti nascosti.', 'Independent apps for iOS, Android, Mac and Windows. Fast, carefully crafted products with no hidden subscriptions.', 'Aplicaciones independientes para iOS, Android, Mac y Windows. Productos rápidos, cuidados al detalle y sin suscripciones ocultas.'),
 ('<h3>Applicazioni</h3>', '<h3>Applications</h3>', '<h3>Aplicaciones</h3>'),
 ('<h3>Supporto &amp; Info</h3>', '<h3>Support &amp; Info</h3>', '<h3>Soporte e Info</h3>'),
 ('>Contattami</a>', '>Contact me</a>', '>Contáctame</a>'),
 ('>Informativa Privacy</a>', '>Privacy Policy</a>', '>Política de privacidad</a>'),
 ('Questa pagina: verifica in corso…', 'This page: checking…', 'Esta página: comprobando…'),
 ('subject=Progetto%20Custom', 'subject=Custom%20Project', 'subject=Proyecto%20Personalizado'),
]

LANGS = {
    'en': dict(idx=1, htmllang='en', locale='en_US', canon='https://kharonte.dev/en/', screens='en', ct='kharo23_hub_en', hl='en'),
    'es': dict(idx=2, htmllang='es', locale='es_ES', canon='https://kharonte.dev/es/', screens='es', ct='kharo23_hub_es', hl='es'),
}

PRODUCTS = ['preventivi-facili', 'rapportini-facili', 'manutenzioni-facili', 'giustafirma', 'parcella-facile', 'saltworth', 'padel-match-manager', 'aegis', 'flipeven', 'wynd']


def fix_webpage(s, lang, cfg):
    """Il blocco WebPage cambia per lingua (url, nome, immagine); Organization e WebSite restano sul dominio radice."""
    def rep(m):
        d = json.loads(m.group(1))
        if d.get('@type') != 'WebPage':
            return m.group(0)
        d['@id'] = cfg['canon'] + '#webpage'; d['url'] = cfg['canon']; d['inLanguage'] = lang
        d['name'] = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
        d['primaryImageOfPage']['url'] = f'https://kharonte.dev/assets/og-card-{lang}.jpg'
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n  </script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)

def build(lang, cfg):
    s = SRC
    missing = []
    for row in TR:
        it, tr = row[0], row[cfg['idx']]
        if it not in s:
            # alcune voci "di sicurezza" possono non esistere: segnaliamo solo le principali
            missing.append(it[:60]); continue
        s = s.replace(it, tr)
    s = re.sub(r'aria-label="Scheda di ([^"]+)"', (r'aria-label="\1 page"' if lang == 'en' else r'aria-label="Ficha de \1"'), s)
    s = re.sub(r'aria-label="Prova ([^"]+)"', ('aria-label="Try \\1"' if lang == 'en' else 'aria-label="Probar \\1"'), s)
    s = s.replace('og-card-it.jpg', f'og-card-{lang}.jpg')
    # lingua, canonical, og
    s = s.replace('<html lang="it">', f'<html lang="{cfg["htmllang"]}">')
    s = s.replace('<link rel="canonical" href="https://kharonte.dev/">', f'<link rel="canonical" href="{cfg["canon"]}">')
    s = s.replace('<meta property="og:url" content="https://kharonte.dev/">', f'<meta property="og:url" content="{cfg["canon"]}">')
    s = s.replace('<meta property="og:locale" content="it_IT">', f'<meta property="og:locale" content="{cfg["locale"]}">')
    # selettore lingua
    old = '<a href="./" class="on" aria-current="page">IT</a><a href="./en/">EN</a><a href="./es/">ES</a><a href="./fr/">FR</a><a href="./de/">DE</a><a href="./pt/">PT</a>'
    assert old in s
    def lk(code, label):
        href = {'it': '../', 'en': './' if lang == 'en' else '../en/', 'es': './' if lang == 'es' else '../es/', 'fr': '../fr/', 'de': '../de/', 'pt': '../pt/'}[code]
        return f'<a href="{href}"' + (' class="on" aria-current="page"' if code == lang else '') + f'>{label}</a>'
    s = s.replace(old, ''.join(lk(c, c.upper()) for c in ('it', 'en', 'es', 'fr', 'de', 'pt')))
    # protezione delle pagine di servizio che vivono dentro en/ e es/
    for p in ('about.html', 'support.html', 'privacy.html'):
        s = s.replace(f'href="./{p}"', f'href="@@KEEP@@{p}"')
    s = s.replace('href="./servizi.html"', 'href="@@KEEP@@' + ('services.html' if lang == 'en' else 'servicios.html') + '"')
    s = s.replace('href="./guide/"', f'href="/guide/{lang}/"')
    s = re.sub(r'href="\./guide/([a-z0-9-]+)/"', lambda m: f'href="/guide/{m.group(1)}/{lang}/"', s)
    s = s.replace('href="./scritti.html"', 'href="@@KEEP@@' + ('writing.html' if lang == 'en' else 'escritos.html') + '"')
    s = s.replace('href="./"', 'href="@@KEEP@@"')          # logo/brand -> home della lingua
    # pagine prodotto localizzate (link e dati strutturati)
    for p in PRODUCTS:
        s = s.replace(f'"url": "https://kharonte.dev/{p}/"', f'"url": "https://kharonte.dev/{p}/{lang}/"')
    for p in PRODUCTS:
        s = s.replace(f'href="./{p}/"', f'href="../{p}/{lang}/"')
    # galleria 'shots', store e lingua nei link della famiglia
    s = s.replace('/shots/it/', f'/shots/{cfg["screens"]}/')
    if lang != 'it':
        s = s.replace('href="https://apps.apple.com/it/app/id', 'href="https://apps.apple.com/app/id').replace('&amp;hl=it&amp;referrer', f'&amp;hl={lang}&amp;referrer')
    # schermate localizzate
    s = s.replace('screenshot-it.webp', f'screenshot-{cfg["screens"]}.webp').replace('preventivi-facili-hub-it.webp', f'preventivi-facili-hub-{cfg["screens"]}.webp')
    # percorsi relativi: da ./ a ../
    s = re.sub(r'(href|src)="\./(?!@)', r'\1="../', s)
    s = re.sub(r'(srcset|imagesrcset)="([^"]+)"', lambda m: m.group(1) + '="' + m.group(2).replace('./assets/', '../assets/') + '"', s)
    s = s.replace('@@KEEP@@', './')
    # store: tracking e lingua dello store
    s = s.replace('ct=kharo23_hub"', f'ct={cfg["ct"]}"').replace('hl=it&amp;', f'hl={cfg["hl"]}&amp;')
    s = fix_webpage(s, lang, cfg)
    out = ROOT / lang / 'index.html'
    out.write_text(s)
    return missing, out

if __name__ == '__main__':
    bad = False
    for lang, cfg in LANGS.items():
        missing, out = build(lang, cfg)
        print(f'{lang}: scritto {out.relative_to(ROOT)}')
        if missing:
            bad = True
            print('  stringhe non trovate nel sorgente:'); [print('   -', m) for m in missing]
    sys.exit(1 if bad else 0)
