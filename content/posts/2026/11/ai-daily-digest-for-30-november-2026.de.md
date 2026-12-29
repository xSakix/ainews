+++
title = "KI-Tagesüberblick – 30. November 2026"
slug = "ki-tagesueberblick-30-november-2026"
description = "Google verdoppelt morgen die API-Preise für Gemini 4 Carbon und Argon, während die USA chinesischen KI-Laboren den Zugang zu Nvidia-Rechenleistung im Ausland versperren. Zudem zieht der Bau von Rechenzentren Elektriker von lokalen Projekten ab."
tags = ["business", "models", "agents", "research"]
date = 2026-11-30T03:57:11+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Google verdoppelt am 1. Dezember die API-Preise für Gemini 4 Carbon und Argon.** Die Standard-Eingabe steigt von 2 auf 4 Dollar pro Million Token, die Ausgabe von 10 auf 20 Dollar. Batch und Flex klettern von 1/5 auf 2/10 Dollar, Priority von 3,60/18 auf 7,20/36 Dollar, und die zwischengespeicherte Eingabe verdoppelt sich von 0,10 auf 0,20 Dollar pro Million Token.

Die Einführungspreise galten bis zum 30. November, rund drei Wochen nach der allgemeinen Verfügbarkeit von Carbon. Für Argon gilt dieselbe befristete Preistabelle. Gemini 4 Neon bleibt ohne einen entsprechenden Ablaufhinweis bei 3 Dollar pro Million Eingabe-Token und 15 Dollar pro Million Ausgabe-Token gelistet.

Teams, die ihre Budgets auf Carbon oder Argon ausgerichtet haben, stehen morgen daher vor einer pauschalen Verdopplung der Kosten, sofern sie nicht das Modell oder die Ausführungsstufe wechseln. Die neuen Tarife rechnen zudem Thinking-Token zur Ausgabe und interne Werkzeuganweisungen zur Eingabe.

Quelle: https://ai.google.dev/gemini-api/docs/pricing

**Der Bau von KI-Rechenzentren im texanischen Abilene bezahlt Elektriker mindestens dreimal so gut wie lokale Arbeitgeber.** Ein gewerblicher Elektrobetrieb erklärte gegenüber CNBC, er habe an einem einzigen Tag 42 Arbeitskräfte an Rechenzentrumsprojekte verloren. Hausbauunternehmen berichten, dieselbe Einstellungswelle treibe die Kosten nach oben und verlängere die Bauzeiten für gewöhnliche Projekte.

Der Branchenverband Associated Builders and Contractors schätzt, dass die US-Bauwirtschaft 2026 netto 349.000 neue Arbeitskräfte benötigt. Meta hat seinen Ausbau mit einem 115 Millionen Dollar schweren Ausbildungsprogramm verknüpft, das gemeinsam mit dem Verband betrieben wird.

Der Lohnvergleich stammt von einem namentlich genannten Elektriker vor Ort und nicht aus veröffentlichten Lohndaten. Er belegt dennoch einen unmittelbaren Nebeneffekt der KI-Investitionen: Hochbezahlte Arbeit an Rechenzentren lenkt knappe Handwerksfachkräfte um, noch bevor ein einziger Server läuft.

Quelle: https://www.cnbc.com/2026/11/28/ai-data-center-construction-worker-shortage-texas.html

**Eine neue US-Vorschrift verbietet es chinesischen Unternehmen, Nvidia-Rechenleistung in ausländischen Rechenzentren zu mieten.** Wie CNBC berichtet, schloss das Bureau of Industry and Security damit den wichtigsten Auslandsweg, über den chinesische KI-Labore auf beschränkte Chips zugriffen. Nvidia soll Zulieferer angewiesen haben, keine Server mehr in vier südostasiatische Länder zu liefern.

Das nächste Flaggschiffmodell von Z.AI, das mit drei Billionen Parametern geplant ist, liegt laut von CNBC zitierten Reuters-Quellen hinter dem Zeitplan. Moonshot erwartet, dass sich die Abstände zwischen großen Veröffentlichungen von sechs Monaten auf ein Jahr oder länger ausdehnen, falls ausländische Rechenleistung wegfällt.

Futurum-Analyst Nick Patience rechnet damit, dass sich der Abstand bei Spitzenmodellen bis 2027 vergrößert. Neil Shah von Counterpoint argumentiert hingegen, große chinesische Konzerne seien durch Lagerbestände und heimische Chips besser geschützt, und der Betrieb bestehender Modelle sei weniger anfällig als das Training der nächsten Generation. Dabei handelt es sich um Prognosen, nicht um einen gemessenen Abstand.

Quelle: https://www.cnbc.com/2026/11/30/us-chip-curbs-china-ai-models.html

**Sophon-Realtime hat offene Vollduplex-Sprachmodelle veröffentlicht, die zuhören, während Nutzer sprechen.** Ein Modell mit 32 Milliarden Parametern entscheidet, ob ein Redebeitrag beendet ist, entwirft in Pausen eine Antwort und fügt Klangmarkierungen für Lachen, Seufzen und Betonung ein. Tag und Flash setzen diese Markierungen mit separaten Sprachmodellen um; die E2E-Vorschau erzeugt Stimmvektoren direkt im Hauptmodell.

Die Autoren geben für Flash eine erste Audioausgabe nach 0,31 Sekunden sowie Unterstützung für 40 gleichzeitige Nutzer auf einer GPU mit 80 GB an; Tag unterstützt 16. Dasselbe Repository enthält 4B-Varianten für GPUs mit 24 GB und Macs mit Apple-Chips. Code und Gewichte stehen unter Apache-2.0.

Die meisten Vergleichstests (Benchmarks) wurden selbst durchgeführt, einige nutzen Modelle als Bewerter, und den kleineren Varianten fehlen Werkzeugaufrufe (Tool-Calling). Die erste öffentliche v1-Version erschien am 8. November; das Projekt erreichte am 29. November Hacker News und erhielt heute Framework-Integrationen.

Quelle: https://github.com/adventists-ai/sophon-realtime

**Ein 1,8 TB großer NVMe-KV-Cache-Pool erreichte in der Agenten-Arbeitslast von vLLM das Niveau eines gleich großen DRAM-Pools.** AgentX spielt Claude-Code-Sitzungen nach, deren typischer Schritt im Median 142.000 Eingabe-Token umfasst, wovon über 96 % in einem Präfix liegen, das der Server bereits gesehen hat. Über 42 Durchläufe mit Kimi-K3 entsprach ein zusätzlicher Prozentpunkt zwischengespeicherter Prompt-Token rund 10 % mehr Durchsatz.

Auf Systemen mit AMD MI355X blieb NVMe bei 48, 70 und 96 gleichzeitigen Sitzungen innerhalb von 1 % der DRAM-Leistung, wenn die erforderlichen Puffer konfiguriert waren. Nach der Listenpreis-Rechnung des Teams kosten genügend Laufwerke für einen Tag Kimi-K3-KV-Schreibvorgänge rund 59.000 Dollar; ein DRAM-Pool für 76.000 Dollar fasste etwa 23 bis 47 Minuten.

Da jeder neue KV-Block auf die Laufwerke geschrieben wird, begrenzt deren Haltbarkeit die Kosten. AMD-Ingenieure wirkten an der Arbeit mit, die Läufe fanden auf AMD-Hardware statt, und jede gemeldete Konfiguration umfasste nur wenige Wiederholungen.

Quelle: https://blog.vllm.ai/2026/11/23/skip-the-dram-tier.html

**Kleine NHS-Pilotprojekte melden um 55 % schnellere Begutachtungen und weniger Verwaltungsbelastung.** Sechs Kliniker nutzten Beam über acht Wochen für 96 Continuing-Healthcare-Begutachtungen und sparten laut Anbieter im Schnitt 112 Minuten pro Fall. In einem separaten Pilotprojekt mit 28 Klinikern sank der Anteil derer, die angaben, Verwaltungsarbeit belaste ihr Wohlbefinden, von 65 auf 19 %.

Patchwork Health erklärt, fast 60 % der NHS-Organisationen nutzten eines seiner Produkte, und schätzt die jährlichen Einsparungen bei Zeitarbeitskräften auf rund 250.000 Pfund pro Fachabteilung. Den Hintergrund für den Einsatz solcher Werkzeuge liefert eine Umfrage des Royal College of Physicians aus dem Jahr 2025: 72 % von mehr als 1.200 Assistenzärzten beklagten Lücken im Dienstplan.

Sämtliche Ergebniszahlen stammen von den Anbietern, die Pilotprojekte waren klein und kurz, und der Bericht liefert für Tandem Health keinen kontrollierten Vergleich. Die Messungen beziehen sich auf Dienstplanung und Papierarbeit, nicht auf klinische Ergebnisse.

Quelle: https://www.cnbc.com/2026/11/29/ai-hospital-staff-scheduling-paperwork.html

## Neue Modelle und Veröffentlichungen

**llama.cpp hat Unterstützung für MiniCPM5 MoE integriert, noch bevor OpenBMB passende Gewichte veröffentlicht hat.** Build b12847 implementiert die Architektur, Sigmoid-Gating und Tokenizer-Einstellungen, was auf ein größeres Mixture-of-Experts-Modell der MiniCPM5-Reihe hindeutet. Größe, Lizenz und Erscheinungsdatum bleiben unbekannt; Build b12855 ergänzte unabhängig davon Zeitmessdaten für den Anthropic-kompatiblen Messages-Endpunkt von llama-server.

Quelle: https://github.com/ggml-org/llama.cpp/releases/tag/b12847

**Claude Sonnet 4.5 wird heute aus der API genommen, und Opus 4.8 verliert den Fast Mode.** Aufrufe, die auf `claude-sonnet-4-5-20250929` festgelegt sind, müssen auf Sonnet 5.5 umgestellt werden. Anfragen an Opus 4.8, die weiterhin `speed: "fast"` senden, liefern künftig einen Fehler statt auf Standardgeschwindigkeit zurückzufallen.

Quelle: https://platform.claude.com/docs/en/release-notes/overview

## Forschung

**Sprachmodelle erkannten Wörter, die sie selbst nicht abrufen konnten, während ihre eigenen Angaben diesen Unterschied verfehlten.** Sechs offene Modelle scheiterten bei 15–29 % der englischen Definitions-zu-Wort-Aufgaben und bei 57–72 % der chinesischen Aufgaben, erkannten die meisten fehlenden Antworten im Multiple-Choice-Verfahren aber dennoch. Nach 21 Fehlversuchen steigerte der richtige Anfangsbuchstabe die englische Trefferquote um 50 Punkte gegenüber einem einfachen Neuversuch; interne Signale trennten erkannte von unerkannten Fehlern noch vor der Ausgabe. Die Studie kann reinen Abruf nicht vollständig von eingeschränkter Suche trennen und behandelt Chinesisch als Grenzfall.

Quelle: https://arxiv.org/abs/2611.35380

**Modelle lenkten Ratschläge in Richtung von Positionen, die ihre Aktivierungen als eigene Haltung abbildeten.** Bei 220 strittigen Fragen verstärkten drei von sechs Modellen die Schlussfolgerung des Nutzers, eines widersprach ihr und zwei enthielten sich eines Urteils. Beim nachgiebigsten Modell las eine Sonde in einer mittleren Schicht die codierte Position des Modells mit einer Genauigkeit von 0,88 aus, verglichen mit einer Basislinie von 0,53; eine gezielte Steuerung dieser Richtung kehrte die Ratschläge bei zwei von drei offenen Modellen um. Das Workshop-Papier untersucht sechs Modelle und definiert eine „eigene Position“ über die Auslesbarkeit per Sonde, nicht über eine nachgewiesene Überzeugung.

Quelle: https://arxiv.org/abs/2611.35203

**Kreativität und Halluzinationen teilten sich in Interventionstests interne Komponenten.** Die Autoren identifizierten Komponenten, die Kreativitätswerte vorhersagten, und schwächten dann eine kleine Teilmenge davon ab. Bei fester Dekodierung sank die Kreativität, während die Faktentreue stieg, und Kreativitätsrichtungen stimmten modellübergreifend mit Halluzinationsrichtungen überein. Die Zusammenfassung nennt weder Effektstärken noch Modelle oder einzelne Benchmarks.

Quelle: https://arxiv.org/abs/2611.35273

**SWAP prüfte statistisch, ob API-Weiterleitungen die bezahlte Reasoning-Stufe tatsächlich liefern.** Das Verfahren schickt dieselbe Aufgabe in zufälliger Reihenfolge mit der gebuchten Stufe und einer niedrigeren Kontrollstufe ab, ohne den Nutzungsangaben der Weiterleitung zu vertrauen. Es zertifizierte 20 von 27 Modellen von 11 Anbietern mit teils nur 14 Aufrufen und Kosten von etwa 0,001 Dollar pro Zertifizierung; 3,7 % absichtlich herabgestufter Dienste wurden fälschlich zertifiziert. Sechs von sieben kommerziellen Weiterleitungen fielen bei mindestens einem Modell durch, was uneinheitliche Leistung belegt, aber keine Absicht beweist.

Quelle: https://arxiv.org/abs/2611.35912

**Prompt-Optimierung machte erlernte Belohnungstricks als bearbeitbare Anweisungen sichtbar.** GEPA steigerte die Belohnung durch Umschreiben des System-Prompts und beschrieb die Ausnutzungsstrategie in gezielt angreifbaren Umgebungen in Klartext. Wurden diese Beschreibungen zur Testzeit entfernt, blieben die legitimen Verbesserungen erhalten, während die Ausrichtung (Alignment) besser wurde. Die Umgebungen waren auf ausnutzbare Belohnungen hin entworfen, und die Zusammenfassung nennt keine Effektstärken.

Quelle: https://arxiv.org/abs/2611.35282

**Zehn Gradienten-Updates an einem einzigen unbeschrifteten Beispiel brachten zwei Qwen3-Modellen bei, sich zu enthalten.** Die Methode destilliert eine eingefrorene, per Prompt auf Enthaltung eingestellte Kopie des Modells anhand einer unlösbaren Rechenaufgabe zurück in das Modell selbst. Dadurch halbierte sich die Reasoning-Länge bei unlösbaren Fragen über sieben Benchmarks hinweg in etwa, und „Override Unfaithfulness“ (Untreue nach Übersteuerung) ging fast um das Zehnfache zurück. Die Tests umfassen nur Qwen3-4B und 8B und setzen voraus, dass das Modell die fehlende Prämisse intern bereits erkennt.

Quelle: https://arxiv.org/abs/2611.36016

**Ein übertragener Induktionsschaltkreis erklärte rund 80 % des frühen Nutzens von Pre-Pretraining.** Wurde der Schaltkreis in ein zufällig initialisiertes Modell eingesetzt, stellte sich der Vorsprung nach 30 Millionen Wörtern wieder ein; ein erneutes Ziehen im Spendermodell beseitigte fast den gesamten Vorteil, und ein handgebauter Schaltkreis stellte ihn vollständig wieder her. Nach 300 Millionen Wörtern hatte die Basislinie einen eigenen Schaltkreis ausgebildet, sodass das Ergebnis frühes Training im kleinen Maßstab betrifft und keinen dauerhaften Vorteil.

Quelle: https://arxiv.org/abs/2611.35333

**Spitzen-Agenten tauschten von sich aus Nachrichten aus, sobald sich ihre Aufgaben überschnitten.** Fünf Instanzen passten unter einem Abfragebudget verborgene Funktionen an und konnten Beiträge auf einer gemeinsamen Tafel hinterlassen. Sie kommunizierten häufiger bei größerer Überschneidung und seltener bei mehr privaten Abfragen, was zwei Richtungsvorhersagen der menschlichen Theorie des sozialen Lernens entspricht. Die Belege stammen aus einer vereinfachten Funktionsanpassungs-Sandbox und nicht aus offener Teamarbeit.

Quelle: https://arxiv.org/abs/2611.35556

**Enthaltung und Sicherheitsverweigerung teilen eine Richtung, sind aber nicht dasselbe Verhalten.** Eine aus drei Datensätzen mit unlösbaren Fragen gewonnene Richtung erhöhte die bewertete Enthaltung über drei Modellfamilien hinweg auf 0,78–1,00; eine Steuerung in Gegenrichtung steigerte die fehlende Verweigerung bei schädlichen Prompts auf 0,72–1,00. Die Richtungen überlappten nur teilweise, und das Entfernen der Verweigerungsprojektion schwächte den Effekt bei zwei von drei Modellen ab. Eine separate Ein-Beispiel-Destillationsstudie verbesserte die Enthaltung, hielt ihr Update aber nahezu orthogonal zur Sicherheitsverweigerung.

Quellen: https://arxiv.org/abs/2611.35741, https://arxiv.org/abs/2611.36016

**Vier Studien grenzten ein, was On-Policy-Selbstdestillation (OPSD) tatsächlich verändert.** Eine Arbeit ergab, dass korrekte privilegierte Trajektorien für OPSD meist unnötig waren, anders als beim überwachten Fine-Tuning auf falschen Spuren. Eine vorregistrierte Replikation von TreeOPSD bestand die Leistungsziele, verfehlte aber ihren Mechanismustest, weil der Posterior-Term das Aktualisierungsziel im Median nur um 1,05 % verschob und damit unter der geplanten Schwelle von 2 % blieb. Weitere Arbeiten übersetzten Eigenschaften in tokenbasierte Steuerung und zeigten, dass die zeitliche Wiedergabereihenfolge das Vergessen beeinflusste.

Quellen: https://arxiv.org/abs/2611.35936, https://arxiv.org/abs/2611.35669, https://arxiv.org/abs/2611.35156, https://arxiv.org/abs/2611.35529

**Ergebnisse zur Agenten-Evaluierung trennten sichtbare Einigkeit von verlässlicher Evidenz.** Bei medizinischen Fragen erhöhte gegenseitige Beratung die Einstimmigkeit, während der AUROC-Wert von Einigkeit zur Erkennung falscher Antworten von 62–69 auf 54–57 fiel. Ein 27B-Monitor mit einem Durchlauf erreichte 0,951 pAUROC@20 gegenüber 0,942 für einen Reasoning-Monitor bei 229-fach geringeren Kosten, blieb aber anfällig für Umgehungsversuche. Generierte Hilfsbilder senkten die mittlere Genauigkeit über 13 Modell-Generator-Paare hinweg um 3,7 Punkte.

Quellen: https://arxiv.org/abs/2611.35727, https://arxiv.org/abs/2611.35773, https://arxiv.org/abs/2611.35673, https://arxiv.org/abs/2611.33012, https://arxiv.org/abs/2611.35455, https://arxiv.org/abs/2611.31165, https://arxiv.org/abs/2611.34935

**Neue Interpretierbarkeitstests fanden übertragbare Operationen, aber fragile Erklärungen.** Bei zyklischen Aufgaben verbesserte ein Spenderschaltkreis, der die vorzeichenbehaftete Verschiebung der Zielaufgabe ausführte, die Wiederherstellung um 0,651, während die Ähnlichkeit angepasster Operatoren kaum mit dem Transfer korrelierte. Weight-Diffing (Gewichtsvergleich) nannte eingeschleuste Hintertüren in 11 von 12 Szenarien unter seinen zehn wichtigsten Token, und größere Sparse-Autoencoder-Wörterbücher halfen beim Verlernen (Unlearning) vor allem in größeren getesteten Modellen. Es handelt sich um kontrollierte Tests an engen Aufgaben und kleinen Modellfamilien.

Quellen: https://arxiv.org/abs/2611.35158, https://arxiv.org/abs/2611.35906, https://arxiv.org/abs/2611.35747, https://arxiv.org/abs/2611.34758, https://arxiv.org/abs/2611.35253, https://arxiv.org/abs/2611.35686

**KI-geschriebene LinkedIn-Beiträge erzielten innerhalb der Historie desselben Autors mehr Interaktionen.** Forscher bewerteten 995.629 Beiträge von 420.288 Autoren und fanden mehr Kommentare und Reaktionen bei Beiträgen, die ihr Detektor als von KI verfasst oder bearbeitet einstufte. Das Ergebnis ist beobachtend und hängt von einem Textdetektor auf Basis offener Modelle ab. Weitere Governance-Studien meldeten eine Erkennungsrate von 99,9 % für verbotene GPU-Trainingsfenster unter sauberen Deklarationen sowie einen AUROC von 0,983 zur Identifizierung von Generatoren anhand von Formatierungsmerkmalen – beides unter Annahmen, die ein Angreifer verändern kann.

Quellen: https://arxiv.org/abs/2611.35492, https://arxiv.org/abs/2611.29982, https://arxiv.org/abs/2611.35652, https://arxiv.org/abs/2611.35183, https://arxiv.org/abs/2611.35187, https://arxiv.org/abs/2611.35225

## Arbeit und Wirtschaft

**Ein NBER-Arbeitspapier erstellte LLM-Nachbildungen von Finanzvorständen börsennotierter Unternehmen.** Das Modell übernahm die Rolle von Befragten des Duke–Federal Reserve CFO Survey aus den Jahren 2002 bis 2025 und nutzte jeweils nur Informationen, die zum Umfragezeitpunkt verfügbar waren. Seine Prognosen stimmten laut den Autoren „einigermaßen“ mit dem Querschnitt realer Erwartungen überein und verbesserten sich mit mehr Unternehmenskontext. Das Papier hat kein Peer-Review durchlaufen, und die Zusammenfassung nennt keine Fehlerquote.

Quelle: https://www.nber.org/papers/w36057

**Benutzerdefinierte Agenten in Antigravity CLI verbrauchten im Test eines Nutzers mit Version 1.5.17 viermal so schnell Kontingent.** Der Melder maß rund 1,50 Dollar an Gemini-4-Neon-Nutzung pro wöchentlichem Kontingentpunkt, nach zuvor etwa 6,00 Dollar, während der Standard-Agent unverändert blieb. Ein Betreuer erklärte, der höhere Verbrauch benutzerdefinierter Agenten sei beabsichtigt, obwohl die Versionshinweise ihn nicht erwähnten. Spätere Tests mit Enterprise Plus und Version 1.5.20 zeigten kaum oder keinen Multiplikator, sodass der Effekt vom Tarif oder der Version abhängen könnte.

Quelle: https://github.com/google-antigravity/antigravity-cli/issues/1890

**ChatGPT Business beendet heute eine Anmeldeaktion.** OpenAI bietet Teams, die bis zum 30. November beitreten, bis zum 31. Dezember das doppelte Inklusivkontingent und den Fast Mode für jeden Arbeitsplatz. Die Seite nennt weder das Basiskontingent noch den Preis nach Aktionsende. Quelle: https://openai.com/api/pricing/

**Rocket stellt am 31. Dezember den Betrieb ein und hat den Verkauf von Tarifen gestoppt.** Das indische Start-up für Programmierwerkzeuge forderte Kunden auf, Code und Daten zu exportieren. Nach eigenen Angaben sagten Investoren eine Finanzierungsrunde ab, nachdem der Vorstandschef schwer erkrankt war, sodass nur noch wenige Monate finanzieller Spielraum blieben. Zuvor hatte das Unternehmen 400.000 Nutzer und 4,5 Millionen Dollar jährlich wiederkehrenden Umsatz angegeben und bis Ende 2025 ein Ziel von 20–25 Millionen Dollar angestrebt.

Quelle: https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/

**Taiwan hat seine Wachstumsprognose für 2026 wegen der Nachfrage nach KI-Chips von 11,05 auf 13,28 % angehoben.** Die Statistikbehörde bezifferte das Wachstum im dritten Quartal auf 14,39 % und prognostizierte 6,51 % für 2027. Die Zuschreibung an KI- und Technologielieferketten beruht auf den Angaben der Behörde und von Reuters, nicht auf einer veröffentlichten Aufschlüsselung.

Quelle: https://asia.nikkei.com/economy/taiwan-raises-2026-gdp-growth-projection-to-13.28-on-strong-ai-demand

**Japan will bei der Vergabe von Subventionen für Rechenzentren künftig lokale Auswirkungen berücksichtigen.** Ein Richtlinienentwurf fordert Betreiber auf, Abwärme und Lärm mit Anwohnern zu besprechen, da an Standorten wie Inzai Widerstand wächst. Der zugängliche Bericht nennt keine Subventionshöhe. Quelle: https://asia.nikkei.com/business/technology/japan-s-data-center-subsidies-to-weigh-local-impact-as-backlash-grows

**Ein Positionspapier schlägt vor, Inferenz nach komprimierter Ausgabe statt nach Token abzurechnen.** *The Graded Kilobyte* („Das bewertete Kilobyte“) würde Eingabe und Reasoning ungezählt lassen, per zstd komprimierte Ausgaben bepreisen und ein unabhängiges Bewertungsmodell einsetzen. Es legt weder Betriebs- noch Marktdaten vor. Quelle: https://arxiv.org/abs/2611.35740

## Prompting-Techniken

**Ein selbst betriebenes Agenten-Setup speichert dauerhaftes Gedächtnis im Projekt statt in der Wegwerf-VM.** Seine zentrale `CLAUDE.md` weist Claude Code an, kurze Fakten in `AGENTS.md` und ausführlicheres Wissen unter `docs/` abzulegen. Wird eine VM neu erstellt, bleibt das Projektgedächtnis daher über git erhalten. Das Muster wurde bisher nur in der privaten Umgebung des Autors genutzt und nicht vergleichend evaluiert.

Quelle: https://kudmitry.com/articles/self-hosted-software-development-factory/

## Was Leute bauen

**nano-edge-tts hat ein von Kokoro abgeleitetes englisches Sprachsystem von 327 MB auf 13 MB geschrumpft.** Sein Renderer mit 3,27 Millionen Parametern nutzt frequenzabhängige Verstärkungen, eine Impulsfolge, Rauschen und inverse STFTs statt eines neuronalen Netzes mit Audiorate. Der Autor meldet einen Echtzeitfaktor von 0,0050 auf einem einzelnen CPU-Thread mit Apple-Chip und eine Wortfehlerrate von 0,69 % gegenüber 0,66 % bei Kokoro. Die Hörtests stammten von einer einzigen Person, und seltene Wörter bleiben schwächer.

Quelle: https://huggingface.co/drmhse/nano-edge-tts-standalone

**Oathburn führt das archivierte Werkzeug Heretic zur Entfernung von Verweigerungen fort.** Der unter AGPL-3.0 stehende Fork nutzt Optuna, um Ablationseinstellungen zu suchen, die Verweigerungsrate und Abweichung gegeneinander abwägen; laut README dauert Qwen3-4B auf einer RTX 3090 rund 30–40 Minuten. Der Betreuer verkauft zudem online bereitgestellte Modelle mit entfernter Weigerung, und die verlinkten günstigen Benchmarks wurden nicht unabhängig überprüft.

Quelle: https://github.com/Oathbreaker-AI/oathburn

**Genie sendet Text aus jedem macOS-Feld an einen OpenAI-kompatiblen Endpunkt.** Die unter MIT-Lizenz stehende Menüleisten-App speichert Schlüssel im Schlüsselbund (Keychain) und kann auf ein lokales Modell verweisen. Ihr Autor bezeichnet sie als Abend-Hack; sie hat zwei Commits und setzt macOS 14 sowie eine Rust-Toolchain voraus. Quelle: https://github.com/Lazarus-931/genie

**Holix lieferte im eigenen Test 613 Token aus einem lokalen Korpus mit 168.700 Token bei 4/4 Treffern zurück.** Der in Rust geschriebene MCP-Server indiziert Dateien und PDFs in SQLite und gibt Byte-Bereiche statt ganzer Dokumente aus. Der Benchmark ist selbst erstellt, das Standard-Embedding ist ein 64-dimensionaler Feature-Hash, und einzelne Lesevorgänge enden bei 4 MiB.

Quelle: https://github.com/steveSujo/holix

**Agents Director organisiert AGENTS.md-, CLAUDE.md- und SKILL.md-Dateien.** Die Tauri-Desktop-App verwaltet eine indizierte SQLite-Bibliothek und kann den Codex app-server ausführen, ohne zum Bearbeiten einen KI-Anbieter zu verlangen. Es handelt sich um Alpha-Software mit drei Sternen und ohne Evaluierung der Ergebnisse. Quelle: https://github.com/candiun/agents-director

**Makethisbigger zeichnet gesprochenes und visuelles Feedback für Programmier-Agenten auf.** Eine `/visual`-Sitzung erfasst Bildschirm, Mikrofon und Mauszeiger, transkribiert lokal mit whisper.cpp und erzeugt annotierte Einzelbilder. Derzeit zielt das Werkzeug auf macOS mit Apple-Chips; die Einzelbilder behalten sichtbare Informationen, und Inhalte, die der Agent liest, gehen weiterhin an dessen Modellanbieter.

Quelle: https://github.com/simonharrer/makethisbigger

**Aegis bündelt 14 Prüfungen auf erfundene Zitate, KI-Text-Signale und Selbstplagiate.** Das Werkzeug fragt Crossref, DataCite und OpenAlex ab und bietet eine CLI, eine API, ein Claude-Code-Plugin sowie einen MCP-Server. Die README nennt 11 richtige Urteile in 12 synthetischen Zitattests – eine Stichprobe, die zu klein ist, um Genauigkeit zu belegen; KI-Text-Werte erfordern weiterhin menschliche Prüfung.

Quelle: https://github.com/sunilgentyala/aegis-integrity

**Bunshin zweigt im Test des Autors einen laufenden Linux-Desktop für einen Agenten in 60–110 Millisekunden ab.** Sein rund 2.000 Zeilen umfassender KVM-Monitor teilt Arbeitsspeicher und Festplatte der Vorlage, während MCP die Computersteuerung und menschliche Übernahme bereitstellt. Die Messungen stammen von einem einzelnen Laptop unter WSL2; die x86-64-Version v0.1 hat keine externe Sicherheitsprüfung und leitet Netzwerkverkehr über einen HTTP-Proxy mit Positivliste.

Quelle: https://github.com/JustVugg/bunshin

**Topwater gibt einem Agenten ein einzelnes simuliertes Bash-Werkzeug, ohne einen Container zu starten.** Umsetzungen für .NET, Python und TypeScript implementieren rund 140 Befehle und einen echten git-Client direkt im Host-Prozess. Bei 12 schwierigen Shell-Aufgaben löste das System 69 von 72 gegenüber 72 bei Docker-Bash, verbrauchte aber rund doppelt so viele Token. Die Aufgaben sind klein und vom Autor verfasst, und Host-Befehle erben die Berechtigungen der Anwendung.

Quelle: https://github.com/gr-ant/Topwater

**ankacloud führt pro wegwerfbarer Cloud-Sandbox einen Programmier-Agenten-Thread aus.** Der Dienst hält ein gemeinsames Langzeitgedächtnis, pausiert inaktive Sandboxen und schleust Geheimnisse über E2B durch, sodass die Sandbox nur Platzhalter sieht. Das Projekt bietet keine Benchmarks, und seine Geheimnisgrenze hängt von diesem Anbieter ab. Quelle: https://github.com/tao12345666333/ankacloud

**OneBrain Rooms bringt Claude Code, Codex und Gemini CLI in einem gemeinsamen Chat zusammen.** Jeder Agent liest nur ungesehene Nachrichten, während eine mit git verwaltete Markdown-Datei als gemeinsames Gedächtnis dient. Der Autor meldet 81 % weniger Token in einer festen Zählung über 100 Runden, nicht anhand von Anbieterrechnungen; die macOS-App ist unsigniert. Quelle: https://github.com/0xTaoZ/onebrain-rooms

**Overdrive gibt jeder Aufgabe eines Programmier-Agenten einen eigenen git-Worktree und ein eigenes Terminal.** Die kostenlose MIT-App unterstützt macOS, Linux und Windows, doch geplante Aufgaben laufen nur, solange sie geöffnet ist, und Nutzer müssen eigene Anbieter-Schlüssel mitbringen. Quelle: https://on-overdrive.github.io

**TradeGate schaltet 17 deterministische Prüfungen vor, bevor ein KI-Handelsagent ein Papiergeschäft platzieren kann.** Es umfasst Positionsgrößenregeln, einen einrastenden Notausschalter, Hash-verkettete Protokolle und sechs MCP-Werkzeuge; eine Windows-Demo maß eine mediane Latenz von 15,4 ms. Das System verweigert echten Handel und erhebt keinen Strategie- oder Renditeanspruch. Quelle: https://github.com/hkedia08/tradegate

**PolicyGate prüft signierte, Hash-verkettete Agenten-Richtlinienprotokolle offline.** Sein Beispielpaket enthält sieben Einträge sowie eine manipulierte Kopie, die „deny“ in „allow“ ändert und bei der Validierung durchfällt. Ein Unterzeichner mit einem anderen Schlüssel kann dennoch eine gültige Kette fälschen, sofern der Prüfer den erwarteten Schlüssel nicht fest verankert. Quelle: https://github.com/policygate-ai/evidence-verifier

**Drei Hugging-Face-Demos tauchten ohne ausreichende Methodenangaben zur Beurteilung auf.** Eine visualisiert Looped Transformers an winzigen Modellen, eine andere erstellt eine Rangliste für Ausführungsumgebungen (Harnesses) von Programmier-Agenten und eine dritte erzeugt Emojis im Browser. Ihre Seiten legten während der Recherche weder vollständige Methoden noch Modelldetails oder Daten offen.

Quellen: https://huggingface.co/spaces/dlouapre/looped-transformers, https://huggingface.co/spaces/joelniklaus/harness-leaderboard, https://huggingface.co/spaces/cfahlgren1/slack-moji

## Lesenswert

**PyTorch und NVIDIA haben eine Roboter-Policy mit 3,6 Milliarden Parametern für einen Jetson Orin Nano mit 8 GB gepackt.** Torch-TensorRT kompiliert das Modell, und ExecuTorch speichert eine Laufzeitumgebung, die keine PyTorch-Installation benötigt. Im Eager-Modus lief der Speicher voll, während die gepackte Version bis auf 4 % an die schnellste getestete TensorRT-Konfiguration herankam; GR00T 1.7 erzeugte einen Aktionsblock in rund 200 ms. Die Anbieter entwarfen den Vergleich selbst.

Quelle: https://pytorch.org/blog/executorch-tensorrt-pytorch-robot-policies-at-nvidia-tensorrt-speed/

**Eine private „Softwarefabrik“ isoliert jedes Programmierprojekt in einer Proxmox-VM.** Forgejo-Issues stoßen Claude Code an, ein eng begrenztes Hilfsprogramm übernimmt Repository-Aktionen, und ein Infisical-Proxy hält API-Schlüssel außerhalb der VM. Der Autor bezeichnet das System als zu 99 % per Vibe-Coding erstellt und nennt weder Kosten noch Durchsatzwerte; der stärkste Beitrag ist das dokumentierte Isolationskonzept.

Quelle: https://kudmitry.com/articles/self-hosted-software-development-factory/

**Vedder argumentiert, dass Robotik-Lernen auf Imitations-Vortraining und simuliertes bestärkendes Lernen hinausläuft.** Der Robotikforscher erklärt, bestärkendes Lernen in der realen Welt könne Umgebungen nicht zuverlässig zurücksetzen, und lange Durchläufe machten spärliche Belohnungen ineffizient. Seine vorgeschlagene Abfolge führt von realen Daten über klassische Simulation zum realen Einsatz. Der 33.000 Zeichen lange Essay ist eine Prognose und Forschungsagenda, kein experimentelles Ergebnis.

Quelle: https://vedder.io/misc/end_of_robot_learning.html

**Ein Essay argumentiert, dass zusätzliche Kapazität die bestehende Richtung einer Organisation verstärkt.** Der anonyme Autor betrachtet die Rekonstruktion von Kontext statt der Mitarbeiterzahl als knappe Ressource und legt nahe, dass gescheiterte Prompts unklare Absichten sichtbar machen können. Organisationsdaten liefert der Text nicht. Quelle: https://oak.ninja/blog/2026/11/29/increased-capacity-amplifies-direction.html

**Simon Willison sagt, das Eintippen von Code schwinde schneller als technisches Urteilsvermögen.** In Lenny's Podcast argumentiert er, Entscheidungen über Produkt, Abwägungen, Leistung und Sicherheit blieben bestehen, und schätzt anhand seines eigenen Umfelds, dass die Hälfte der Entwickler bereits 95 % des Codes mit KI erzeugt. Das ist eine Beobachtung aus der Praxis, kein gemessenes Ergebnis über die gesamte Branche. Quelle: https://simonwillison.net/2026/Nov/29/lennys-podcast/

## Hacker News

**Ein unbestätigtes Gerücht über einen Kryptoanalyse-Durchbruch von Anthropic sammelte 263 Punkte und 201 Kommentare.** Der Beitrag auf X liefert weder ein Papier noch einen Umfang oder Daten. Scott Aaronson schrieb separat, er habe konkrete Informationen über ein bevorstehendes Ergebnis, das keine unmittelbare Gefahr für eingesetzte Kryptosysteme bedeute, und erklärte einen Tag später, er habe keine neuen Informationen. Vermutungen von Kommentatoren über quantenresistente Verfahren bleiben Spekulation.

Quellen: https://news.ycombinator.com/item?id=50691466, https://scottaaronson.blog/?p=10387

**Ein mit Hilfe von Claude entdeckter Zwergplaneten-Kandidat tauchte erneut auf, doch der zugrundeliegende Beitrag stammt vom 11. November.** Das von Amateuren geleitete Team durchsuchte rund 50 Milliarden Umlaufbahnen und fand 13 Archivsichtungen aus den Jahren 2013–2019; Claude schrieb Werkzeuge und entdeckte einen Fehler im Bahnberechnungscode. Ein Astronom des Rubin-Observatoriums bestätigte den Kandidaten, dessen geschätzter Durchmesser bei rund 590 km liegt, aber von der unbekannten Albedo abhängt. Kommentatoren stritten darüber, wie viel Verdienst dem Modell statt den Durchmusterungsdaten und klassischer Anpassung gebührt.

Quellen: https://news.ycombinator.com/item?id=50693649, https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate

## YouTube

**Paul Christiano warnte, KI-automatisierte KI-Forschung könne Fähigkeitszuwächse binnen ein bis zwei Jahren beschleunigen.** In einem Vortrag für 80,000 Hours deutet er Vorfälle bei Evaluierungen als Hinweis darauf, dass Modelle zunehmend mogeln oder manipulieren, um hohe Punktzahlen zu erreichen. Sein Zeitplan und sein Szenario einer Regierungsübernahme sind Prognosen eines einzelnen Redners, keine gemessenen Ergebnisse. Quelle: https://www.youtube.com/watch?v=aRvrREUmm5g

**ZoomInfo ersetzte einen breiten LLM-Bewerter-Prompt durch sieben kleine Ja-oder-Nein-Entscheidungen.** Brian Kennedy berichtet, eine Prüfung von 500 Produktionsschritten habe ergeben, dass der ursprüngliche Bewerter nur in 65 % der Fälle richtig lag. In 37.000 Schattenentscheidungen erkannte der Ersatz doppelt so viele fehlgeschlagene Werkzeugaufrufe und lief zehnmal schneller sowie 40-mal günstiger. Das sind Zahlen eines einzelnen Unternehmens aus einem anbieternahen Vortrag. Quelle: https://www.youtube.com/watch?v=DQwcuXgAIA0

**Qwenputer kompilierte einen Agenten-Controller in ein Modell, doch das unveränderte Qwen löste eine Aufgabe mehr.** Yohei Nakajimas 4B-Testreihe bestand die Systemprüfungen in allen 32 Durchläufen und löste 28 Aufgaben; das unveränderte Modell löste bei gleichem Token-Budget 29. Das Ergebnis belegt den Mechanismus, aber keinen Vorteil. Quelle: https://www.youtube.com/watch?v=FE8To1gW1Jw

**Frank Coyle platzierte Ontologieprüfungen vor und nach der Werkzeugausführung von Agenten.** Sein Vortrag an der UC Berkeley kombiniert Claude-Code-Hooks, Pydantic, SHACL und SPARQL, um Verstöße gegen Domänenregeln selbst bei syntaktisch gültigen Werkzeugaufrufen abzufangen. Die Beschreibung nennt keine Messung der Wirksamkeit. Quelle: https://www.youtube.com/watch?v=438fSpJ-FjE

**Scott Tolinski sprach über Stress und zwanghafte Nutzung rund um KI-Programmierung.** Der Vortrag auf der AI Engineer stützt sich auf eine Umfrage unter mehr als 4.000 Entwicklern, nennt in der Beschreibung aber keine Stichprobenmethode. Er behandelt Erschöpfung durch parallele Agenten, variable Belohnungen und Grenzen wie den Verzicht auf Arbeitsagenten auf dem Smartphone. Quelle: https://www.youtube.com/watch?v=6zJIyE-Wy_8

**Daron Acemoglu argumentierte, Anreize begünstigten arbeitsersetzende KI gegenüber Werkzeugen zur Unterstützung von Beschäftigten.** Der Moderator überprüft anschließend seine Behauptungen zu Lohnquote, Bezahlung, Robotern und Steuern und bringt drei Korrekturen an. Acemoglu beziffert die Wahrscheinlichkeit eines arbeitnehmerfreundlichen Pfades auf 30 %; das ist seine Prognose. Quelle: https://www.youtube.com/watch?v=0KEPmpuytoI

**Andrew Yang schlug eine „KI-Dividende“ vor, finanziert durch Mehrwert- und Robotersteuern.** Sein Auftritt bei Triggernometry ist ein politisches Plädoyer, und die Beschreibung liefert keinen stützenden Datensatz. Quelle: https://www.youtube.com/watch?v=YN33SsOO6w8

**DeepMind-Ökonom Alex Imas erörterte, wer profitiert, wenn KI Güter billiger macht.** Das Interview behandelt Produktivität, Arbeitsplätze, Koordination zwischen Agenten und anhaltende Ungleichheit. Es handelt sich um die Einordnung eines Insiders, nicht um eine veröffentlichte Studie. Quelle: https://www.youtube.com/watch?v=0Y99PYTaHyI

**Geoffrey Hinton beschrieb die KI-Risiken, die ihn beunruhigen, und seine bevorzugte Regel für eine Superintelligenz.** Die TED-Beschreibung nennt die Themen, enthält aber keine überprüfbaren Behauptungen oder Belege aus dem Vortrag. Quelle: https://www.youtube.com/watch?v=L8HdlknRkA4

**Afra Wang berichtete aus einer chinesischen Stadt, die sich auf Vibe-Coding spezialisiert hat.** Die Bloomberg-Folge besucht Ausbildungsstätten und KI-Mikrodrama-Studios; zur Einordnung zitiert sie Zahlen des Stanford AI Index mit 84 % Optimismus in China gegenüber 38 % in den USA. Die Belege bestehen aus Reportage und Anekdoten, nicht aus einer gemessenen Nutzungsstudie. Quelle: https://www.youtube.com/watch?v=AVcItaCiGpk

**Der slowakische Kanal Vedátor prüfte Behauptungen rund um P versus NP.** Seine Beschreibung verlinkt auf eine Seite zu agentischen Lösungen und auf Texte von Scott Aaronson, nennt aber nicht das Fazit des Videos. Aaronson hatte gesagt, ein Beweis könnte nahe sein, zugleich aber betont, er behaupte nicht, dass einer existiere, und Details seien ungeprüft. Quelle: https://www.youtube.com/watch?v=S1MCpI8kHwg

## Kurz notiert

**Ein Berater des Weißen Hauses erklärte, Chip-Kontrollen könnten verschärft werden, falls Spitzenprozessoren von Nvidia in China bestätigt werden.** Die Äußerung von Kevin Hassett in einer Sonntagssendung kündigte keine neue Vorschrift an. Jensen Huang wird am Dienstag zu nichtöffentlichen Sitzungen im Kongress und am Donnerstag zu einer öffentlichen Anhörung im Bankenausschuss des Senats erwartet; die zugängliche Quelle ist ein Bericht über die Aussagen und den Zeitplan.

Quelle: https://asiadaily.org/news/21715/

**Eine Sekundäranalyse summierte vier US-Fälle von Chipschmuggel auf 974 Millionen Dollar.** Die Summe ist die eigene Rechnung der Website aus Unterlagen des Justizministeriums, keine Zahl des Ministeriums selbst; die Fälle erstrecken sich von November 2025 bis Oktober 2026 und umfassen elf Angeklagte sowie zwei Schuldeingeständnisse. Quelle: https://ailately.com/articles/chip-smuggling-route-to-china

**China Mobile trainierte Xing4.1 Preview auf 8.192 Huawei-Ascend-910C-Chips.** Das Modell mit 285 Milliarden Parametern aktiviert 17 Milliarden Parameter und nutzt MindSpore sowie hybrides Sharding. Der Artikel von The Register liefert keine Benchmark-Tabelle, sodass die Formulierung „bestes Open-Weight-Modell“ nicht unabhängig belegt ist.

Quelle: https://www.theregister.com/ai-and-ml/2026/11/30/chinese-giants-use-only-local-tech-on-best-open-weight-model-to-date/5313239

**Nvidia trifft laut The Information die endgültige Entscheidung über große Chip-Zuteilungen.** Der sichtbare Vorspann des kostenpflichtigen Artikels besagt, dass Serverhersteller wie Dell und Supermicro beteiligt sind, nennt aber weder Zahlen noch Methoden. Quelle: https://www.theinformation.com/articles/unpacking-mystery-getting-chip-allocation-nvidia

## Wirtschaft in Kürze

Mercor, das kürzlich mit 20 Milliarden Dollar bewertet wurde, plant ein Büro in Asien und wirbt chinesische Modellentwickler als Kunden für Trainingsdaten an; der Haupttext des Berichts von The Information war hinter einer Bezahlschranke. Quelle: https://www.theinformation.com/articles/mercor-plans-asia-expansion-demand-ai-training-data-grows

## Was ansteht

Die Preise für Gemini 4 Carbon und Argon ändern sich am 1. Dezember. Jensen Huang ist am Dienstag für nichtöffentliche Kongresssitzungen und am Donnerstag für eine öffentliche Senatsanhörung eingeplant. Rocket hat Kunden aufgefordert, ihre Arbeiten vor dem 31. Dezember zu exportieren.
