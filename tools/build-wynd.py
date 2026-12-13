"""Genera la pagina Wynd (it/en/es) dal generatore delle altre pagine app. Solo iOS: niente pulsante Google Play.
Uso: python3 tools/build-wynd.py (poi tools/build-intl.py per fr/de)."""
import importlib.util,json,re,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
spec=importlib.util.spec_from_file_location("bf",R/"tools/build-facili.py");bf=importlib.util.module_from_spec(spec);spec.loader.exec_module(bf)
if ("wynd","Wynd") not in bf.OTHERS: bf.OTHERS.append(("wynd","Wynd"))
PRIV="https://kharonte.dev/wynd/privacy.html"
bf.APPS["wynd"]=dict(name="Wynd",cls="wynd",accent="#ff5a1f",category="BusinessApplication",
 ios="https://apps.apple.com/it/app/id6841507800",appid="6841507800",play="com.kharonte.wynd",privacy=PRIV,support=PRIV,
 it=dict(title="Wynd — Trascrivi riunioni e vocali, offline",
  desc="Registra riunioni, lezioni e vocali: trascrizione, parlanti, riassunti e azioni con IA sul telefono. Nessun account, l’audio non va sul cloud.",
  og_t="Wynd — Registratore con trascrizione e riassunti IA sul telefono",tw_t="Wynd — Riunioni e vocali trascritti sul telefono",
  pill="TRASCRIZIONE E IA SUL TELEFONO • NESSUN ACCOUNT",h1a="Riunioni e vocali,",h1b="trascritti sul tuo telefono.",
  sub="Registra anche a schermo spento e ottieni trascrizione, parlanti, riassunto e azioni da fare. Trascrizione e IA girano sul dispositivo: l’audio non viene caricato su nessun server.",
  note="Wynd è uno strumento di appunti: trascrizioni e riassunti generati dall’IA possono contenere errori, rileggili prima di usarli.",
  alt="Schermata di Wynd: elenco delle registrazioni con riunioni, note vocali e lezioni",
  feat_t="Dalla registrazione al verbale.",
  feats=[("Registrazione a schermo spento","Registra per ore in background, con la notifica di stato; se il telefono si spegne all’improvviso i file vengono recuperati."),
   ("Trascrizione sul telefono","Un modello di riconoscimento vocale scaricato sul dispositivo trascrive le registrazioni senza inviarle a un server."),
   ("Riconoscimento dei parlanti","Distingue chi parla, con colori e nomi modificabili, e divide il testo in paragrafi leggibili."),
   ("Riassunto, decisioni e azioni","Un’IA locale estrae punti chiave, decisioni e azioni da fare, che puoi esportare nel calendario (.ics) o condividere."),
   ("Mappa mentale e capitoli","Naviga le registrazioni lunghe con i capitoli per argomento e una mappa mentale della conversazione."),
   ("Chiedi all’archivio e confronta","Fai domande sulle tue registrazioni oppure confronta due riunioni per vedere che cosa è cambiato.")],
  plans_h="Scopri Wynd",plans_p="Registra un breve audio e guarda la trascrizione sul tuo telefono.",
  plans_more="Gratis da scaricare, con un modello di trascrizione incluso. Le funzioni Pro si sbloccano con un acquisto in-app: prezzi e contenuti sono indicati nell’app prima dell’acquisto.",
  faqs=[("Serve una connessione a internet?","Solo la prima volta, per scaricare i modelli di intelligenza artificiale (alcune centinaia di MB, da huggingface.co). Dopo il download, trascrizione e riassunti funzionano senza connessione."),
   ("I miei audio vanno su un server?","No: registrazioni, trascrizioni e riassunti restano sul dispositivo, a meno che tu non scelga di esportarli o condividerli. L’app può inviare in forma anonima rapporti sugli errori (Sentry) e alcuni eventi sull’acquisto Pro (Firebase Analytics); puoi disattivarli in Impostazioni."),
   ("Devo creare un account?","No: nessun login e nessun cloud."),
   ("In quali lingue funziona?","L’interfaccia è in italiano, inglese, spagnolo, francese e tedesco; riassunti e risposte dell’IA sono scritti nella lingua della registrazione."),
   ("Che cosa posso esportare?","Verbali in PDF, Markdown, sottotitoli SRT, azioni nel calendario (.ics) e un backup completo."),
   ("Su quali dispositivi è disponibile?","Su iPhone e iPad, dall’App Store. La versione Android è in fase di test e non è ancora pubblica.")]),
 en=dict(title="Wynd — Transcribe meetings and voice notes, offline",
  desc="Record meetings, lectures and voice notes: transcription, speakers, summaries and action items with AI on your phone. No account, audio never goes to the cloud.",
  og_t="Wynd — Voice recorder with on-device AI transcription and summaries",tw_t="Wynd — Meetings and voice notes transcribed on your phone",
  pill="ON-DEVICE TRANSCRIPTION AND AI • NO ACCOUNT",h1a="Meetings and voice notes,",h1b="transcribed on your phone.",
  sub="Record with the screen off and get a transcript, speakers, a summary and action items. Transcription and AI run on the device: your audio is not uploaded to any server.",
  note="Wynd is a note-taking tool: transcripts and AI-generated summaries can contain mistakes, so read them before relying on them.",
  alt="Wynd screenshot: list of recordings with meetings, voice notes and lectures",
  feat_t="From recording to minutes.",
  feats=[("Screen-off recording","Record for hours in the background with a status notification; if the phone shuts down unexpectedly the files are recovered."),
   ("Transcription on your phone","A speech-recognition model downloaded to the device transcribes your recordings without sending them to a server."),
   ("Speaker recognition","Tells who is speaking, with colours and editable names, and splits the text into readable paragraphs."),
   ("Summary, decisions and actions","A local AI pulls out key points, decisions and action items, which you can export to your calendar (.ics) or share."),
   ("Mind map and chapters","Move through long recordings with topic chapters and a mind map of the conversation."),
   ("Ask your archive and compare","Ask questions about your recordings, or compare two meetings to see what changed.")],
  plans_h="Discover Wynd",plans_p="Record a short clip and see the transcript on your own phone.",
  plans_more="Free to download, with a transcription model included. Pro features unlock with an in-app purchase: prices and contents are shown in the app before you buy.",
  faqs=[("Do I need an internet connection?","Only the first time, to download the AI models (a few hundred MB, from huggingface.co). After the download, transcription and summaries work offline."),
   ("Does my audio go to a server?","No: recordings, transcripts and summaries stay on the device unless you choose to export or share them. The app can send anonymous error reports (Sentry) and a few Pro purchase events (Firebase Analytics); you can turn them off in Settings."),
   ("Do I need an account?","No login and no cloud."),
   ("Which languages does it support?","The interface is in Italian, English, Spanish, French and German; AI summaries and answers are written in the language of the recording."),
   ("What can I export?","Minutes as PDF, Markdown, SRT subtitles, action items to your calendar (.ics) and a full backup."),
   ("Which devices is it available on?","On iPhone and iPad, from the App Store. The Android version is being tested and is not public yet.")]),
 es=dict(title="Wynd — Transcribe reuniones y notas de voz, sin nube",
  desc="Graba reuniones, clases y notas de voz: transcripción, interlocutores, resúmenes y tareas con IA en tu móvil. Sin cuenta, el audio no va a la nube.",
  og_t="Wynd — Grabadora con transcripción y resúmenes con IA en el móvil",tw_t="Wynd — Reuniones y notas de voz transcritas en tu móvil",
  pill="TRANSCRIPCIÓN E IA EN EL MÓVIL • SIN CUENTA",h1a="Reuniones y notas de voz,",h1b="transcritas en tu móvil.",
  sub="Graba incluso con la pantalla apagada y obtén transcripción, interlocutores, resumen y tareas. La transcripción y la IA se ejecutan en el dispositivo: el audio no se sube a ningún servidor.",
  note="Wynd es una herramienta de apuntes: las transcripciones y los resúmenes generados por la IA pueden contener errores, revísalos antes de usarlos.",
  alt="Captura de Wynd: lista de grabaciones con reuniones, notas de voz y clases",
  feat_t="De la grabación al acta.",
  feats=[("Grabación con la pantalla apagada","Graba durante horas en segundo plano, con una notificación de estado; si el teléfono se apaga de golpe, los archivos se recuperan."),
   ("Transcripción en tu móvil","Un modelo de reconocimiento de voz descargado en el dispositivo transcribe tus grabaciones sin enviarlas a un servidor."),
   ("Reconocimiento de interlocutores","Distingue quién habla, con colores y nombres editables, y divide el texto en párrafos legibles."),
   ("Resumen, decisiones y tareas","Una IA local extrae puntos clave, decisiones y tareas, que puedes exportar al calendario (.ics) o compartir."),
   ("Mapa mental y capítulos","Navega por grabaciones largas con capítulos por tema y un mapa mental de la conversación."),
   ("Pregunta a tu archivo y compara","Haz preguntas sobre tus grabaciones o compara dos reuniones para ver qué ha cambiado.")],
  plans_h="Descubre Wynd",plans_p="Graba un audio corto y mira la transcripción en tu propio móvil.",
  plans_more="Descarga gratuita, con un modelo de transcripción incluido. Las funciones Pro se desbloquean con una compra en la app: los precios y contenidos se indican en la app antes de comprar.",
  faqs=[("¿Necesito conexión a internet?","Solo la primera vez, para descargar los modelos de inteligencia artificial (unos cientos de MB, desde huggingface.co). Después de la descarga, la transcripción y los resúmenes funcionan sin conexión."),
   ("¿Mi audio va a un servidor?","No: grabaciones, transcripciones y resúmenes se quedan en el dispositivo, salvo que decidas exportarlos o compartirlos. La app puede enviar de forma anónima informes de errores (Sentry) y algunos eventos de la compra Pro (Firebase Analytics); puedes desactivarlos en Ajustes."),
   ("¿Tengo que crear una cuenta?","No: sin inicio de sesión y sin nube."),
   ("¿En qué idiomas funciona?","La interfaz está en italiano, inglés, español, francés y alemán; los resúmenes y respuestas de la IA se escriben en el idioma de la grabación."),
   ("¿Qué puedo exportar?","Actas en PDF, Markdown, subtítulos SRT, tareas al calendario (.ics) y una copia de seguridad completa."),
   ("¿En qué dispositivos está disponible?","En iPhone e iPad, desde la App Store. La versión de Android está en fase de pruebas y todavía no es pública.")]))
for lang in ("it","en","es"):
    s=bf.page("wynd",lang)
    s=re.sub(r'<a class="google-play-btn".*?</a>\s*','',s,flags=re.S)
    def ld(m):
        d=json.loads(m.group(1))
        if d.get("@type")=="SoftwareApplication":
            d["operatingSystem"]="iOS";d.pop("installUrl",None)
        return '<script type="application/ld+json">\n'+json.dumps(d,ensure_ascii=False,indent=2)+'\n  </script>'
    s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
    s=s.replace("products.css?v=20261212x","products.css?v=20261212x")
    s=re.sub(r'src="((?:\.\./)*)icon\.png"',lambda m:'src="/assets/app-icons/wynd-128.webp"',s)
    out=R/"wynd"/("index.html" if lang=="it" else f"{lang}/index.html");out.parent.mkdir(exist_ok=True)
    out.write_text(s,encoding="utf-8");print("ok",out.relative_to(R),len(s))
