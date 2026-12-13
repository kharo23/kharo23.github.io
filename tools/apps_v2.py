# -*- coding: utf-8 -*-
"""Contenuti delle sezioni 'v2' delle pagine prodotto (galleria, passi, per chi e', dati e privacy, correlate, CTA).
Solo fatti verificati dalle schede degli store, dai repository e dalle informative: niente numeri, recensioni o promesse inventate.
Le tre lingue (it/en/es) stanno insieme per tenerle allineate."""

L3 = ("it", "en", "es")

NAMES = {  # nome breve per le card
    "preventivi-facili": ("Preventivi Facili", "Preventivi Facili", "Preventivi Facili"),
    "rapportini-facili": ("Rapportini Facili", "Work Orders", "Partes de Trabajo"),
    "manutenzioni-facili": ("Manutenzioni Facili", "Maintenance", "Mantenimiento"),
    "giustafirma": ("Giustafirma", "Giustafirma", "Giustafirma"),
    "parcella-facile": ("Parcella Facile", "Parcella Facile", "Parcella Facile"),
    "saltworth": ("Saltworth", "Saltworth", "Saltworth"),
    "padel-match-manager": ("Padel Match Manager", "Padel Match Manager", "Padel Match Manager"),
    "aegis": ("Aegis", "Aegis", "Aegis"),
    "flipeven": ("FlipEven", "FlipEven", "FlipEven"),
}
TAGLINE = {  # una riga per le card "dello stesso studio"
    "preventivi-facili": ("Preventivi PDF in 30 secondi per artigiani, dal telefono.", "PDF quotes in 30 seconds for tradespeople, from the phone.", "Presupuestos PDF en 30 segundos para profesionales, desde el móvil."),
    "rapportini-facili": ("Rapportini di cantiere con foto, ore e firma del cliente.", "Job reports with photos, hours and the client’s signature.", "Partes de obra con fotos, horas y firma del cliente."),
    "manutenzioni-facili": ("Scadenzario degli impianti e promemoria WhatsApp ai clienti.", "Equipment service dates and WhatsApp reminders to clients.", "Calendario de revisiones y avisos por WhatsApp a los clientes."),
    "giustafirma": ("Dichiarazione di conformità D.M. 37/08 in PDF, in cantiere.", "Italian D.M. 37/08 declaration of conformity in PDF, on site.", "Declaración de conformidad italiana D.M. 37/08 en PDF, en la obra."),
    "parcella-facile": ("Preventivi e parcelle proforma per professionisti, su Mac e Windows.", "Quotes and pro-forma fees for professionals, on Mac and Windows.", "Presupuestos y minutas proforma para profesionales, en Mac y Windows."),
    "saltworth": ("Food cost, margini e menu engineering per chi cucina.", "Food cost, margins and menu engineering for kitchens.", "Food cost, márgenes e ingeniería de menú para cocinas."),
    "padel-match-manager": ("Tornei di padel Americano e Mexicano, senza fogli di calcolo.", "Americano and Mexicano padel tournaments, no spreadsheets.", "Torneos de pádel Americano y Mexicano, sin hojas de cálculo."),
    "aegis": ("Respirazione guidata, meditazioni e diario privato.", "Guided breathing, meditations and a private journal.", "Respiración guiada, meditaciones y diario privado."),
    "flipeven": ("Prezzo di pareggio e guadagno netto per chi rivende.", "Break-even price and net profit for resellers.", "Precio de equilibrio y beneficio neto para quien revende."),
}

STORES = {  # App Store, pacchetto Play, Microsoft Store, informativa privacy
    "preventivi-facili": dict(ios="6775595665", play="com.kharonte.preventivifacili", privacy="https://kharonte.dev/preventivi-facili/privacy.html"),
    "rapportini-facili": dict(ios="6823911391", play="com.kharonte.rapportinifacili", privacy="https://kharonte.dev/rapportini-facili-legal/privacy.html"),
    "manutenzioni-facili": dict(ios="6826640893", play="com.kharonte.manutenzionifacili", privacy="https://kharonte.dev/manutenzioni-facili/privacy.html"),
    "giustafirma": dict(ios="6828321891", play="com.kharonte.dicofacile", privacy="https://kharonte.dev/giustafirma/privacy.html"),
    "parcella-facile": dict(ios="6826645517", ms="https://apps.microsoft.com/detail/9nnxm0svls67", privacy="https://kharonte.dev/parcella-facile-legal/privacy.html"),
    "saltworth": dict(ios="6777711571", play="com.kharonte.food_cost_pro", privacy="https://kharonte.dev/foodlio-legal/"),
    "padel-match-manager": dict(ios="6775152321", play="it.kharonte.padel_tournament_organizer", privacy="https://kharonte.dev/padel-organizer-legal/privacy.html"),
    "aegis": dict(ios="6791089198", play="com.mindfulspace.mindful_space", privacy="https://kharonte.dev/aegis-legal/privacy.html"),
    "flipeven": dict(ios="6795444732", play="com.kharonte.flipeven", privacy="https://kharonte.dev/flipeven/privacy.html"),
}

UI2 = {
    "it": dict(gal_l="SCHERMATE REALI", gal_t="Dentro l’app, schermata per schermata.", gal_aria="Galleria delle schermate",
               steps_l="IN TRE PASSI", steps_t="Come funziona.", who_l="PER CHI È", who_t="Fatta per chi lavora così.",
               priv_l="DATI E PRIVACY", priv_t="Cosa resta sul tuo dispositivo, cosa no.", priv_link="Leggi l’informativa sulla privacy →",
               rel_l="DELLO STESSO STUDIO", rel_t="Altre app che potrebbero servirti.", rel_open="Scopri →",
               cta_l="PROVALA", cta_t="Scarica {name} e provala oggi.", cta_p="Gratis da scaricare, su {plat}.",
               get="Scarica su", play="Disponibile su", ms="Scarica da", plat_mobile="iOS e Android", plat_desktop="Mac e Windows"),
    "en": dict(gal_l="REAL SCREENSHOTS", gal_t="Inside the app, screen by screen.", gal_aria="Screenshot gallery",
               steps_l="IN THREE STEPS", steps_t="How it works.", who_l="WHO IT’S FOR", who_t="Built for people who work like this.",
               priv_l="DATA & PRIVACY", priv_t="What stays on your device, and what doesn’t.", priv_link="Read the privacy policy →",
               rel_l="FROM THE SAME STUDIO", rel_t="Other apps you might need.", rel_open="Discover →",
               cta_l="TRY IT", cta_t="Download {name} and try it today.", cta_p="Free to download, on {plat}.",
               get="Download on the", play="Get it on", ms="Get it from", plat_mobile="iOS and Android", plat_desktop="Mac and Windows"),
    "es": dict(gal_l="CAPTURAS REALES", gal_t="Dentro de la app, pantalla a pantalla.", gal_aria="Galería de capturas",
               steps_l="EN TRES PASOS", steps_t="Cómo funciona.", who_l="PARA QUIÉN ES", who_t="Hecha para quien trabaja así.",
               priv_l="DATOS Y PRIVACIDAD", priv_t="Qué se queda en tu dispositivo y qué no.", priv_link="Lee la política de privacidad →",
               rel_l="DEL MISMO ESTUDIO", rel_t="Otras apps que pueden servirte.", rel_open="Descubre →",
               cta_l="PRUÉBALA", cta_t="Descarga {name} y pruébala hoy.", cta_p="Descarga gratuita, en {plat}.",
               get="Descarga en", play="Disponible en", ms="Consíguela en", plat_mobile="iOS y Android", plat_desktop="Mac y Windows"),
}

ALT = {  # token del nome file -> (it, en, es)
    "dashboard": ("pannello principale con i dati in sintesi", "main dashboard with key figures", "panel principal con las cifras clave"),
    "home": ("schermata principale", "home screen", "pantalla principal"),
    "preventivi": ("elenco dei preventivi", "list of quotes", "lista de presupuestos"),
    "dettaglio": ("dettaglio di un documento", "document detail", "detalle de un documento"),
    "detail": ("dettaglio di un intervento", "job detail", "detalle de un trabajo"),
    "statistiche": ("statistiche e andamento", "statistics and trends", "estadísticas y evolución"),
    "stats": ("statistiche dei rapportini", "report statistics", "estadísticas de los partes"),
    "reports": ("report e andamento", "reports and trends", "informes y evolución"),
    "analisi": ("analisi dei guadagni", "profit analysis", "análisis de ganancias"),
    "pdf_firma": ("il PDF con la firma del cliente", "the PDF with the client's signature", "el PDF con la firma del cliente"),
    "pdf": ("anteprima del PDF", "PDF preview", "vista previa del PDF"),
    "pdf_export": ("esportazione in PDF", "PDF export", "exportación a PDF"),
    "pdf_parcella": ("PDF della parcella", "fee statement PDF", "PDF de la minuta"),
    "pdf_preview": ("anteprima del PDF della dichiarazione", "declaration PDF preview", "vista previa del PDF de la declaración"),
    "list": ("elenco degli interventi", "list of jobs", "lista de trabajos"),
    "clients": ("rubrica clienti", "client list", "agenda de clientes"),
    "impianti": ("anagrafica degli impianti", "equipment records", "ficha de instalaciones"),
    "whatsapp": ("promemoria WhatsApp al cliente", "WhatsApp reminder to the client", "aviso por WhatsApp al cliente"),
    "ambito": ("scelta dell’ambito e delle lettere A–G", "choosing the scope and letters A–G", "elección del ámbito y de las letras A–G"),
    "norme": ("norme CEI e UNI applicate", "CEI and UNI standards applied", "normas CEI y UNI aplicadas"),
    "collaudo": ("prove di collaudo e verifiche", "commissioning tests and checks", "pruebas de puesta en servicio y verificaciones"),
    "lettere": ("scelta delle lettere A–G", "choosing letters A–G", "elección de las letras A–G"),
    "materiali": ("relazione dei materiali", "materials report", "informe de materiales"),
    "verifiche_firma": ("verifiche e firma sullo schermo", "tests and on-screen signature", "verificaciones y firma en pantalla"),
    "impresa": ("dati dell’impresa", "company details", "datos de la empresa"),
    "archivio": ("archivio delle dichiarazioni", "declaration archive", "archivo de declaraciones"),
    "recipes": ("ricette e food cost", "recipes and food cost", "recetas y food cost"),
    "menu_engineering": ("menu engineering", "menu engineering", "ingeniería de menú"),
    "bracket": ("tabellone del torneo", "tournament bracket", "cuadro del torneo"),
    "rankings": ("classifica", "leaderboard", "clasificación"),
    "overview": ("panoramica del torneo", "tournament overview", "resumen del torneo"),
    "share": ("condivisione della classifica", "sharing the standings", "compartir la clasificación"),
    "meditations": ("elenco delle meditazioni", "list of meditations", "lista de meditaciones"),
    "breathing": ("respirazione guidata", "guided breathing", "respiración guiada"),
    "mood": ("check-in dell’umore", "mood check-in", "registro del estado de ánimo"),
    "programs": ("programmi di più giorni", "multi-day programs", "programas de varios días"),
    "privacy": ("privacy e diario protetto", "privacy and protected journal", "privacidad y diario protegido"),
    "calcolo_rapido": ("calcolo rapido del pareggio", "quick break-even calculation", "cálculo rápido del punto de equilibrio"),
    "inventario": ("inventario degli articoli", "item inventory", "inventario de artículos"),
    "editor": ("editor del documento", "document editor", "editor del documento"),
    "forfettario": ("regime forfettario", "flat-rate regime", "régimen a tanto alzado"),
    "dati": ("dati dell’attività", "business details", "datos de la actividad"),
    "tema_scuro": ("tema scuro", "dark theme", "tema oscuro"),
    "stati": ("stato dei documenti", "document status", "estado de los documentos"),
}

# fatti mostrati sotto i pulsanti nell'hero (3 per app)
def _f(*rows):
    return {l: list(r) for l, r in zip(L3, rows)}

FACTS = {
    "preventivi-facili": _f(("iOS e Android", "Funziona offline", "Nessun account"), ("iOS and Android", "Works offline", "No account"), ("iOS y Android", "Funciona sin conexión", "Sin cuenta")),
    "rapportini-facili": _f(("iOS e Android", "Funziona offline", "Nessun account"), ("iOS and Android", "Works offline", "No account"), ("iOS y Android", "Funciona sin conexión", "Sin cuenta")),
    "manutenzioni-facili": _f(("iOS e Android", "Funziona offline", "Nessun account"), ("iOS and Android", "Works offline", "No account"), ("iOS y Android", "Funciona sin conexión", "Sin cuenta")),
    "giustafirma": _f(("iOS e Android", "Funziona offline", "Per installatori italiani"), ("iOS and Android", "Works offline", "For Italian installers"), ("iOS y Android", "Funciona sin conexión", "Para instaladores italianos")),
    "parcella-facile": _f(("Mac e Windows", "Funziona offline", "Nessun account"), ("Mac and Windows", "Works offline", "No account"), ("Mac y Windows", "Funciona sin conexión", "Sin cuenta")),
    "saltworth": _f(("iOS e Android", "Ricette e margini", "Parti gratis"), ("iOS and Android", "Recipes and margins", "Start for free"), ("iOS y Android", "Recetas y márgenes", "Empieza gratis")),
    "padel-match-manager": _f(("iOS e Android", "Tornei offline", "Nessun account"), ("iOS and Android", "Offline tournaments", "No account"), ("iOS y Android", "Torneos sin conexión", "Sin cuenta")),
    "aegis": _f(("iOS e Android", "Nessuna pubblicità", "Nessun account"), ("iOS and Android", "No ads", "No account"), ("iOS y Android", "Sin publicidad", "Sin cuenta")),
    "flipeven": _f(("iOS e Android", "Offline-first", "Nessun account"), ("iOS and Android", "Offline-first", "No account"), ("iOS y Android", "Offline-first", "Sin cuenta")),
}


def S(*rows):  # passi: per lingua una lista di (titolo, testo)
    return {l: list(r) for l, r in zip(L3, rows)}


STEPS = {
    "preventivi-facili": S(
        (("Inserisci il lavoro", "Cliente, voci, quantità e prezzi: IVA e totali si calcolano da soli."), ("Genera il PDF", "Con il tuo logo, il timbro e la firma, in pochi secondi."), ("Invialo subito", "Dal menu di condivisione del telefono, ancora sul posto.")),
        (("Enter the job", "Client, items, quantities and prices: VAT and totals are calculated for you."), ("Generate the PDF", "With your logo, stamp and signature, in a few seconds."), ("Send it right away", "From the phone’s share menu, while you’re still on site.")),
        (("Introduce el trabajo", "Cliente, conceptos, cantidades y precios: el IVA y los totales se calculan solos."), ("Genera el PDF", "Con tu logo, sello y firma, en pocos segundos."), ("Envíalo al momento", "Desde el menú de compartir del móvil, todavía en la obra."))),
    "rapportini-facili": S(
        (("Compila in cantiere", "Orari, pause, ore di viaggio, materiali, spese e foto prima e dopo."), ("Fai firmare il cliente", "La firma si apposita direttamente sullo schermo del telefono o del tablet."), ("Invia il PDF", "Con il tuo logo, dal menu di condivisione: WhatsApp, email o altre app.")),
        (("Fill it in on site", "Times, breaks, travel hours, materials, expenses and photos before and after."), ("Have the client sign", "The signature is made directly on the phone or tablet screen."), ("Send the PDF", "With your logo, from the share menu: WhatsApp, email or other apps.")),
        (("Rellénalo en la obra", "Horas, pausas, viajes, materiales, gastos y fotos antes y después."), ("Que el cliente firme", "La firma se hace directamente en la pantalla del móvil o la tableta."), ("Envía el PDF", "Con tu logo, desde el menú de compartir: WhatsApp, correo u otras apps."))),
    "manutenzioni-facili": S(
        (("Registra l’impianto", "Marca, modello, matricola, ubicazione e data dell’ultimo intervento."), ("Lascia fare alle scadenze", "La prossima revisione si calcola a 6, 12 o 24 mesi e l’app ti avvisa a 30 e a 7 giorni."), ("Richiama il cliente", "Un tocco e WhatsApp si apre con il messaggio già scritto.")),
        (("Record the equipment", "Make, model, serial number, location and date of the last service."), ("Let the dates do the work", "The next service is calculated at 6, 12 or 24 months and the app alerts you 30 and 7 days before."), ("Call the client back", "One tap and WhatsApp opens with the message already written.")),
        (("Registra la instalación", "Marca, modelo, número de serie, ubicación y fecha de la última intervención."), ("Deja que las fechas trabajen", "La próxima revisión se calcula a 6, 12 o 24 meses y la app te avisa a 30 y a 7 días."), ("Avisa al cliente", "Un toque y se abre WhatsApp con el mensaje ya escrito."))),
    "giustafirma": S(
        (("Scegli le lettere", "Le lettere A–G dell’art. 1 del D.M. 37/08 per il tipo di impianto."), ("Compila e verifica", "Dati dell’impresa, materiali, schema e prove strumentali, con i dati fissi inseriti da soli."), ("Firma ed esporta", "Il committente firma sullo schermo e il PDF A4 è pronto da condividere.")),
        (("Choose the letters", "Letters A–G of Article 1 of D.M. 37/08 for the type of system."), ("Fill in and test", "Company details, materials, diagram and instrument tests, with fixed data filled in for you."), ("Sign and export", "The client signs on screen and the A4 PDF is ready to share.")),
        (("Elige las letras", "Las letras A–G del art. 1 del D.M. 37/08 según el tipo de instalación."), ("Rellena y verifica", "Datos de la empresa, materiales, esquema y pruebas, con los datos fijos insertados solos."), ("Firma y exporta", "El cliente firma en pantalla y el PDF A4 está listo para compartir."))),
    "parcella-facile": S(
        (("Crea il documento", "Preventivo o parcella proforma: cliente, voci, quantità e prezzi."), ("Controlla i totali", "Cassa, IVA, ritenuta d’acconto e bollo facoltativo fino al netto da pagare."), ("Esporta il PDF", "Ordinato, con il tuo logo e le tue condizioni, pronto da inviare.")),
        (("Create the document", "Quote or pro-forma fee statement: client, items, quantities and prices."), ("Check the totals", "Contribution, VAT, withholding tax and optional stamp duty down to the net amount payable."), ("Export the PDF", "Tidy, with your logo and your terms, ready to send.")),
        (("Crea el documento", "Presupuesto o minuta proforma: cliente, conceptos, cantidades y precios."), ("Revisa los totales", "Cotización, IVA, retención y timbre opcional hasta el neto a pagar."), ("Exporta el PDF", "Ordenado, con tu logo y tus condiciones, listo para enviar."))),
    "saltworth": S(
        (("Inserisci gli ingredienti", "Prezzi e unità: se un prezzo cambia, si aggiornano tutte le ricette collegate."), ("Costruisci le ricette", "Costo per porzione, food cost in percentuale e margine unitario."), ("Decidi il prezzo", "Suggerimenti dal food cost desiderato e menu engineering per capire cosa tenere.")),
        (("Add your ingredients", "Prices and units: when a price changes, every linked recipe updates."), ("Build your recipes", "Cost per portion, food cost percentage and unit margin."), ("Decide the price", "Suggestions from your target food cost and menu engineering to see what to keep.")),
        (("Añade tus ingredientes", "Precios y unidades: si un precio cambia, se actualizan todas las recetas vinculadas."), ("Crea tus recetas", "Coste por ración, food cost en porcentaje y margen unitario."), ("Decide el precio", "Sugerencias desde el food cost deseado e ingeniería de menú para saber qué mantener."))),
    "padel-match-manager": S(
        (("Crea il torneo", "Scegli il formato (Americano, Mexicano, gironi, eliminazione), i giocatori e i campi."), ("Inserisci i risultati", "Turni e rotazioni sono automatici; la classifica si aggiorna dopo ogni partita."), ("Condividi con il gruppo", "Calendario, classifica e tabellone si inviano in pochi tocchi.")),
        (("Create the tournament", "Pick the format (Americano, Mexicano, round robin, elimination), the players and the courts."), ("Enter the results", "Rounds and rotations are automatic; the leaderboard updates after every match."), ("Share with the group", "Schedule, standings and bracket go out in a few taps.")),
        (("Crea el torneo", "Elige el formato (Americano, Mexicano, liguilla, eliminatoria), los jugadores y las pistas."), ("Introduce los resultados", "Rondas y rotaciones son automáticas; la clasificación se actualiza tras cada partido."), ("Comparte con el grupo", "Calendario, clasificación y cuadro se envían con unos toques."))),
    "aegis": S(
        (("Scegli come stai", "Il pulsante SOS apre un breve esercizio; oppure registra l’umore con un check-in."), ("Respira o medita", "Respirazione guidata, meditazioni e percorsi di più giorni, anche con i suoni offline."), ("Annota nel diario", "Uno spazio cifrato e protetto da PIN per dare forma ai pensieri.")),
        (("Choose how you feel", "The SOS button opens a short exercise; or log your mood with a check-in."), ("Breathe or meditate", "Guided breathing, meditations and multi-day programs, with offline sounds too."), ("Write in the journal", "An encrypted, PIN-protected space to give shape to your thoughts.")),
        (("Elige cómo estás", "El botón SOS abre un ejercicio breve; o registra tu ánimo con un check-in."), ("Respira o medita", "Respiración guiada, meditaciones y programas de varios días, también con sonidos sin conexión."), ("Anota en el diario", "Un espacio cifrado y protegido con PIN para dar forma a tus pensamientos."))),
    "flipeven": S(
        (("Inserisci costo e commissioni", "Prezzo d’acquisto, spese e commissioni della piattaforma, percentuali o fisse."), ("Scopri il pareggio", "Il prezzo minimo di vendita, il guadagno netto e il ROI, prima di comprare."), ("Tieni l’inventario", "Articoli per stato, con foto e date, e il riepilogo mensile dei guadagni.")),
        (("Enter cost and fees", "Purchase price, expenses and platform fees, percentage or fixed."), ("See the break-even", "The minimum selling price, net profit and ROI, before you buy."), ("Track your inventory", "Items by status, with photos and dates, and the monthly profit summary.")),
        (("Introduce coste y comisiones", "Precio de compra, gastos y comisiones de la plataforma, porcentuales o fijas."), ("Descubre el punto de equilibrio", "El precio mínimo de venta, el beneficio neto y el ROI, antes de comprar."), ("Lleva el inventario", "Artículos por estado, con fotos y fechas, y el resumen mensual de ganancias."))),
}
# correzione ortografica voluta: "si appone" (non "si apposita")
STEPS["rapportini-facili"]["it"][1] = ("Fai firmare il cliente", "La firma si appone direttamente sullo schermo del telefono o del tablet.")


def W(*rows):
    return {l: list(r) for l, r in zip(L3, rows)}


WHO = {
    "preventivi-facili": W(("Idraulici e termoidraulici", "Elettricisti", "Muratori e imprese edili", "Serramentisti e falegnami", "Artigiani e piccole imprese", "Professionisti con partita IVA"),
                           ("Plumbers and heating engineers", "Electricians", "Builders and construction firms", "Joiners and carpenters", "Tradespeople and small businesses", "Self-employed professionals"),
                           ("Fontaneros e instaladores", "Electricistas", "Albañiles y constructoras", "Carpinteros", "Autónomos y pequeñas empresas", "Profesionales con IVA propio")),
    "rapportini-facili": W(("Elettricisti e impiantisti", "Idraulici e installatori caldaie/clima", "Edilizia e ristrutturazioni", "Manutentori di ascensori e impianti", "Serramentisti, falegnami e fabbri", "Posatori e installatori", "Giardinieri e manutenzione del verde", "Capicantiere e liberi professionisti"),
                           ("Electricians and installers", "Plumbers and boiler/HVAC installers", "Builders and renovators", "Lift and plant maintenance technicians", "Joiners, carpenters and locksmiths", "Gardeners and grounds maintenance", "Site managers and freelancers"),
                           ("Electricistas e instaladores", "Fontaneros e instaladores de calderas/clima", "Construcción y reformas", "Técnicos de ascensores e instalaciones", "Carpinteros y cerrajeros", "Jardineros y mantenimiento de zonas verdes", "Jefes de obra y autónomos")),
    "manutenzioni-facili": W(("Termoidraulici", "Installatori di climatizzatori", "Elettricisti", "Manutentori di caldaie e pompe di calore", "Installatori di fotovoltaico e cancelli"),
                             ("Heating engineers", "Air-conditioning installers", "Electricians", "Boiler and heat-pump technicians", "Solar PV and gate installers"),
                             ("Fontaneros e instaladores", "Instaladores de aire acondicionado", "Electricistas", "Técnicos de calderas y bombas de calor", "Instaladores de fotovoltaica y puertas")),
    "giustafirma": W(("Installatori elettrici", "Idraulici e termoidraulici", "Installatori gas", "Antennisti e domotica", "Imprese impiantistiche"),
                     ("Electrical installers", "Plumbers and heating engineers", "Gas installers", "Antenna and home-automation installers", "System contractors"),
                     ("Instaladores eléctricos", "Fontaneros e instaladores de calefacción", "Instaladores de gas", "Antenistas y domótica", "Empresas de instalaciones")),
    "parcella-facile": W(("Geometri", "Architetti", "Ingegneri", "Periti e consulenti", "Liberi professionisti"),
                         ("Surveyors", "Architects", "Engineers", "Experts and consultants", "Freelancers"),
                         ("Agrimensores", "Arquitectos", "Ingenieros", "Peritos y consultores", "Autónomos")),
    "saltworth": W(("Ristoranti e trattorie", "Pizzerie", "Bar e caffetterie", "Pasticcerie e panifici", "Catering e laboratori"),
                 ("Restaurants and trattorias", "Pizzerias", "Bars and cafés", "Bakeries and pastry shops", "Catering and prep kitchens"),
                 ("Restaurantes y tabernas", "Pizzerías", "Bares y cafeterías", "Pastelerías y panaderías", "Catering y obradores")),
    "padel-match-manager": W(("Circoli di padel", "Gruppi di amici", "Organizzatori di tornei", "Istruttori e maestri"),
                             ("Padel clubs", "Groups of friends", "Tournament organisers", "Coaches and instructors"),
                             ("Clubes de pádel", "Grupos de amigos", "Organizadores de torneos", "Entrenadores e instructores")),
    "aegis": W(("Chi vuole una pausa nella giornata", "Chi ha bisogno di rallentare la sera", "Chi vuole costruire una routine di respiro", "Chi preferisce un’app senza pubblicità"),
               ("Anyone who wants a pause in the day", "Anyone who needs to slow down in the evening", "Anyone building a breathing routine", "Anyone who prefers an ad-free app"),
               ("Quien quiere una pausa en el día", "Quien necesita bajar el ritmo por la noche", "Quien quiere crear una rutina de respiración", "Quien prefiere una app sin publicidad")),
    "flipeven": W(("Rivenditori su Vinted", "Chi vende su eBay", "Chi vende su Wallapop e Depop", "Chi rivende per hobby o per lavoro"),
                  ("Vinted resellers", "eBay sellers", "Wallapop and Depop sellers", "Anyone reselling as a hobby or a job"),
                  ("Revendedores en Vinted", "Quien vende en eBay", "Quien vende en Wallapop y Depop", "Quien revende por afición o por trabajo")),
}

# servizi di terze parti dichiarati per app (da repository e informative)
SERVICES = {
    "preventivi-facili": ("RevenueCat", "Sentry", "Firebase Analytics"), "rapportini-facili": ("RevenueCat", "Sentry", "Firebase Analytics"),
    "manutenzioni-facili": ("RevenueCat", "Sentry", "Firebase Analytics"), "giustafirma": ("RevenueCat", "Sentry", "Firebase Analytics"),
    "padel-match-manager": ("RevenueCat", "Firebase Crashlytics", "Firebase Analytics"), "saltworth": ("RevenueCat", "Firebase Crashlytics", "Firebase Analytics"),
    "aegis": ("RevenueCat", "Firebase Crashlytics"), "flipeven": ("RevenueCat", "Firebase Analytics"),
}
SERVICE_ROLE = {  # servizio -> (it, en, es)
    "RevenueCat": ("acquisti", "purchases", "compras"), "Sentry": ("errori tecnici", "technical errors", "errores técnicos"),
    "Firebase Crashlytics": ("errori tecnici", "technical errors", "errores técnicos"), "Firebase Analytics": ("statistiche d’uso limitate", "limited usage statistics", "estadísticas de uso limitadas"),
}
# l'interruttore «Statistiche di utilizzo» esiste nelle sei app del rilascio di novembre
OPT_OUT = {"preventivi-facili", "rapportini-facili", "manutenzioni-facili", "giustafirma", "flipeven", "padel-match-manager"}

DATA_POINT = {  # dove stanno i dati (fatti verificati)
    "preventivi-facili": ("Preventivi, clienti e listini restano sul tuo telefono: nessun server li raccoglie.", "Quotes, clients and price lists stay on your phone: no server collects them.", "Presupuestos, clientes y tarifas se quedan en tu móvil: ningún servidor los recoge."),
    "rapportini-facili": ("Rapportini, clienti e foto restano sul tuo dispositivo; il backup su file (Android) o su iCloud (iOS) parte solo se lo scegli tu.", "Reports, clients and photos stay on your device; backup to a file (Android) or iCloud (iOS) only happens if you choose it.", "Partes, clientes y fotos se quedan en tu dispositivo; la copia en archivo (Android) o iCloud (iOS) solo se hace si tú lo eliges."),
    "manutenzioni-facili": ("Clienti e impianti restano sul tuo dispositivo; la rete serve solo per verificare gli acquisti e per la diagnostica.", "Clients and equipment stay on your device; the network is only used to verify purchases and for diagnostics.", "Clientes e instalaciones se quedan en tu dispositivo; la red solo se usa para verificar compras y para diagnóstico."),
    "giustafirma": ("Dichiarazioni e dati dell’impresa restano sul tuo dispositivo.", "Declarations and company data stay on your device.", "Declaraciones y datos de la empresa se quedan en tu dispositivo."),
    "parcella-facile": ("I documenti restano in un file sul tuo computer: nessun account e nessun server.", "Documents stay in a file on your computer: no account and no server.", "Los documentos se quedan en un archivo en tu ordenador: sin cuenta y sin servidor."),
    "saltworth": ("Ricette, ingredienti e report sono salvati sul tuo dispositivo; non li sincronizziamo nel cloud.", "Recipes, ingredients and reports are saved on your device; we do not sync them to the cloud.", "Recetas, ingredientes e informes se guardan en tu dispositivo; no los sincronizamos en la nube."),
    "padel-match-manager": ("La gestione dei tornei funziona offline e senza account; la rete serve per scaricare l’app, fare acquisti o inviare contenuti.", "Tournament management works offline and without an account; the network is needed to download the app, make purchases or send content.", "La gestión de torneos funciona sin conexión y sin cuenta; la red hace falta para descargar la app, comprar o enviar contenido."),
    "aegis": ("Il diario è cifrato e protetto da PIN; niente pubblicità e nessun account.", "The journal is encrypted and PIN-protected; no ads and no account.", "El diario está cifrado y protegido con PIN; sin publicidad y sin cuenta."),
    "flipeven": ("Inventario, costi e vendite restano sul tuo smartphone: nessun account e nessun cloud.", "Inventory, costs and sales stay on your smartphone: no account and no cloud.", "Inventario, costes y ventas se quedan en tu móvil: sin cuenta y sin nube."),
}

RELATED = {
    "preventivi-facili": ("rapportini-facili", "manutenzioni-facili", "giustafirma"),
    "rapportini-facili": ("preventivi-facili", "manutenzioni-facili", "giustafirma"),
    "manutenzioni-facili": ("preventivi-facili", "rapportini-facili", "giustafirma"),
    "giustafirma": ("preventivi-facili", "rapportini-facili", "manutenzioni-facili"),
    "parcella-facile": ("preventivi-facili", "giustafirma", "rapportini-facili"),
    "saltworth": ("preventivi-facili", "flipeven", "padel-match-manager"),
    "padel-match-manager": ("aegis", "flipeven", "saltworth"),
    "aegis": ("padel-match-manager", "saltworth", "flipeven"),
    "flipeven": ("saltworth", "padel-match-manager", "preventivi-facili"),
}


# modello di prezzo in una riga, da schede store e pagine verificate (nessun importo)
PRICE_FACT = {
    "preventivi-facili": ("3 preventivi gratis, poi acquisto singolo", "3 quotes free, then a one-time purchase", "3 presupuestos gratis, luego compra única"),
    "rapportini-facili": ("Gratis da scaricare, Pro in-app", "Free to download, Pro in-app", "Descarga gratis, Pro en la app"),
    "manutenzioni-facili": ("Primi 3 impianti gratis", "First 3 pieces of equipment free", "Primeras 3 instalaciones gratis"),
    "giustafirma": ("Prova gratis, PDF completo con sblocco", "Try free, full PDF with unlock", "Prueba gratis, PDF completo con desbloqueo"),
    "flipeven": ("Gratis fino a 10 articoli", "Free up to 10 items", "Gratis hasta 10 artículos"),
}
for _k, _v in PRICE_FACT.items():
    for _i, _l in enumerate(L3):
        if _v[_i] not in FACTS[_k][_l]:
            FACTS[_k][_l].append(_v[_i])

# Sezione "Per aziende" (tra "per chi e'" e "dati e privacy"), per le app che la prevedono.
COMPANY = {"rapportini-facili": {
    "it": """    <section class="container" id="aziende">
      <div class="product-plans v2-privacy">
        <div>
          <span class="section-label">PER AZIENDE E SQUADRE</span>
          <h2>Per aziende e squadre di tecnici</h2>
          <p>Hai più tecnici o posatori? Ognuno installa l’app dal proprio store e compila le proprie schede intervento e ordini di lavoro: il PDF esce con il logo dell’azienda e la firma del cliente, pronto da inviare dal cantiere.</p>
          <a href="mailto:kharonte.appdev@gmail.com?subject=Rapportini%20Facili%20per%20la%20mia%20azienda" class="hub-link">Scrivimi per un’esigenza aziendale →</a>
        </div>
        <ul class="v2-checks"><li>Ogni tecnico usa la propria copia dell’app: i dati restano sul suo telefono. Non c’è un archivio condiviso né la sincronizzazione tra dispositivi.</li><li>Logo e dati dell’azienda si impostano sull’app di ciascun tecnico, così tutti i PDF hanno lo stesso aspetto.</li><li>Firma del cliente sullo schermo e PDF subito pronto, anche senza rete.</li></ul>
      </div>
    </section>
""",
    "en": """    <section class="container" id="aziende">
      <div class="product-plans v2-privacy">
        <div>
          <span class="section-label">FOR COMPANIES AND TEAMS</span>
          <h2>For companies and teams of technicians</h2>
          <p>Several technicians or fitters? Each one installs the app from their own store and fills in their own job sheets and work orders: the PDF carries your company logo and the client’s signature, ready to send from the job site.</p>
          <a href="mailto:kharonte.appdev@gmail.com?subject=Work%20Orders%20for%20my%20company" class="hub-link">Write to me about a company need →</a>
        </div>
        <ul class="v2-checks"><li>Each technician uses their own copy of the app: data stays on their phone. There is no shared archive and no sync between devices.</li><li>Company logo and details are set on each technician’s app, so every PDF looks the same.</li><li>Client signature on screen and a PDF ready at once, even without a connection.</li></ul>
      </div>
    </section>
""",
    "es": """    <section class="container" id="aziende">
      <div class="product-plans v2-privacy">
        <div>
          <span class="section-label">PARA EMPRESAS Y EQUIPOS</span>
          <h2>Para empresas y equipos de técnicos</h2>
          <p>¿Varios técnicos o instaladores? Cada uno instala la app desde su tienda y rellena sus propios partes y órdenes de trabajo: el PDF lleva el logo de la empresa y la firma del cliente, listo para enviar desde la obra.</p>
          <a href="mailto:kharonte.appdev@gmail.com?subject=Partes%20de%20Trabajo%20para%20mi%20empresa" class="hub-link">Escríbeme para una necesidad de empresa →</a>
        </div>
        <ul class="v2-checks"><li>Cada técnico usa su propia copia de la app: los datos se quedan en su móvil. No hay archivo compartido ni sincronización entre dispositivos.</li><li>El logo y los datos de la empresa se configuran en la app de cada técnico, para que todos los PDF tengan el mismo aspecto.</li><li>Firma del cliente en pantalla y PDF listo al instante, incluso sin conexión.</li></ul>
      </div>
    </section>
""",
}}

# Chip "per chi e'" che portano a una pagina di mestiere: {(slug, lang): {testo: indirizzo}}
CHIP_LINKS = {("rapportini-facili", "it"): {"Posatori e installatori": "/rapportini-facili/posatori/"}}
