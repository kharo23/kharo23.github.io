#!/usr/bin/env python3
"""Genera le pagine prodotto di Rapportini Facili, Manutenzioni Facili e Giustafirma (IT/EN/ES).

Il modello e' la pagina di Aegis (stessa struttura, stesse classi di products.css); i testi
vengono dalle schede degli store. Uso, dalla radice del repo:  python3 tools/build-facili.py
Dopo: python3 tools/render-og-apps-chrome.py per le immagini social.
Non inventare dati: prezzi e limiti gratuiti si leggono nell'app prima dell'acquisto.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
AEGIS = (ROOT / "aegis" / "index.html").read_text()
APPLE_SVG = re.search(r'(<svg viewBox="0 0 170 170".*?</svg>)', AEGIS, re.S).group(1)
PLAY_SVG = re.search(r'(<svg viewBox="0 0 512 512".*?</svg>)', AEGIS, re.S).group(1)

E = html.escape
OTHERS = [  # (slug, nome) per il footer "Le nostre app"
    ("preventivi-facili", "Preventivi Facili"), ("rapportini-facili", "Rapportini Facili"),
    ("manutenzioni-facili", "Manutenzioni Facili"), ("giustafirma", "Giustafirma"), ("parcella-facile", "Parcella Facile"),
    ("saltworth", "Saltworth"), ("padel-match-manager", "Padel Match Manager"),
    ("aegis", "Aegis"), ("flipeven", "FlipEven"), ("wynd", "Wynd"),
]

UI = {
    "it": dict(locale="it_IT", skip="Vai al contenuto", nav="Navigazione principale", feat="Funzionalità", faq="FAQ",
               menu="Apri il menu", all="Tutte le app ↗", all_foot="Tutte le app", get="Scarica su", play="Disponibile su",
               inside="DENTRO", before="PRIMA DI INIZIARE", faq_t="Domande frequenti", start="INIZIA DA QUI",
               plans="Piani e Prezzi", dl="Scarica l’app", explore="Esplora", ours="Le nostre app", support="Supporto",
               assist="Assistenza", priv="Privacy", contact="Contattami", by="Un’app di Kharonte Studio.",
               custom='Hai un progetto o un’idea per un’app? Raccontamela. <a href="mailto:kharonte.appdev@gmail.com?subject=Progetto%20Custom">Scrivimi</a>.',
               stores="Scopri l’app sugli store →", lang="Lingua / Language / Idioma", more="Vuoi fare di più?", ms_get="Scarica da"),
    "en": dict(locale="en_US", skip="Skip to content", nav="Main navigation", feat="Features", faq="FAQ",
               menu="Open menu", all="All apps ↗", all_foot="All apps", get="Download on the", play="Get it on",
               inside="INSIDE", before="BEFORE YOU START", faq_t="Frequently asked questions", start="START HERE",
               plans="Plans & pricing", dl="Get the app", explore="Explore", ours="Our apps", support="Support",
               assist="Support", priv="Privacy", contact="Contact me", by="An app by Kharonte Studio.",
               custom='Have a project or an app idea? Tell me about it. <a href="mailto:kharonte.appdev@gmail.com?subject=Custom%20Project">Write to me</a>.',
               stores="See the app on the stores →", lang="Lingua / Language / Idioma", more="Want more?", ms_get="Get it from"),
    "es": dict(locale="es_ES", skip="Ir al contenido", nav="Navegación principal", feat="Funciones", faq="FAQ",
               menu="Abrir el menú", all="Todas las apps ↗", all_foot="Todas las apps", get="Descarga en", play="Disponible en",
               inside="DENTRO DE", before="ANTES DE EMPEZAR", faq_t="Preguntas frecuentes", start="EMPIEZA AQUÍ",
               plans="Planes y precios", dl="Descarga la app", explore="Explorar", ours="Nuestras apps", support="Soporte",
               assist="Soporte", priv="Privacidad", contact="Contáctame", by="Una app de Kharonte Studio.",
               custom='¿Tienes un proyecto o una idea para una app? Cuéntamela. <a href="mailto:kharonte.appdev@gmail.com?subject=Proyecto%20a%20medida">Escríbeme</a>.',
               stores="Descubre la app en las tiendas →", lang="Lingua / Language / Idioma", more="¿Quieres más?", ms_get="Consíguela en"),
}

APPS = {
 "rapportini-facili": dict(
    name="Rapportini Facili", cls="rapportini", accent="#14b8a6", category="BusinessApplication",
    ios="https://apps.apple.com/it/app/rapportini-facili-interventi/id6823911391", appid="6823911391",
    play="com.kharonte.rapportinifacili",
    privacy="https://kharonte.dev/rapportini-facili-legal/privacy.html",
    support="https://kharonte.dev/rapportini-facili-legal/support.html",
    it=dict(
      title="Rapportini Facili — Schede intervento con firma in PDF",
      desc="Schede intervento e rapportini di cantiere in PDF: ore, materiali, foto prima/dopo e firma del cliente sullo schermo. Funziona anche offline.",
      og_t="Rapportini Facili — Schede intervento e rapportini di cantiere con firma", tw_t="Rapportini Facili — Interventi, ore e firme in PDF",
      pill="SCHEDE INTERVENTO E RAPPORTINI DI CANTIERE • ANCHE SENZA RETE",
      h1a="Il rapportino firmato,", h1b="prima di lasciare il cantiere.",
      sub="Schede intervento e ordini di lavoro in PDF per artigiani, impiantisti, posatori, manutentori e imprese edili: compili in cantiere, il cliente firma sullo schermo e invii il PDF con WhatsApp, email o altre app.",
      note="Rapportini Facili è uno strumento organizzativo: non emette certificazioni legali né sostituisce registri o documenti ufficiali.",
      alt="Schermata di Rapportini Facili: ore lavorate, rapportini da firmare e interventi recenti",
      feat_t="Scheda intervento e rapportino, tutto dal telefono.",
      feats=[("Ore e manodopera", "Orari di inizio e fine, pausa, ore di viaggio e manodopera, con totali calcolati in automatico."),
             ("Firma del cliente sullo schermo", "Il cliente o il responsabile di cantiere firma direttamente sul tuo smartphone o tablet."),
             ("Foto prima, durante e dopo", "Scatti e alleghi le foto dei lavori: finiscono nel PDF."),
             ("Materiali e spese", "Ricambi, materiali, diritto di chiamata e spese con prezzi e IVA modificabili; un interruttore nasconde i prezzi nel PDF."),
             ("PDF con il tuo logo", "Intestazione aziendale, timbro, note e condizioni; lo condividi dal menu del telefono."),
             ("Clienti, cantieri e statistiche", "Rubrica con storico, rapportini firmati, ricavo per mese e per cliente.")],
      plans_h="Scopri Rapportini Facili", plans_p="Compila il primo rapportino e guarda il PDF prima di inviarlo.",
      plans_more="Scaricabile gratis. Le funzioni Pro si sbloccano con un acquisto in-app: prezzi e contenuti sono indicati nell’app prima dell’acquisto.",
      faqs=[("Posso usarla con più tecnici della mia azienda?", "Sì: ogni tecnico installa l’app sul proprio telefono e compila le proprie schede intervento, con il logo dell’azienda nel PDF. I dati restano sul dispositivo di ciascuno: non c’è un archivio condiviso né la sincronizzazione tra dispositivi. Per esigenze aziendali particolari scrivimi."),
             ("Serve una connessione a internet?", "No: compili, firmi e generi il PDF anche in cantina o in cantieri senza rete. Rapportini, clienti e foto restano sul tuo dispositivo; il backup su file (Android) o su iCloud (iOS) parte solo se lo scegli tu."),
             ("Devo creare un account?", "No, nessun login e nessun gestionale cloud."),
             ("Quali dati raccoglie l’app?", "Il contenuto dei rapportini non viene inviato. L’app usa RevenueCat per gli acquisti, Sentry per gli errori tecnici e Firebase Analytics per statistiche d’uso limitate; puoi disattivare le statistiche da Impostazioni con l’interruttore «Statistiche di utilizzo»."),
             ("Per chi è pensata?", "Elettricisti, idraulici, termoidraulici, muratori, serramentisti, manutentori, giardinieri, capicantiere e liberi professionisti che lavorano sul campo.")]),
    en=dict(
      title="Work Orders: Field Reports — Job sheets with signature",
      desc="Job sheets and work orders in PDF for tradespeople and technicians: hours, materials, before/after photos and the client’s on-screen signature. Works offline.",
      og_t="Work Orders: Field Reports — Job reports with signature and photos", tw_t="Work Orders: Field Reports — Hours, photos and signatures in PDF",
      pill="FIELD REPORTS • WORKS WITHOUT A CONNECTION",
      h1a="The signed report,", h1b="before you leave the job site.",
      sub="Built for tradespeople, installers, maintenance technicians and builders: fill in the job on site, the client signs on the screen and you send the PDF through WhatsApp, email or other apps.",
      note="Work Orders is an organisation tool: it does not issue legal certifications or replace official registers or documents.",
      alt="Work Orders screenshot: hours worked, reports to sign and recent jobs",
      feat_t="The whole report, from your phone.",
      feats=[("Hours and labour", "Start and end times, breaks, travel hours and labour, with totals calculated for you."),
             ("Client’s on-screen signature", "The client or site manager signs directly on your phone or tablet."),
             ("Photos before, during and after", "Take and attach photos of the work: they end up in the PDF."),
             ("Materials and expenses", "Parts, materials, call-out fee and expenses with editable prices and VAT; one switch hides prices in the PDF."),
             ("PDF with your logo", "Company header, stamp, notes and terms; share it from the phone’s share menu."),
             ("Clients, sites and statistics", "Client list with history, signed reports, revenue per month and per client.")],
      plans_h="Discover Work Orders", plans_p="Fill in a first report and preview the PDF before you send it.",
      plans_more="Free to download. Pro features unlock with an in-app purchase: prices and contents are shown in the app before you buy.",
      faqs=[("Can I use it with several technicians in my company?", "Yes: each technician installs the app on their own phone and fills in their own job sheets, with the company logo on the PDF. Data stays on each person’s device: there is no shared archive and no sync between devices. For particular company needs, write to me."),
             ("Do I need an internet connection?", "No: you can fill in, sign and generate the PDF in a basement or on sites with no signal. Reports, clients and photos stay on your device; backup to a file (Android) or iCloud (iOS) only happens if you choose it."),
             ("Do I need an account?", "No login and no cloud management system."),
             ("What data does the app collect?", "The content of your reports is not sent anywhere. The app uses RevenueCat for purchases, Sentry for technical errors and Firebase Analytics for limited usage statistics; you can turn statistics off in Settings with the “Usage statistics” switch."),
             ("Who is it for?", "Electricians, plumbers, heating engineers, builders, joiners, maintenance technicians, gardeners, site managers and freelancers working in the field.")]),
    es=dict(
      title="Partes de Trabajo — Órdenes de trabajo con firma",
      desc="Partes de obra y órdenes de trabajo en PDF para profesionales y técnicos: horas, materiales, fotos antes/después y firma del cliente en pantalla. Sin conexión.",
      og_t="Partes de Trabajo: Informes — Partes de obra con firma y fotos", tw_t="Partes de Trabajo — Horas, fotos y firmas en PDF",
      pill="PARTES DE OBRA • FUNCIONA SIN CONEXIÓN",
      h1a="El parte firmado,", h1b="antes de irte de la obra.",
      sub="Pensada para profesionales, instaladores, técnicos de mantenimiento y constructores: rellenas el trabajo en la obra, el cliente firma en la pantalla y envías el PDF por WhatsApp, correo u otras apps.",
      note="Partes de Trabajo es una herramienta de organización: no emite certificaciones legales ni sustituye registros o documentos oficiales.",
      alt="Captura de Partes de Trabajo: horas trabajadas, partes por firmar y trabajos recientes",
      feat_t="Todo el parte, desde el móvil.",
      feats=[("Horas y mano de obra", "Horas de inicio y fin, pausa, horas de viaje y mano de obra, con totales calculados automáticamente."),
             ("Firma del cliente en pantalla", "El cliente o el jefe de obra firma directamente en tu móvil o tableta."),
             ("Fotos antes, durante y después", "Haces y adjuntas las fotos del trabajo: acaban en el PDF."),
             ("Materiales y gastos", "Repuestos, materiales, desplazamiento y gastos con precios e IVA editables; un interruptor oculta los precios en el PDF."),
             ("PDF con tu logo", "Cabecera de empresa, sello, notas y condiciones; lo compartes desde el menú del teléfono."),
             ("Clientes, obras y estadísticas", "Agenda de clientes con historial, partes firmados e ingresos por mes y por cliente.")],
      plans_h="Descubre Partes de Trabajo", plans_p="Rellena un primer parte y mira el PDF antes de enviarlo.",
      plans_more="Descarga gratuita. Las funciones Pro se desbloquean con una compra en la app: los precios y contenidos se indican en la app antes de comprar.",
      faqs=[("¿Puedo usarla con varios técnicos de mi empresa?", "Sí: cada técnico instala la app en su móvil y rellena sus propios partes, con el logo de la empresa en el PDF. Los datos se quedan en el dispositivo de cada uno: no hay archivo compartido ni sincronización entre dispositivos. Para necesidades particulares de empresa, escríbeme."),
             ("¿Necesito conexión a internet?", "No: rellenas, firmas y generas el PDF también en un sótano o en obras sin cobertura. Partes, clientes y fotos se quedan en tu dispositivo; la copia de seguridad en archivo (Android) o iCloud (iOS) solo se hace si tú lo eliges."),
             ("¿Tengo que crear una cuenta?", "No hay inicio de sesión ni sistema de gestión en la nube."),
             ("¿Qué datos recoge la app?", "El contenido de tus partes no se envía. La app usa RevenueCat para las compras, Sentry para errores técnicos y Firebase Analytics para estadísticas de uso limitadas; puedes desactivarlas en Ajustes con el interruptor «Estadísticas de uso»."),
             ("¿Para quién es?", "Electricistas, fontaneros, instaladores de calefacción, albañiles, carpinteros, técnicos de mantenimiento, jardineros, jefes de obra y autónomos que trabajan en campo.")]),
 ),
 "manutenzioni-facili": dict(
    name="Manutenzioni Facili", cls="manutenzioni", accent="#f59e0b", category="BusinessApplication",
    ios="https://apps.apple.com/it/app/manutenzioni-facili-scadenze/id6826640893", appid="6826640893",
    play="com.kharonte.manutenzionifacili",
    privacy="https://kharonte.dev/manutenzioni-facili/privacy.html",
    support="https://kharonte.dev/support.html",
    it=dict(
      title="Manutenzioni Facili — Scadenzario caldaie e impianti",
      desc="Scadenzario manutenzioni per termoidraulici: revisioni di caldaie e impianti, promemoria WhatsApp ai clienti e schede impianto in PDF. Anche offline.",
      og_t="Manutenzioni Facili — Scadenzario impianti e promemoria WhatsApp", tw_t="Manutenzioni Facili — Scadenze, WhatsApp e schede PDF",
      pill="SCADENZARIO IMPIANTI • FUNZIONA ANCHE SENZA RETE",
      h1a="Scadenzario manutenzioni:", h1b="non perdere più una revisione.",
      sub="L’agenda tascabile per termoidraulici, installatori, elettricisti e manutentori: tiene le scadenze degli impianti e ti fa richiamare i clienti con un messaggio WhatsApp già pronto.",
      note="Manutenzioni Facili è uno strumento organizzativo personale: non sostituisce libretti, registri o obblighi di legge.",
      alt="Schermata di Manutenzioni Facili: cruscotto con scadenze degli impianti",
      feat_t="Le scadenze, sempre sotto controllo.",
      feats=[("Promemoria WhatsApp in un tocco", "L’app ti avvisa quando un impianto sta per scadere (a 30 e a 7 giorni): un tocco e WhatsApp si apre con il messaggio personalizzato già pronto."),
             ("Anagrafica impianti", "Caldaie, climatizzatori e split, pompe di calore, stufe a pellet, fotovoltaico, cancelli elettrici ed estintori."),
             ("Dati completi", "Marca, modello, matricola, ubicazione e data dell’ultimo intervento; la prossima revisione si calcola in automatico (6, 12 o 24 mesi)."),
             ("Scheda impianto in PDF", "Con i dati della tua ditta, la matricola, lo storico degli interventi e lo spazio per timbro e firma; la invii per email o WhatsApp o la stampi."),
             ("Storico interventi", "Manutenzioni ordinarie e straordinarie, installazioni e collaudi, con data, esito, note tecniche e importi."),
             ("Nessun account", "Anagrafica e impianti restano sul tuo dispositivo; lavori anche in centrale termica o senza copertura.")],
      plans_h="Scopri Manutenzioni Facili", plans_p="Inserisci i primi impianti e guarda come si organizzano le scadenze.",
      plans_more="Scaricabile gratis, con i primi 3 impianti inclusi. Le funzioni Pro si sbloccano con un acquisto in-app: prezzi e contenuti sono indicati nell’app prima dell’acquisto.",
      faqs=[("Serve una connessione a internet?", "No: l’anagrafica clienti e gli impianti sono salvati sul dispositivo. La rete serve solo per verificare gli acquisti Pro e per la diagnostica tecnica."),
             ("Devo creare un account?", "No, nessun login e nessun gestionale cloud obbligatorio."),
             ("I messaggi WhatsApp costano qualcosa?", "No: l’app apre WhatsApp con il testo pronto e il messaggio parte dal tuo numero personale o aziendale, senza SMS né server a pagamento."),
             ("Quali dati raccoglie l’app?", "Il contenuto di clienti e impianti non viene inviato. L’app usa RevenueCat per gli acquisti, Sentry per gli errori tecnici e Firebase Analytics per statistiche d’uso limitate, disattivabili dalle impostazioni.")]),
    en=dict(
      title="Maintenance: Equipments & Logs — Service reminders",
      desc="Service scheduler for heating engineers and installers: boiler and system inspections, one-tap WhatsApp reminders and PDF equipment sheets.",
      og_t="Maintenance: Equipments & Logs — Service reminders and WhatsApp", tw_t="Maintenance: Equipments & Logs — Reminders, WhatsApp and PDF sheets",
      pill="SERVICE SCHEDULER • WORKS WITHOUT A CONNECTION",
      h1a="Maintenance scheduler: never miss", h1b="an equipment service.",
      sub="The pocket diary for heating engineers, installers, electricians and maintenance technicians: it tracks equipment service dates and lets you call clients back with a ready-made WhatsApp message.",
      note="Maintenance is a personal organisation tool: it does not replace logbooks, registers or legal obligations.",
      alt="Maintenance screenshot: dashboard with upcoming equipment services",
      feat_t="Service dates, always under control.",
      feats=[("One-tap WhatsApp reminders", "The app alerts you when equipment is due (30 and 7 days before): one tap opens WhatsApp with a personalised message already written."),
             ("Equipment records", "Boilers, air conditioners and splits, heat pumps, pellet stoves, solar PV, electric gates and fire extinguishers."),
             ("Complete details", "Make, model, serial number, location and date of the last service; the next service is calculated for you (6, 12 or 24 months)."),
             ("Equipment sheet in PDF", "With your company details, serial number, service history and room for stamp and client signature; send it by email or WhatsApp or print it."),
             ("Service history", "Routine and extraordinary maintenance, installations and commissioning, with date, outcome, technical notes and amounts."),
             ("No account", "Records stay on your device; you can work in a boiler room or without signal.")],
      plans_h="Discover Maintenance", plans_p="Add your first equipment and see how service dates get organised.",
      plans_more="Free to download, with the first 3 pieces of equipment included. Pro features unlock with an in-app purchase: prices and contents are shown in the app before you buy.",
      faqs=[("Do I need an internet connection?", "No: client records and equipment are saved on the device. The network is only used to verify Pro purchases and for technical diagnostics."),
             ("Do I need an account?", "No login and no mandatory cloud system."),
             ("Do WhatsApp messages cost anything?", "No: the app opens WhatsApp with the text ready and the message goes from your personal or business number, with no SMS or paid servers."),
             ("What data does the app collect?", "The content of clients and equipment is not sent anywhere. The app uses RevenueCat for purchases, Sentry for technical errors and Firebase Analytics for limited usage statistics, which you can turn off in settings.")]),
    es=dict(
      title="Mantenimiento: Revisiones — Avisos por WhatsApp",
      desc="Calendario de revisiones para instaladores y técnicos: calderas e instalaciones, avisos por WhatsApp con un toque y fichas PDF.",
      og_t="Mantenimiento: Revisiones App — Revisiones y avisos por WhatsApp", tw_t="Mantenimiento: Revisiones App — Avisos, WhatsApp y fichas PDF",
      pill="CALENDARIO DE REVISIONES • FUNCIONA SIN CONEXIÓN",
      h1a="Calendario de revisiones: no vuelvas a perder", h1b="una revisión de tus instalaciones.",
      sub="La agenda de bolsillo para fontaneros, instaladores, electricistas y técnicos de mantenimiento: guarda las fechas de revisión de las instalaciones y te deja avisar a los clientes con un mensaje de WhatsApp ya preparado.",
      note="Mantenimiento es una herramienta de organización personal: no sustituye libros de mantenimiento, registros ni obligaciones legales.",
      alt="Captura de Mantenimiento: panel con las próximas revisiones de instalaciones",
      feat_t="Las revisiones, siempre bajo control.",
      feats=[("Avisos por WhatsApp con un toque", "La app te avisa cuando una instalación está por vencer (a 30 y a 7 días): un toque y se abre WhatsApp con el mensaje personalizado ya escrito."),
             ("Ficha de instalaciones", "Calderas, aires acondicionados y splits, bombas de calor, estufas de pellet, fotovoltaica, puertas eléctricas y extintores."),
             ("Datos completos", "Marca, modelo, número de serie, ubicación y fecha de la última intervención; la próxima revisión se calcula automáticamente (6, 12 o 24 meses)."),
             ("Ficha de instalación en PDF", "Con los datos de tu empresa, número de serie, historial de intervenciones y espacio para sello y firma del cliente; la envías por correo o WhatsApp o la imprimes."),
             ("Historial de intervenciones", "Mantenimientos ordinarios y extraordinarios, instalaciones y pruebas, con fecha, resultado, notas técnicas e importes."),
             ("Sin cuenta", "Los datos se quedan en tu dispositivo; trabajas también en la sala de calderas o sin cobertura.")],
      plans_h="Descubre Mantenimiento", plans_p="Añade tus primeras instalaciones y mira cómo se organizan las revisiones.",
      plans_more="Descarga gratuita, con las primeras 3 instalaciones incluidas. Las funciones Pro se desbloquean con una compra en la app: los precios y contenidos se indican en la app antes de comprar.",
      faqs=[("¿Necesito conexión a internet?", "No: los clientes y las instalaciones se guardan en el dispositivo. La red solo se usa para verificar las compras Pro y para el diagnóstico técnico."),
             ("¿Tengo que crear una cuenta?", "No hay inicio de sesión ni sistema en la nube obligatorio."),
             ("¿Los mensajes de WhatsApp cuestan algo?", "No: la app abre WhatsApp con el texto listo y el mensaje sale desde tu número personal o de empresa, sin SMS ni servidores de pago."),
             ("¿Qué datos recoge la app?", "El contenido de clientes e instalaciones no se envía. La app usa RevenueCat para las compras, Sentry para errores técnicos y Firebase Analytics para estadísticas de uso limitadas, que puedes desactivar en los ajustes.")]),
 ),
 "giustafirma": dict(
    name="Giustafirma", cls="giustafirma", accent="#60a5fa", category="BusinessApplication",
    ios="https://apps.apple.com/it/app/giustafirma-impianti-dm-37-08/id6828321891", appid="6828321891",
    play="com.kharonte.dicofacile",
    privacy="https://kharonte.dev/giustafirma/privacy.html",
    support="https://kharonte.dev/support.html",
    it=dict(
      title="Giustafirma — Dichiarazione di conformità D.M. 37/08",
      desc="Compila la DiCo (Dichiarazione di Conformità D.M. 37/08) in cantiere: Allegato I, materiali, schema, verifiche, firma sullo schermo e PDF A4.",
      og_t="Giustafirma — Dichiarazione di Conformità D.M. 37/08 dal telefono", tw_t="Giustafirma — Dichiarazione di conformità D.M. 37/08 in PDF",
      pill="D.M. 37/08 • FUNZIONA ANCHE SENZA CAMPO",
      h1a="La dichiarazione di conformità,", h1b="compilata in cantiere.",
      sub="Per installatori, elettricisti, idraulici, termoidraulici e imprese impiantistiche: compili la Dichiarazione di Conformità (DiCo, D.M. 22 gennaio 2008, n. 37) dal telefono o dal tablet, senza perdere la sera al computer.",
      note="Giustafirma è uno strumento di compilazione: i requisiti abilitativi, la correttezza dei dati e la responsabilità della dichiarazione restano all’impresa e al Responsabile Tecnico firmatario. Non è affiliata ad alcun ente pubblico o Camera di Commercio.",
      alt="Schermata di Giustafirma: anteprima del PDF della dichiarazione di conformità",
      feat_t="Il fascicolo completo, dal telefono.",
      feats=[("PDF A4 in 4 pagine", "Modello basato sull’Allegato I, relazione tipologica dei materiali, schema dell’impianto realizzato e verbale delle verifiche con firme."),
             ("Tutte le lettere A–G", "Elettrici e automazione di cancelli, antenne e segnali tv, telefono e dati, riscaldamento e climatizzazione, idrici, gas, sollevamento e antincendio."),
             ("Prove e verifiche", "Registri l’esito dei controlli (terra, isolamento, differenziali, tenuta gas, pressione, tiraggio) e fai firmare il committente con il dito."),
             ("Dati impresa una volta sola", "Impresa, Responsabile Tecnico e firma predefinita si inseriscono da soli in ogni nuova dichiarazione."),
             ("Archivio ordinato", "Numerazione progressiva automatica, ricerca rapida e filtro per lettera."),
             ("Nessun account", "I dati restano sul dispositivo; compili anche in locale caldaia o cantina senza internet.")],
      plans_h="Scopri Giustafirma", plans_p="Compila l’intera dichiarazione e guarda l’anteprima del PDF A4.",
      plans_more="Scaricabile gratis, con anteprima in bozza. Per esportare il PDF completo senza filigrana si sblocca il singolo documento o si attiva il piano Pro annuale: prezzi e condizioni sono nella schermata di acquisto.",
      faqs=[("Serve internet in cantiere?", "No: compilazione e generazione del PDF funzionano offline sul dispositivo."),
            ("Posso inserire norme o materiali personalizzati?", "Sì: oltre al catalogo preconfigurato puoi aggiungere norme e materiali con certificazione."),
            ("Va bene per ampliamenti o manutenzione straordinaria?", "Sì, puoi indicare il riferimento alle dichiarazioni precedenti."),
            ("Quali dati raccoglie l’app?", "I dati delle dichiarazioni e dell’impresa restano sul dispositivo. L’app usa RevenueCat per gli acquisti, Sentry per gli errori tecnici e Firebase Analytics per statistiche d’uso limitate, disattivabili dalle impostazioni.")]),
    en=dict(
      title="Giustafirma — Italian D.M. 37/08 declaration (PDF)",
      desc="Fill in the Italian D.M. 37/08 declaration of conformity on site: Annex I, materials, diagram, tests, on-screen signature, A4 PDF.",
      og_t="Giustafirma — Italian D.M. 37/08 declaration of conformity from your phone", tw_t="Giustafirma — D.M. 37/08 declaration of conformity in PDF",
      pill="ITALIAN D.M. 37/08 • WORKS WITHOUT SIGNAL",
      h1a="The declaration of conformity,", h1b="completed on site.",
      sub="For Italian installers, electricians, plumbers, heating engineers and system contractors: fill in the Declaration of Conformity (Italian Ministerial Decree 37 of 22 January 2008) from your phone or tablet, without spending the evening at the computer.",
      note="Giustafirma is a form-filling tool: the qualification requirements, the accuracy of the data and the responsibility for the declaration remain with the company and the signing Technical Manager. It is not affiliated with any public body or Chamber of Commerce.",
      alt="Giustafirma screenshot: PDF preview of the declaration of conformity",
      feat_t="The complete file, from your phone.",
      feats=[("4-page A4 PDF", "Form based on Annex I, materials report, as-built system diagram and test record with signatures."),
             ("All letters A–G", "Electrical and gate automation, antennas and TV, phone and data signals, heating and air conditioning, water, gas, lifting and fire protection."),
             ("Tests and checks", "Record the outcome of checks (earthing, insulation, RCDs, gas tightness, pressure, flue draught) and have the client sign with a finger."),
             ("Company details once", "Company, Technical Manager and default signature fill in by themselves in every new declaration."),
             ("Tidy archive", "Automatic progressive numbering, quick search and filter by letter."),
             ("No account", "Data stays on your device; fill it in even in a boiler room or basement with no internet.")],
      plans_h="Discover Giustafirma", plans_p="Fill in the whole declaration and preview the A4 PDF.",
      plans_more="Free to download, with a draft preview. To export the full PDF without watermark you unlock a single document or activate the annual Pro plan: prices and terms are shown on the purchase screen.",
      faqs=[("Do I need internet on site?", "No: filling in and generating the PDF work offline on the device."),
            ("Can I add custom standards or materials?", "Yes: besides the preset catalogue you can add certified standards and materials."),
            ("Does it work for extensions or extraordinary maintenance?", "Yes, you can reference previous declarations."),
            ("What data does the app collect?", "Declaration and company data stay on the device. The app uses RevenueCat for purchases, Sentry for technical errors and Firebase Analytics for limited usage statistics, which you can turn off in settings."),
            ("Is it only for Italy?", "Yes: it follows the Italian D.M. 37/08 and its forms are in Italian.")]),
    es=dict(
      title="Giustafirma — Declaración italiana D.M. 37/08 en PDF",
      desc="Rellena la declaración de conformidad italiana D.M. 37/08 en la obra: Anexo I, materiales, esquema, pruebas, firma en pantalla y PDF A4.",
      og_t="Giustafirma — Declaración de conformidad italiana D.M. 37/08 desde el móvil", tw_t="Giustafirma — Declaración de conformidad D.M. 37/08 en PDF",
      pill="D.M. 37/08 ITALIANO • FUNCIONA SIN COBERTURA",
      h1a="La declaración de conformidad,", h1b="rellenada en la obra.",
      sub="Para instaladores italianos, electricistas, fontaneros, técnicos de calefacción y empresas de instalaciones: rellenas la Declaración de Conformidad (Decreto Ministerial italiano n. 37 de 22 de enero de 2008) desde el móvil o la tableta, sin perder la tarde delante del ordenador.",
      note="Giustafirma es una herramienta de cumplimentación: los requisitos de habilitación, la exactitud de los datos y la responsabilidad de la declaración siguen siendo de la empresa y del Responsable Técnico firmante. No está afiliada a ningún organismo público ni Cámara de Comercio.",
      alt="Captura de Giustafirma: vista previa en PDF de la declaración de conformidad",
      feat_t="El expediente completo, desde el móvil.",
      feats=[("PDF A4 de 4 páginas", "Modelo basado en el Anexo I, informe tipológico de materiales, esquema de la instalación realizada y acta de verificaciones con firmas."),
             ("Todas las letras A–G", "Eléctricas y automatización de puertas, antenas y señales de TV, teléfono y datos, calefacción y climatización, agua, gas, elevación y protección contra incendios."),
             ("Pruebas y verificaciones", "Registras el resultado de los controles (tierra, aislamiento, diferenciales, estanqueidad de gas, presión, tiro) y el cliente firma con el dedo."),
             ("Datos de la empresa una sola vez", "Empresa, Responsable Técnico y firma predeterminada se insertan solos en cada nueva declaración."),
             ("Archivo ordenado", "Numeración progresiva automática, búsqueda rápida y filtro por letra."),
             ("Sin cuenta", "Los datos se quedan en el dispositivo; rellenas también en la sala de calderas o en un sótano sin internet.")],
      plans_h="Descubre Giustafirma", plans_p="Rellena la declaración completa y mira la vista previa del PDF A4.",
      plans_more="Descarga gratuita, con vista previa en borrador. Para exportar el PDF completo sin marca de agua se desbloquea el documento suelto o se activa el plan Pro anual: los precios y condiciones están en la pantalla de compra.",
      faqs=[("¿Necesito internet en la obra?", "No: rellenar y generar el PDF funcionan sin conexión en el dispositivo."),
            ("¿Puedo añadir normas o materiales propios?", "Sí: además del catálogo predefinido puedes añadir normas y materiales certificados."),
            ("¿Sirve para ampliaciones o mantenimiento extraordinario?", "Sí, puedes indicar la referencia a declaraciones anteriores."),
            ("¿Qué datos recoge la app?", "Los datos de las declaraciones y de la empresa se quedan en el dispositivo. La app usa RevenueCat para las compras, Sentry para errores técnicos y Firebase Analytics para estadísticas de uso limitadas, que puedes desactivar en los ajustes."),
            ("¿Es solo para Italia?", "Sí: sigue el D.M. 37/08 italiano y sus modelos están en italiano.")]),
 ),
}

APPS["parcella-facile"] = dict(
    name="Parcella Facile", cls="parcella", accent="#fb923c", category="BusinessApplication", desktop=True,
    ios="https://apps.apple.com/it/app/parcella-facile-preventivi/id6826645517", appid="6826645517",
    ms="https://apps.microsoft.com/detail/9nnxm0svls67", play=None,
    privacy="https://kharonte.dev/parcella-facile-legal/privacy.html",
    support="https://kharonte.dev/parcella-facile-legal/support.html",
    it=dict(
      title="Parcella Facile — Preventivi e proforma, Mac e Windows",
      desc="Preventivi e parcelle proforma per geometri, architetti, ingegneri e freelance: cassa, IVA e ritenuta calcolate, PDF con logo. Mac e Windows.",
      og_t="Parcella Facile — Preventivi e parcelle proforma per professionisti", tw_t="Parcella Facile — Cassa, IVA e ritenuta calcolate per te",
      pill="PER MAC E WINDOWS • SENZA ACCOUNT",
      h1a="Cassa, IVA e ritenuta", h1b="calcolate per te.",
      sub="Per geometri, architetti, ingegneri, periti, consulenti e liberi professionisti: prepari preventivi e parcelle proforma e li esporti in un PDF con il tuo logo e i tuoi dati. Tutto resta sul tuo computer.",
      note="Parcella Facile non emette fatture elettroniche e non si collega al Sistema di Interscambio: i documenti sono preventivi o proforma, privi di valore fiscale. La fattura si emette con il tuo programma abituale.",
      alt="Schermata di Parcella Facile: editor di una parcella proforma con cassa, IVA e ritenuta calcolate",
      feat_t="Dal preventivo alla parcella, sul tuo computer.",
      feats=[("Preventivi e parcelle proforma", "Cliente, voci, quantità e prezzi: l'app calcola i totali per te."),
             ("Cassa, IVA e ritenuta", "Cassa previdenziale o rivalsa, IVA ordinaria, forfettaria o esente, ritenuta d'acconto e bollo facoltativo, fino al netto da pagare."),
             ("PDF con il tuo logo", "Un PDF ordinato con i tuoi dati e le tue condizioni, pronto da inviare."),
             ("Stato di ogni documento", "Bozza, inviato, accettato, pagato; duplichi un documento o trasformi un preventivo in parcella."),
             ("Un file sul tuo computer", "Nessun account e nessun server: i documenti restano sul tuo Mac o PC, con copie di sicurezza."),
             ("Una vera app desktop", "Menu e scorciatoie da tastiera, tema chiaro e scuro.")],
      plans_h="Scopri Parcella Facile", plans_p="Prepara il primo documento e guarda il PDF prima di inviarlo.",
      plans_more="Gratis con 3 documenti, poi un solo acquisto nell'app per sbloccare i documenti illimitati, senza abbonamento. Uguale sul Mac App Store e sul Microsoft Store.",
      faqs=[("Su quali computer funziona?", "Su Mac (dal Mac App Store, macOS 12 o successivo) e su Windows (dal Microsoft Store). Non è disponibile su iPhone, iPad o Android."),
            ("Serve un account o una connessione?", "No: non serve un account e i documenti restano in un file sul tuo computer."),
            ("Emette fatture elettroniche?", "No. Non si collega al Sistema di Interscambio: i documenti sono preventivi o proforma, privi di valore fiscale. La fattura si emette con il tuo programma abituale."),
            ("Quanto costa?", "È gratuita con 3 documenti; per averne di illimitati c'è un unico acquisto nell'app, senza abbonamento. Il prezzo è indicato nello store.")]),
    en=dict(
      title="Parcella Facile — Quotes and pro-forma, Mac and Windows",
      desc="Quotes and pro-forma fees for Italian surveyors, architects, engineers and freelancers: contribution, VAT, withholding calculated. Mac, Windows.",
      og_t="Parcella Facile — Quotes and pro-forma fees for professionals", tw_t="Parcella Facile — Contribution, VAT and withholding calculated for you",
      pill="FOR MAC AND WINDOWS • NO ACCOUNT",
      h1a="Contribution, VAT and withholding", h1b="calculated for you.",
      sub="For Italian surveyors, architects, engineers, experts, consultants and freelancers: prepare quotes and pro-forma fee statements and export them as a PDF with your logo and details. Everything stays on your computer.",
      note="Parcella Facile does not issue electronic invoices and does not connect to the Italian Exchange System (SDI): documents are quotes or pro-forma statements with no tax value. Issue the invoice with your usual software.",
      alt="Parcella Facile screenshot: pro-forma fee editor with contribution, VAT and withholding calculated",
      feat_t="From quote to fee statement, on your computer.",
      feats=[("Quotes and pro-forma statements", "Client, items, quantities and prices: the app calculates the totals for you."),
             ("Contribution, VAT and withholding", "Social-security contribution or surcharge, standard, flat-rate or exempt VAT, withholding tax and optional stamp duty, down to the net amount payable."),
             ("PDF with your logo", "A tidy PDF with your details and terms, ready to send."),
             ("Status of every document", "Draft, sent, accepted, paid; duplicate a document or turn a quote into a fee statement."),
             ("One file on your computer", "No account and no server: documents stay on your Mac or PC, with backups."),
             ("A real desktop app", "Menus and keyboard shortcuts, light and dark theme.")],
      plans_h="Discover Parcella Facile", plans_p="Prepare a first document and preview the PDF before you send it.",
      plans_more="Free with 3 documents, then a single in-app purchase unlocks unlimited documents, with no subscription. The same on the Mac App Store and the Microsoft Store.",
      faqs=[("Which computers does it run on?", "On Mac (from the Mac App Store, macOS 12 or later) and on Windows (from the Microsoft Store). It is not available on iPhone, iPad or Android."),
            ("Do I need an account or a connection?", "No account is needed and documents stay in a file on your computer."),
            ("Does it issue electronic invoices?", "No. It does not connect to the Italian Exchange System (SDI): documents are quotes or pro-forma statements with no tax value. Issue the invoice with your usual software."),
            ("How much does it cost?", "It is free with 3 documents; unlimited documents need a single in-app purchase, with no subscription. The price is shown in the store."),
            ("Is it only for Italy?", "It is designed for Italian professionals (social-security contribution, VAT, withholding tax) and its documents are in Italian.")]),
    es=dict(
      title="Parcella Facile — Presupuestos y proforma, Mac y Windows",
      desc="Presupuestos y minutas proforma para profesionales italianos: cotización, IVA y retención calculados, PDF con tu logo. Para Mac y Windows, sin conexión.",
      og_t="Parcella Facile — Presupuestos y minutas proforma para profesionales", tw_t="Parcella Facile — Cotización, IVA y retención calculados por ti",
      pill="PARA MAC Y WINDOWS • SIN CUENTA",
      h1a="Cotización, IVA y retención", h1b="calculados por ti.",
      sub="Para agrimensores, arquitectos, ingenieros, peritos, consultores y autónomos italianos: preparas presupuestos y minutas proforma y los exportas en un PDF con tu logo y tus datos. Todo se queda en tu ordenador.",
      note="Parcella Facile no emite facturas electrónicas ni se conecta al Sistema de Intercambio italiano (SDI): los documentos son presupuestos o proformas sin valor fiscal. La factura se emite con tu programa habitual.",
      alt="Captura de Parcella Facile: editor de una minuta proforma con cotización, IVA y retención calculados",
      feat_t="Del presupuesto a la minuta, en tu ordenador.",
      feats=[("Presupuestos y minutas proforma", "Cliente, conceptos, cantidades y precios: la app calcula los totales por ti."),
             ("Cotización, IVA y retención", "Cotización a la caja de previsión o recargo, IVA ordinario, a tanto alzado o exento, retención y timbre opcional, hasta el neto a pagar."),
             ("PDF con tu logo", "Un PDF ordenado con tus datos y condiciones, listo para enviar."),
             ("Estado de cada documento", "Borrador, enviado, aceptado, pagado; duplicas un documento o conviertes un presupuesto en minuta."),
             ("Un archivo en tu ordenador", "Sin cuenta y sin servidor: los documentos se quedan en tu Mac o PC, con copias de seguridad."),
             ("Una app de escritorio de verdad", "Menús y atajos de teclado, tema claro y oscuro.")],
      plans_h="Descubre Parcella Facile", plans_p="Prepara un primer documento y mira el PDF antes de enviarlo.",
      plans_more="Gratis con 3 documentos; después, una única compra en la app desbloquea documentos ilimitados, sin suscripción. Igual en Mac App Store y Microsoft Store.",
      faqs=[("¿En qué ordenadores funciona?", "En Mac (desde la Mac App Store, macOS 12 o posterior) y en Windows (desde la Microsoft Store). No está disponible en iPhone, iPad ni Android."),
            ("¿Necesito una cuenta o conexión?", "No hace falta cuenta y los documentos se quedan en un archivo en tu ordenador."),
            ("¿Emite facturas electrónicas?", "No. No se conecta al Sistema de Intercambio italiano (SDI): los documentos son presupuestos o proformas sin valor fiscal. La factura se emite con tu programa habitual."),
            ("¿Cuánto cuesta?", "Es gratuita con 3 documentos; para tenerlos ilimitados hay una única compra en la app, sin suscripción. El precio se indica en la tienda."),
            ("¿Es solo para Italia?", "Está pensada para profesionales italianos (cotización, IVA, retención) y sus documentos están en italiano.")]),
)


def j(o):
    return json.dumps(o, ensure_ascii=False, indent=2)


def page(slug, lang):
    a, t, u = APPS[slug], APPS[slug][lang], UI[lang]
    name = a["name"] if lang == "it" else {"rapportini-facili": {"en": "Work Orders: Field Reports", "es": "Partes de Trabajo"},
                                           "manutenzioni-facili": {"en": "Maintenance: Equipments & Logs", "es": "Mantenimiento: Revisiones"},
                                           "giustafirma": {"en": "Giustafirma", "es": "Giustafirma"}}.get(slug, {}).get(lang, a["name"])
    up = "" if lang == "it" else "../"           # dalla cartella della pagina alla cartella app
    root = "../" if lang == "it" else "../../"   # alla radice del sito
    prefix = {"it": "", "en": "en/", "es": "es/"}[lang]
    url = f"https://kharonte.dev/{slug}/{prefix}"
    og = f"https://kharonte.dev/assets/og/{slug}-{lang}.jpg"
    h1 = f'{t["h1a"]}<br><span class="hero-gradient-text">{t["h1b"]}</span>'
    h1_plain = f'{t["h1a"]} {t["h1b"]}'
    store_it = f'https://apps.apple.com/{"it/" if lang == "it" else ""}app/id{a["appid"]}?ct=kharo23_site'
    desktop = a.get("desktop", False)
    play = None if desktop else f'https://play.google.com/store/apps/details?id={a["play"]}&hl={lang}&referrer=utm_source%3Dkharo23_site%26utm_medium%3Dlanding%26utm_campaign%3Ddirect'
    ms = a.get("ms", "") + {"it": "?hl=it-IT&gl=IT", "en": "?hl=en-US&gl=US", "es": "?hl=es-ES&gl=ES"}[lang]
    WIN_SVG = '<svg viewBox="0 0 88 88" aria-hidden="true"><path fill="#00a4ef" d="M0 12.4 35.7 7.6V42H0zM40 6.9 88 0v41.8H40zM0 46h35.7v34.4L0 75.6zM40 46h48v42L40 81.3z"/></svg>'

    def sw(sel):  # selettore lingua
        links = {"it": f"{root}{slug}/", "en": f"{root}{slug}/en/", "es": f"{root}{slug}/es/"}
        rel = {"it": "./" if lang == "it" else "../", "en": "./en/" if lang == "it" else ("./" if lang == "en" else "../en/"),
               "es": "./es/" if lang == "it" else ("../es/" if lang == "en" else "./")}
        return "".join(f'<a href="{rel[l]}" class="lang-link{" active" if l == lang else ""}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>' for l in ("it", "en", "es"))

    feat_list = [x[0] for x in t["feats"]]
    app_ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "@id": f"{url}#app", "name": name, "url": url,
              "description": t["desc"], "operatingSystem": "macOS, Windows" if desktop else "iOS, Android", "applicationCategory": a["category"], "inLanguage": lang,
              "image": f"https://kharonte.dev/{slug}/icon.png", "screenshot": f"https://kharonte.dev/{slug}/screenshot-{lang}.webp",
              "featureList": feat_list, "downloadUrl": a["ios"], "installUrl": a["ms"] if desktop else f'https://play.google.com/store/apps/details?id={a["play"]}',
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
              "author": {"@type": "Organization", "@id": "https://kharonte.dev/#org", "name": "Kharonte Studio", "url": "https://kharonte.dev/",
                         "sameAs": ["https://www.tiktok.com/@kharonteappdev", "https://www.instagram.com/kharonte.appdev/", "https://github.com/kharo23"]},
              "publisher": {"@id": "https://kharonte.dev/#org"}}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in t["faqs"]]}
    bc_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://kharonte.dev/" + ("" if lang == "it" else lang + "/")},
        {"@type": "ListItem", "position": 2, "name": name, "item": url}]}

    cards = "".join(f'''          <article class="bento-card col-4">
            <span class="feature-number">{i:02d}</span>
            <h3 class="bento-title">{E(h)}</h3>
            <p class="bento-text">{E(p)}</p>
          </article>
''' for i, (h, p) in enumerate(t["feats"], 1))
    faqs = "".join(f'''          <details class="product-faq">
            <summary>{E(q)}</summary>
            <p>{E(r)}</p>
          </details>
''' for q, r in t["faqs"])
    foot_links = "".join(
        f'<li><a href="{"./" if s == slug else root + s + "/" + prefix}">{n}</a></li>\n            ' for s, n in OTHERS)
    home = root + prefix

    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <title>{E(t["title"])}</title>
  <meta name="description" content="{E(t["desc"], quote=True)}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="it" href="https://kharonte.dev/{slug}/">
  <link rel="alternate" hreflang="en" href="https://kharonte.dev/{slug}/en/">
  <link rel="alternate" hreflang="es" href="https://kharonte.dev/{slug}/es/">
  <link rel="alternate" hreflang="x-default" href="https://kharonte.dev/{slug}/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{E(name, quote=True)}">
  <meta property="og:title" content="{E(t["og_t"], quote=True)}">
  <meta property="og:description" content="{E(t["desc"], quote=True)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{E(h1_plain, quote=True)}">
  <meta property="og:locale" content="{u["locale"]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{E(t["tw_t"], quote=True)}">
  <meta name="twitter:description" content="{E(t["desc"], quote=True)}">
  <meta name="twitter:image" content="{og}">
  <meta name="twitter:image:alt" content="{E(h1_plain, quote=True)}">
  <link rel="icon" href="{up}icon.png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="manifest" href="/manifest.json">
  <meta name="theme-color" content="#06080e">
  <link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" as="image" href="{up}screenshot-{lang}.webp">
  <link rel="stylesheet" href="{root}style.css?v=20260924e">
  <link rel="stylesheet" href="{root}products.css?v=20261212x">
  <link rel="stylesheet" href="{root}site.css?v=1">
  <script src="{root}products.js?v=20260924e" defer></script>
  <script type="application/ld+json">
{j(app_ld)}
  </script>
  {"" if desktop else '<meta name="apple-itunes-app" content="app-id=' + a["appid"] + '">'}
  <script type="application/ld+json">
{j(faq_ld)}
  </script>
  <script src="{root}hub-interactions.js?v=20260924e" defer></script>
  <script type="application/ld+json">
{j(bc_ld)}
  </script>
  <script src="{root}site.js?v=1" defer></script>
</head>
<body class="product-page {a["cls"]}">
  <a class="skip-link" href="#main">{u["skip"]}</a>

  <div class="bg-grid-pattern" aria-hidden="true"></div>
  <div class="hero-mesh" aria-hidden="true">
    <div class="hero-mesh-blob b1"></div>
    <div class="hero-mesh-blob b2"></div>
    <div class="hero-mesh-blob b3"></div>
    <div class="hero-mesh-blob b4"></div>
    <div class="hero-mesh-blob b5"></div>
    <div class="hero-mesh-blob b6"></div>
  </div>
  <div class="hero-spotlight" aria-hidden="true"></div>

  <header class="site-nav">
    <nav class="container nav-inner" aria-label="{u["nav"]}">
      <a class="brand-wrapper" href="./">
        <img class="brand-logo-img" src="/assets/app-icons/{slug.split("-")[0]}-128.webp" width="36" height="36" alt="">
        <span class="brand-name">{E(name)}</span>
      </a>
      <ul class="nav-links" id="primary-nav-links">
        <li><a class="nav-item-link" href="#funzionalita">{u["feat"]}</a></li>
        <li><a class="nav-item-link" href="#faq">{u["faq"]}</a></li>
      <li class="nav-links-lang-item"><div class="lang-switch" aria-label="{u["lang"]}">
          {sw(0)}
        </div></li>
      </ul>
      <button class="nav-menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav-links" aria-label="{u["menu"]}">
        <span class="nav-menu-toggle-bar"></span>
        <span class="nav-menu-toggle-bar"></span>
        <span class="nav-menu-toggle-bar"></span>
      </button>
      <div class="nav-right-group">
        <div class="lang-switch" aria-label="{u["lang"]}">
          {sw(0)}
        </div>
        <a class="hub-link" href="{home}">{u["all"]}</a>
      </div>
    </nav>
  </header>

  <main id="main">
    <section class="hero" id="scarica">
      <div class="container hero-split">
        <div class="hero-copy">
        <div class="pill-badge"><span class="pill-dot"></span>{E(t["pill"])}</div>
        <h1 class="hero-heading">{h1}</h1>
        <p class="hero-subtext">{E(t["sub"])}</p>
        <div class="store-buttons-container">
          <a class="apple-store-btn" href="{E(store_it, quote=True)}" target="_blank" rel="noopener noreferrer">
          {APPLE_SVG}
            <div class="btn-typography">
              <span class="store-tagline">{u["get"]}</span>
              <span class="store-name">{"Mac App Store" if desktop else "App Store"}</span>
            </div>
          </a>
          {('<a class="google-play-btn" href="' + E(ms, quote=True) + '" target="_blank" rel="noopener noreferrer">' + WIN_SVG + '<div class="btn-typography"><span class="store-tagline">' + u["ms_get"] + '</span><span class="store-name">Microsoft Store</span></div></a>') if desktop else ('<a class="google-play-btn" href="' + E(play, quote=True) + '" target="_blank" rel="noopener noreferrer">' + PLAY_SVG + '<div class="btn-typography"><span class="store-tagline">' + u["play"] + '</span><span class="store-name">Google Play</span></div></a>')}
        </div>
        <p class="wellness-note">{E(t["note"])}</p>
        </div>
        <div class="hero-visual">
          <img class="hero-screenshot{" wide" if desktop else ""}" src="{up}screenshot-{lang}.webp" alt="{E(t["alt"], quote=True)}" width="{600 if desktop else 300}" height="{375 if desktop else 650}" loading="eager">
        </div>
      </div>
    </section>

    <section class="section-wrapper" id="funzionalita">
      <div class="container">
        <div class="section-title-area">
          <span class="section-label">{u["inside"]} {E(name.upper())}</span>
          <h2 class="section-title">{E(t["feat_t"])}</h2>
        </div>
        <div class="bento-grid">
{cards}        </div>
      </div>
    </section>

    <section class="container" id="piani">
      <div class="product-plans">
        <div>
          <span class="section-label">{u["start"]}</span>
          <h2>{E(t["plans_h"])}</h2>
          <p>{E(t["plans_p"])}</p>
        </div>
        <div>
          <h3>{u["more"]}</h3>
          <p>{E(t["plans_more"])}</p>
          <a href="#scarica" class="hub-link">{u["stores"]}</a>
        </div>
      </div>
    </section>

    <section class="section-wrapper" id="faq">
      <div class="container">
        <div class="section-title-area">
          <span class="section-label">{u["before"]}</span>
          <h2 class="section-title">{u["faq_t"]}</h2>
        </div>
        <div class="faq-accordion-group">
{faqs}        </div>
      </div>
    </section>
  </main>

  <footer class="global-footer">
    <div class="container">
      <div class="footer-columns-grid">
        <div>
          <a class="brand-wrapper" href="./">
            <img src="/assets/app-icons/{slug.split("-")[0]}-128.webp" class="brand-logo-img" alt="" width="36" height="36">
            <span class="brand-name">{E(name)}</span>
          </a>
          <p class="footer-bio-p">{u["by"]}</p>
        </div>
        <div>
          <h3 class="footer-nav-header">{u["explore"]}</h3>
          <ul class="footer-nav-list">
            <li><a href="#funzionalita">{u["feat"]}</a></li>
            <li><a href="#piani">{u["plans"]}</a></li>
            <li><a href="#scarica">{u["dl"]}</a></li>
          </ul>
        </div>
        <div>
          <h3 class="footer-nav-header">{u["ours"]}</h3>
          <ul class="footer-nav-list">
            {foot_links}<li><a href="{home}">{u["all_foot"]}</a></li>
          </ul>
        </div>
        <div>
          <h3 class="footer-nav-header">{u["support"]}</h3>
          <ul class="footer-nav-list">
            <li><a href="{a["support"]}">{u["assist"]}</a></li>
            <li><a href="{a["privacy"]}">{u["priv"]}</a></li>
            <li><a href="mailto:kharonte.appdev@gmail.com">{u["contact"]}</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom-row">
        <div>© 2026 Kharonte Studio by <a href="{home}" style="color:var(--text-main); font-weight:600; text-decoration:none;">@kharonteAppDev</a></div>
        <div class="footer-social-row">
          <a href="https://www.tiktok.com/@kharonteappdev" target="_blank" rel="noopener noreferrer">TikTok</a>
          <span>·</span>
          <a href="https://www.instagram.com/kharonte.appdev/" target="_blank" rel="noopener noreferrer">Instagram</a>
          <span>·</span>
          <a href="https://github.com/kharo23" target="_blank" rel="noopener noreferrer">GitHub</a>
          <span>·</span>
          <a href="https://x.com/kharonteAppDev" target="_blank" rel="noopener noreferrer me">X</a>
          <span>·</span>
          <a href="https://www.fiverr.com/davide_mib" target="_blank" rel="noopener noreferrer me">Fiverr</a>
        </div>
      </div>
      <div class="footer-freelance-note">{u["custom"]}</div>
    </div>
  </footer>
</body>
</html>
'''


if __name__ == "__main__":
    for slug in APPS:
        for lang in ("it", "en", "es"):
            out = ROOT / slug / ("index.html" if lang == "it" else f"{lang}/index.html")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(slug, lang))
            print("ok", out.relative_to(ROOT))
