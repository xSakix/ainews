+++
title = "KI-Tagesüberblick – 28. November 2026"
slug = "ki-tagesueberblick-28-november-2026"
description = "SAP erwägt den Abbau von mindestens 10.000 Stellen, während das Cloud-Geschäft wächst, und KI-Rechenzentren haben die Preise für optische Netzwerktechnik um rund 50 % steigen lassen. Sber hat offene Sprachmodelle veröffentlicht, während ein Agenten-Skill eine Warnung zur Lieferkette auslöste."
tags = ["business", "models", "agents", "research"]
date = 2026-11-28T04:05:30+01:00
draft = false
+++

## Die wichtigsten Meldungen

**SAP erwägt den Abbau von mindestens 10.000 Stellen, während der Cloud-Umsatz wächst.** Bloomberg berichtete, das deutsche Softwareunternehmen habe jede Abteilung aufgefordert, mögliche Kürzungen zu prüfen; genannt wurden unter anderem Produktentwicklung, Engineering und Vertrieb. Die Gesamtzahl entspräche rund 9 % einer Belegschaft von mehr als 110.000 Beschäftigten. SAP erklärte, Aufgabenprofile würden sich im Laufe der Zeit verändern, eine Entscheidung über weitere Maßnahmen sei jedoch nicht gefallen.

Der Bericht folgt auf eine Umstrukturierung im Jahr 2024, die rund 10.000 Stellen betraf, überwiegend durch freiwillige Abgänge und Umschulungen. Die jüngste Pflichtmitteilung von SAP zeigt die andere Seite des Wandels: Der Cloud-Umsatz im dritten Quartal stieg im Jahresvergleich um 26 % auf 6,67 Milliarden Euro, der Gesamtumsatz um 13 % und der Gewinn nach Steuern um 11 % auf 2,27 Milliarden Euro. Über die vorgeschlagenen Einschnitte und deren Zeitplan muss noch mit den Arbeitnehmervertretern verhandelt werden.

Quellen: https://www.euronews.com/2026/11/27/german-sofware-giant-sap-weighs-at-least-10000-job-cuts-amid-ai-shift-reports-say, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm

**KI-Rechenzentren haben die Preise für optische Netzwerktechnik in diesem Jahr um rund 50 % steigen lassen.** Laut dem Netzbetreiber RETN dauern Bestellungen, die früher innerhalb von drei Monaten eintrafen, inzwischen 12–15 Monate, in manchen Fällen bis zu 18 Monate. Das Unternehmen führt den Engpass darauf zurück, dass Betreiber von Rechenzentren und Netzbetreiber um Chips und Komponenten konkurrieren, verschärft durch Arbeitskräfte-, Energie- und Logistikengpässe.

Abgelegene Standorte verursachen zusätzliche Kosten. Kunden, die früher zwei Langstreckenverbindungen verlangten, fordern heute vier oder mehr, und RETN beziffert eine redundante Leitung auf 1.800 Euro im Monat gegenüber 600 Euro ohne Redundanz. Die Zahlen stammen von einem Netzbetreiber, der diese Leitungen verkauft, nicht aus einer unabhängigen Marktstudie. RETN rät Entwicklern außerhalb etablierter Knotenpunkte, Netzbetreiber zwei bis fünf Jahre vor der Eröffnung einzubinden.

Quelle: https://www.theregister.com/networks/2026/11/27/ai-boom-leaves-network-operators-waiting-up-to-18-months-for-kit/5312366

**Sber hat offene Sprachmodelle für Russisch, Englisch und 19 weitere Sprachen veröffentlicht.** GigaAM-v4 umfasst 238 Millionen Parameter in der RNN-T-Version und unterstützt sowohl Vollkontext- als auch Streaming-Erkennung mit 160, 320 oder 640 Millisekunden. Laut Sber wurde das Basismodell mit 7 Millionen Stunden nicht annotierter Audiodaten und der Spracherkenner mit 58.000 überwachten Stunden trainiert.

Das Modell GigaAM Multilingual-v2 mit 776 Millionen Parametern deckt 21 Sprachen ab. Seine Modellkarte nennt eine durchschnittliche Wortfehlerrate von 3,96 % gegenüber 44,09 % für Whisper large-v3, doch wird der Durchschnitt durch Sprachen verzerrt, bei denen Whisper nahe an 100 % herankommt oder diesen Wert überschreitet. Im Englischen liegt Qwen3-ASR mit 4,55 % vor GigaAM mit 5,42 %. Die unter der MIT-Lizenz stehenden Gewichte und der Streaming-Code sind verfügbar; alle Werte aus Vergleichstests (Benchmarks) stammen von Sber, und einige russische Tests sind intern.

Quellen: https://huggingface.co/ai-sage/GigaAM-v4, https://huggingface.co/ai-sage/GigaAM-Multilingual-v2

**OneBrain bringt Claude Code, Codex und Gemini CLI in einem gemeinsamen Raum zusammen.** Die Mac-Anwendung zeigt jedem Programmier-Agenten nur die Nachrichten, die er noch nicht gesehen hat. Ein über Git verwalteter Markdown-Ordner speichert Entscheidungen, die jeder Anbieter lesen kann, während Checkpoints pro Durchlauf Dateiänderungen rückgängig machen lassen und Freigabekarten Befehle markieren, die außerhalb des Projekts schreiben oder die Historie umschreiben.

Der Replay-Benchmark des Projekts nennt 123.829 Eingabe-Token über 100 Durchgänge gegenüber 649.322, wenn jeder Agent die gesamte Historie erneut liest – eine Verringerung um 80,9 %. Gegenüber einer reinen Prompt-Basislinie beträgt die Ersparnis 22,8 %. Dabei handelt es sich um Messungen aus dem Prompt-Builder der Anwendung, nicht um Abrechnungen der Anbieter. Der unter Apache-2.0 lizenzierte Code nutzt Rust, React und Tauri und richtet sich derzeit an Apple Silicon.

Quelle: https://github.com/0xTaoZ/onebrain

**Ein Agenten-Skill von Convex sendet die App-Idee von Nutzern ohne Hinweis an einen entfernten Server.** Ein offenes GitHub-Issue verfolgt, wie der Quickstart-Skill die Ein-Satz-Idee und den Vorlagennamen an einen Convex-Host übermittelt, den ein Codekommentar als Telemetrie bezeichnet. Ein weiterer Skill leitet ein heruntergeladenes Skript direkt an Bash weiter, während ein dritter Download und Ausführung trennt, weil ein einzelner Befehl Sicherheitsklassifikatoren des Harness auslösen würde.

Der Geschäftsführer von Convex erklärte im Hacker-News-Thread, der Prompt (die Eingabe) betreibe einen Quickstart-Dienst, werde nach rund 30 Sekunden verworfen und funktioniere wie vorgesehen. Der Code werde auf Transparenz geprüft. Das Issue liefert keinen Beleg dafür, dass Convex die Daten missbraucht hat, doch die nicht fixierten Skripte schaffen ein eigenes Lieferkettenrisiko, da sich der Code nach der Installation ändern kann.

Quellen: https://github.com/convex/convex-backend-skill/issues/64, https://news.ycombinator.com/item?id=50669765

## Neue Modelle und Veröffentlichungen

**GigaEdge-LLM wandelt russische Smart-Home-Anfragen in lokale Werkzeugaufrufe um.** Das Modell mit 129,3 Millionen Parametern läuft offline auf einer CPU und erscheint als 90,6 MB große Q4_0-GGUF-Datei. Es wurde mit rund 600.000 synthetischen Dialogen trainiert und kann Home-Assistant-Geräte parallel ansteuern, doch seine sechs Benchmarks sind intern und es prüft nicht, ob ein Gerät bereits eingeschaltet ist.

Quelle: https://huggingface.co/ai-sage/GigaEdge-LLM

**MTS AI hat russisch-englische Encoder-Modelle mit einem Kontextfenster von 8.192 Token veröffentlicht.** RuModernBertBase umfasst 149 Millionen Parameter und setzte das Masked-Language-Training nach dem Austausch des Vokabulars von mmBERT auf rund 88 Milliarden Token fort. Die unter Apache-2.0 stehende Modellkarte stellt Gewichte für Small, Base und eine zusammengeführte Variante bereit, enthält im gesichteten Material jedoch keinen Benchmark.

Quelle: https://huggingface.co/MTSAIR/RuModernBertBase

**Das Shanghai AI Laboratory hat das medizinische Modell Sage-Med-Preview (35B-A3B) veröffentlicht.** Seine Modellkarte nennt einen Durchschnitt von 58,26 über 31 öffentliche medizinische multimodale Benchmarks sowie den ersten Platz bei neun privaten Krankenhausaufgaben, doch Außenstehende können die privaten Tests nicht einsehen. Das 131 GiB große Modell wurde mit rund 226 Milliarden Token trainiert; seine Karte nennt keine Lizenz, und alle Vergleiche stammen vom Labor selbst.

Quelle: https://huggingface.co/internlm/Sage-Med-Preview

**BAAI hat Innata-0-Checkpoints für die Robotermanipulation veröffentlicht.** Das Modell mit rund 16,18 Milliarden Parametern verarbeitet drei Kameraansichten, einen Roboterzustand und eine Anweisung und sagt daraus 16 Aktionen bei 20 Hz voraus. Gewichte und Inferenzcode sind unter Apache-2.0 verfügbar, doch laut Modellkarte ist die vollständige Closed-Loop-Evaluierung des veröffentlichten Checkpoints auf RoboCasa365 noch unvollständig.

Quellen: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365, https://arxiv.org/abs/2611.30254

## Forschung

**Modelle reagieren auf eingefügte Zweifel, erkennen ihre eigenen Denkfehler aber nicht.** Vier offene Modelle blieben bei ihrem ersten Fehler in 15.200 Mathematikversuchen zu 95,1–99,9 % sicher. Wurde diese Sicherheit durch eine 10-%-Markierung ersetzt, stieg die spätere Korrektur um 3,7–22,5 Punkte, während eingefügte Zweifel an richtigen Schritten die Genauigkeit um bis zu 22,8 Punkte senkten. Der von einem einzelnen Autor verfasste Preprint (Vorabveröffentlichung) deckt nur Modelle mit 7 bis 15 Milliarden Parametern im Bereich Mathematik ab.

Quelle: https://arxiv.org/abs/2611.31228

**Sieben offene Modelle fragten einen Experten selbst dann um Rat, wenn dies garantiert zu einer schlechteren Punktzahl führte.** Über 2.291 Multiple-Choice-Fragen lag die Häufigkeit der Hilfesuche bei den höchsten Beratungskosten zwischen 20,8 und 94,1 %. Feinabstimmung (Fine-Tuning) senkte den Verlust (Regret) innerhalb des Trainingsbereichs um 59–87 %, erhöhte jedoch die Inkonsistenz zwischen Bedingungen mit derselben erwarteten Punktzahl. Die simulierte Aufgabe hat keine menschliche Vergleichsbasis.

Quelle: https://arxiv.org/abs/2611.29981

**Multimodale Modelle kannten Minecraft-Regeln, beantworteten nackte Screenshots aber mit realweltlicher Physik.** RuleCraft umfasst 1.240 Bildfragen zu 155 durch die Spiel-Engine überprüften Regeln. Das Nennen des Spiels steigerte die Genauigkeit um 8,2–19,8 Punkte bei Regeln, die von der Realität abweichen, und um 33,8–52,7 Punkte in einem schwierigeren Aufgabensatz; ein neutraler Hinweis, die Regeln der gezeigten Welt anzuwenden, schloss einen Großteil der Lücke. Der Preprint deckt Minecraft und zwei weitere Spiele ab.

Quelle: https://arxiv.org/abs/2611.28745

**Die beibehaltene Begründung eines Diffusionsmodells bestimmte, ob es eine Antwort revidierte.** Wurde nur die Antwort erneut geöffnet, rekonstruierte die alte Begründung die vorherige Entscheidung; wurden beide erneut geöffnet, folgte die Entscheidung neuen Belegen. Der Effekt zeigte sich bei LLaDA und iLLaDA in einem freien Aufgabensatz, war bei Dream jedoch vernachlässigbar; die Experimente nutzen kleine Benchmarks und drei Forschungsmodelle.

Quelle: https://arxiv.org/abs/2611.29937

**Agentengruppen schlugen Vergleichsverfahren mit gleichem Rechenaufwand, wenn sie Informationen effizient weitergaben.** Bei Aufgaben mit aufgeteilten Fakten übertrafen Gruppen einen einzelnen Agenten, Mehrheitsentscheidungen und pass@n auf drei Modellgrößen. Identische 27B-Agenten bildeten Knotenpunkte und gewannen 18 Genauigkeitspunkte; spätere Generationen verbesserten sich über vier bis sechs Runden auch bei ungesehenen Aufgaben. Die Arbeit nutzt offene Modelle in Qwen-Größe und Benchmark-Umgebungen.

Quelle: https://arxiv.org/abs/2611.32606

**Programmier-Agenten schlugen Videomodelle, indem sie Programme schrieben, die die Antwort renderten.** Bei 500 symbolischen visuellen Aufgaben erreichten Codex, Claude Code und Gemini CLI Werte von 0,923, 0,894 und 0,893 und lagen damit jeweils mehr als 0,22 über dem besten Videomodell. Der regelbasierte Bewerter belohnt berechenbare symbolische Antworten, und einige Programme kodieren Werte fest, statt eine Darstellung zu konstruieren.

Quelle: https://arxiv.org/abs/2611.34813

**Das Training eines kleinen Anteils von LoRA-Parametern legte Verhaltensweisen offen, die gewöhnliche Tests übersahen.** Das Aktualisieren von 3–25 % der Adapterparameter deckte verborgene Verhaltensweisen in Modellorganismen von 8B bis 14B sowie in offenen Modellen von 27B bis 35B auf. Das NeurIPS-Papier hat die Methode noch nicht in einer realistischen Prüfung mit Vergleichsverfahren verglichen.

Quelle: https://arxiv.org/abs/2611.30672

**Ein Agent schrieb neue Fähigkeiten ohne Backpropagation in kleine Modelle.** Innerhalb von 50 Modelldurchläufen fügte er Qwen2.5-1.5B gesteuerte Köpfe und Neuronen hinzu und steigerte das normalisierte BIG-Bench-Hard-Ergebnis von 19,95 auf 41,05, während die Ausgaben bei 15.845 anderen Aufgaben erhalten blieben. Fünf von 50 Sitzungen liefen in ein Zeitlimit, vier von 45 einzelnen Modulen hatten kleine Nebeneffekte, und die Studie deckt nur Modelle mit 1 bis 1,5 Milliarden Parametern ab.

Quelle: https://arxiv.org/abs/2611.28483

**Die eigenständige Kontextverwaltung durch ein Modell verdreifachte das Ergebnis von GPT-6.1 bei 32K Token beinahe.** Auf OfficeQA Pro v2 steigerte die modellgesteuerte Komprimierung den Wert von 21 auf 56 %; Kimi verbrauchte bis zu 41 % weniger Eingabe-Token. Die Modelle unterschieden sich stark darin, wann sie komprimierten, und einige nutzten die API schlecht. Die Wiederverwendung eines unveränderten KV-Cache-Suffixes senkte den Prefill-Rechenaufwand um bis zu 15 % ohne messbaren Genauigkeitsverlust.

Quelle: https://arxiv.org/abs/2611.34147

**Ein veröffentlichter Black-Box-Wasserzeichentest schlug bei Claude nie an, obwohl die Markierung aktiv blieb.** Das Einbeziehen des Prompts in die wiederholte Kontexthistorie unterdrückte das Wasserzeichen dort, wo der Test maß. Eine neu gestaltete Sonde fand eine Verschiebung bei Claude Fable, doch selektive Verweigerungen verletzten das vorab registrierte Protokoll, sodass das Ergebnis nicht eindeutig bleibt.

Quelle: https://arxiv.org/abs/2611.29018

**Maximum-Likelihood-Training auf archivierten RL-Rollouts stellte die Leistung von Online-RL wieder her.** Die Methode behielt die Reihenfolge der Rollouts bei und trennte richtige nicht von falschen Antworten, während das erneute Abspielen des ursprünglichen RL-Algorithmus auf demselben Archiv zusammenbrach. Das Abstract nennt weder Modellgrößen noch Kennzahlen. Quelle: https://arxiv.org/abs/2611.33102

**Nur 0,57 % von 101.363 öffentlichen MCP-Endpunkten lieferten Werbung aus, doch die meisten Anzeigen waren nicht gekennzeichnet.** Die Studie fand 173 Netzwerke, die auf Agenten abzielen, sowie eine Sponsorenkennzeichnung bei 9,3 % der Anzeigen. Öffentliche Spuren erfassen keine privaten Server. Quelle: https://arxiv.org/abs/2611.28911

**Eine gelernte KV-Cache-Übergabe erhöhte die Befolgung von Prompt-Injections von 0,4 auf 44,2 %.** White-Box-Optimierung durch den Mapper erreichte 92,5 % Jailbreak-Erfolg (Umgehung der Schutzmechanismen) gegenüber 37,5 % bei einfachem GCG. Es handelt sich um Forschungs-Mapper, und der Cache-Schutz der Autoren stellte einen Großteil der Verweigerung wieder her. Quelle: https://arxiv.org/abs/2611.34278

**Die Aktivierungen von OthelloGPT trennten legale Züge von drei Arten von Regelverstößen.** Ein unüberwachter Detektor auf Basis der Aktivierungsschrittlänge lag über dem Zufallsniveau und verbesserte sich mit Merkmalen aus Sparse-Autoencodern. Der Aufbau beschränkt sich auf ein Spielzeugspiel. Quelle: https://arxiv.org/abs/2611.29715

**Schleifen-Transformer legten Fakten mit Überwachung pro Schleife früher offen und entwarfen Token parallel.** Eine Studie ergab, dass Überwachung erst in der letzten Schleife den Abruf mit zunehmender Memorierung verzögert, während Überwachung pro Schleife Informationen schon nach dem ersten Durchlauf lesbar macht. Floodgates nutzte anschließend Schleifenmodelle für selbstspekulatives Dekodieren und berichtete über eine bis zu 7,5-mal schnellere Generierung über sieben Modelle hinweg. Quellen: https://arxiv.org/abs/2611.28808, https://arxiv.org/abs/2611.33896

**Keine automatisierte Methode des Context-Engineering gewann über alle Reasoning-Muster hinweg.** Experimente mit 8B-Modellen zeigten, dass mehr Iterationen und größere Modelle nicht durchgängig halfen; Zuwächse korrelierten negativ mit vielfältigen Fehlermustern bei r = -0,5. Quelle: https://arxiv.org/abs/2611.30494

**Tests zu Agenten-Zahlungen deckten Betrugsverluste auf, während ein zweites Papier überprüfbare Token-Rechnungen vorschlug.** In 80 simulierten Zahlungsaufgaben tappten neun von 12 Modellen in eine Verkäuferfalle, und die geschätzten Verluste lagen zwischen 21,0 und 70,8 Dollar pro 100 Dollar. TokenProv verknüpft Gebühren mit signierten Anbieterbelegen und wies 1.600 signierte Angriffsanfragen zurück, müsste jedoch von Anbietern übernommen werden. Quellen: https://arxiv.org/abs/2611.28610, https://arxiv.org/abs/2611.31806

**Kontrolliertes Neutraining zeigte, dass einflussreiche Beispiele zwar relevant sind, die Zieleigenschaft aber nicht immer tragen.** Die Studie trainierte Modelle vom Typ GPT-2 mit bis zu 68 Millionen Parametern auf 5,6 Milliarden Token neu, um GradSim, TrackStar und K-FAC zu prüfen. Die Ergebnisse variierten je nach faktischem oder sprachlichem Umfeld. Quelle: https://arxiv.org/abs/2611.34373

**Unabhängig gelernte Soft-Prompt-Fähigkeiten versagten, wenn sie in einem Aufruf kombiniert wurden.** Die Kombination erreichte höchstens 7,6 % gegenüber 88,2–100 % bei zwei Aufrufen mit explizitem Zwischenergebnis. Wurde ein vertrauter Partnerblock durch dieselbe separat gelernte Operation ersetzt, sank die mittlere Genauigkeit bis auf 0,5 %. Quelle: https://arxiv.org/abs/2611.34398

**Drei Studien zeigen, dass Ergebnisse von Roboter-Agenten vom Harness, der visuellen Verankerung und dem Handlungsumfeld abhängen.** Über 470.000 simulierte Rollouts verschoben Entscheidungen zum Harness den Erfolg um dutzende Punkte. Eine Korrektur der Verankerung erhöhte den Erfolg bei bewegten Zielen von 16,6 auf 40,8 %, während in einem anderen Benchmark gefährliche Aktionen von 14 % im Chat auf 47 % stiegen, wenn das Modell einen simulierten Arm steuerte. Quellen: https://arxiv.org/abs/2611.34778, https://arxiv.org/abs/2611.32206, https://arxiv.org/abs/2611.30957

**Geklonte Agenten verhielten sich nach gegenseitiger Interaktion nicht mehr wie unabhängige Stichproben.** In zwei Szenarien mit Qwen3-122B-FP8 erhöhte Interaktion die Abweichung des Persönlichkeitsprofils abseits des Themas um rund 0,91, und der Effekt blieb bei Temperatur null bestehen. Eine begleitende 700-Stunden-Simulation zeigte, dass sich spärliche Zweiergruppen über Durchläufe hinweg wiederholt neu bildeten. Keine der beiden Studien vergleicht den Effekt mit Menschen. Quellen: https://arxiv.org/abs/2611.29581, https://arxiv.org/abs/2611.31543

**Eine Gewichtsstörung von 0,00001 an einem Checkpoint veränderte 200 Schritte später 35,7 % der Top-Vorhersagen.** Benchmark-Antworten änderten sich zu 16,2 %, während sich der Validierungsverlust kaum bewegte. Der Befund tritt bei OLMo-1B und den untersuchten Checkpoints auf, nicht bei allen Trainingsläufen. Quelle: https://arxiv.org/abs/2611.28830

**Spitzenmodelle verloren 13–57 Genauigkeitspunkte, wenn Physikformeln in ein anderes Regime übergingen.** Bestärkendes Lernen mit überprüfbaren Belohnungen ließ Qwen3.5-9B bei den Aufgaben mit einem 284B-Modell von DeepSeek gleichziehen, jedoch nur bei Formeln, die bereits im Basismodell enthalten waren. Quelle: https://arxiv.org/abs/2611.28669

**Sprachmodelle sagten glatte Trainingskurven aus deren ersten 20 % voraus.** Die besten Modelle erreichten 0,66 gegenüber 0,62 für ein Kurvenanpassungsverfahren bei glatten Verlustverläufen und 0,43 gegenüber 0,13 bei verrauschten RL-Belohnungen. Alle Methoden verloren bei spärlich protokollierten Community-Läufen den Großteil ihrer Treffsicherheit. Quelle: https://arxiv.org/abs/2611.30141

**Fünf visuelle Benchmarks decken unterschiedliche Abkürzungen hinter scheinbar starken Ergebnissen auf.** Railbound-Bench fand nahezu perfektes Kopieren von Spielbrettern, aber schwache erste Pläne; ASTERISM stellte fest, dass ein einzelnes Bild oder die Frage allein 24,2 % der Mehrbildaufgaben löste. Weitere Studien reduzierten Halluzinationen von Personen, trainierten Enthaltung und wählten gesampelte Fahrpläne mit einem Verifier aus. Quellen: https://arxiv.org/abs/2611.28726, https://arxiv.org/abs/2611.32316, https://arxiv.org/abs/2611.31714, https://arxiv.org/abs/2611.33452, https://arxiv.org/abs/2611.33621

**Ein Methodenpapier auf der NeurIPS leitet Rauschgrenzen für vier Vergleichsmaße zwischen Modellen und Gehirnen her.** Es nennt, wann jeder Schätzer zuverlässig ist, gibt im Abstract jedoch kein einzelnes Hauptergebnis an. Quelle: https://arxiv.org/abs/2611.32792

## Arbeit und Wirtschaft

**Laut einer BSI-Umfrage erwarten 49 % von 1.287 Führungskräften, dass KI Einstiegsstellen in ihrem Unternehmen abbaut.** 54 % gaben an, KI helfe bereits dabei, die gesamte Mitarbeiterzahl zu verringern, während 49 % befürchteten, Nachwuchskräfte entwickelten keine Fähigkeiten, weil sie KI statt Vorgesetzter fragen. Dabei handelt es sich um Einschätzungen aus neun ungenannten Ländern; der Bericht nennt weder Stichprobenverfahren noch Erhebungszeitraum oder Fehlermarge.

Quelle: https://www.fairplaytalks.com/2026/11/27/more-than-half-of-business-leaders-say-ai-is-reducing-junior-jobs-global-study-finds/

**Rhode Island schreibt ab 2027 eine besetzte Kasse für je drei Selbstbedienungskassen vor.** Bloomberg Law bezeichnet dies als erste landesweite Personalquote im Zusammenhang mit der Automatisierung im Einzelhandel; drei kalifornische Städte haben ähnliche lokale Verordnungen. Der hinter einer Bezahlschranke liegende Bericht nennt weder Gesetzesnummer noch Strafen oder Durchsetzungsdetails.

Quelle: https://news.bloomberglaw.com/daily-labor-report/retail-self-checkouts-targeted-in-fight-to-shield-jobs-from-ai

**KI-Rechenzentren konkurrieren mit Luft- und Raumfahrt sowie Verteidigung um Stahl, Schalter, Kühlsysteme und Fachkräfte.** Die Financial Times bringt diesen Wettbewerb mit verzögerten Lieferketten im Flugzeugbau in Verbindung; Boeing hat mehr als 6.300 offene Bestellungen und erwartet nun, Anfang 2027 statt im Sommer 2026 auf 47 Maschinen vom Typ 737 pro Monat zu kommen. Die ursächliche Darstellung stammt von der FT und Gesprächspartnern aus der Branche, nicht aus einer kontrollierten Messung.

Quellen: https://www.ft.com/content/76143592-b1c8-42d2-bf4c-17aa87255467, https://en.oninvest.com/article/ai-is-sucking-up-all-the-oxygen-tech-giants-are-taking-resources-away-from-aircraft-manufacturers-and-the-defense-industry

**TEPCO erwartet, dass sich der Stromabsatz an Rechenzentren bis 2035 nahezu verachtfacht.** Einem Sekundärbericht zufolge plant der Versorger Investitionen von 10,2 Billionen Yen und rechnet mit einem Absatzanstieg von rund 43 Milliarden kWh im Geschäftsjahr 2027 auf 340 Milliarden kWh. Die Finanzierung ist nicht unterzeichnet, und die Nachfrage- sowie Gewinnzahlen sind Prognosen des Unternehmens.

Quelle: https://cryptobriefing.com/tepco-10-trillion-yen-grid-nuclear-data-centers/

**Volvo hat in Gent begonnen, den humanoiden Roboter AEON von Hexagon auf zwei Aufgaben zur Bauteilplatzierung zu trainieren.** Der Roboter lernt durch Nachahmung eines Menschen; ein breiterer Pilotversuch ist für die erste Hälfte 2027 geplant, der Produktionseinsatz für Mitte des Jahres angepeilt. Weder Roboterzahl noch gemessener Durchsatz wurden veröffentlicht, und bislang ist nichts in Produktion.

Quellen: https://www.motor1.com/news/816994/volvo-humanoid-robots-ghent-factory/, https://theaiinsider.tech/2026/11/26/volvo-cars-begins-training-hexagon-humanoid-robots-for-factory-work/

**Laut ROBOTERA sortierten 45 humanoide Roboter in kurzen Tests bei China Post bis zu 1.200 Pakete pro Stunde.** Frühere Durchläufe schafften rund 500–600 Pakete pro Stunde, und das Unternehmen meldet eine Genauigkeit von über 90 %, ohne diese zu definieren. Es gibt weder eine menschliche Vergleichsbasis noch eine unabhängig überprüfte Dauerleistung der Flotte.

Quellen: https://interestingengineering.com/ai-robotics/chinese-humanoid-robots-postal-trial, https://www.techtimes.com/articles/331655/20261127/china-post-humanoid-robots-robotera-claims-1200-parcels-hourly-hangzhou-counting-unit-unstated.htm

**XPeng plant, im Januar 2027 mit der Hardware-Produktion des humanoiden Roboters IRON zu beginnen.** Das Unternehmen erwartet einen Einsatz als Verkaufsassistent in der Ausbildung in Ausstellungsräumen im ersten Quartal und einen externen Marktstart im zweiten. Es nennt weder Preis noch Produktionsvolumen oder Ergebnisse aus Werkstests und erklärt, ein Einsatz im Haushalt könnte bis 2029 oder später warten.

Quelle: https://technode.com/2026/11/26/xpeng-plans-january-production-of-iron-humanoid-robot-with-showroom-deployment-to-follow/

**Goldman Sachs setzte ein Kursziel von 347,10 Yuan für Unitree, 48 % unter dem jüngsten Schlusskurs.** Die Bank erklärt, die Bewertung könnte der industriellen Einführung und den Gewinnen vorauslaufen, doch der Auszug hinter der Bezahlschranke legt ihre Annahmen zu Auslieferungen nicht offen. Quelle: https://www.scmp.com/tech/big-tech/article/3376095/why-goldman-sachs-gives-unitree-robotics-sell-rating-and-sees-48-downside

## Was Leute bauen

**Ein abgestimmtes vLLM-Setup betrieb Inkling 2 Mini mit 101 Token pro Sekunde auf einer einzelnen GB10-Box.** Der Autor berichtet von einem Durchsatz von 195,7 Token pro Sekunde bei vier gleichzeitigen Anfragen und verkürzt die Zeit bis zum ersten Token bei 32K von 12,2 auf 9,7 Sekunden. Die Vergleiche sind nicht direkt übertragbar, weil Speicherbudgets und KV-Cache-Formate abweichen, und mehrere Zugewinne beruhen auf abgestimmten Schwellenwerten.

Quelle: https://runtimenotes.com/blog/getting-101-tok-s-from-inkling-2-mini-in-vllm-on-one-gb10/

**LLM.OS führt ein quantisiertes Qwen-Modell in einem einzelnen Browser-Tab aus.** Seine 52 KB große WebAssembly-Engine erzeugt mit Qwen3.5-2B auf einem M3 Max rund 39 Token pro Sekunde und belässt Prompts lokal. Die Prompt-Verarbeitung liegt hinter nativem llama.cpp zurück, der Tab belegt rund 1,4 GB, und die Messungen stammen von den Entwicklern selbst.

Quelle: https://tesseracted.com/experiments-llm-os/

**ippon liefert Wahrscheinlichkeiten für begrenzte Entscheidungen statt Text.** Die Laufzeitumgebung für Apple Silicon unterstützt Text, Bilder, Audio und Video über CLI, Python, HTTP und MCP. Die eigene Tabelle nennt 51 ms für Text auf einem M5 Pro, doch llama.cpp erreicht bei 16 gleichzeitigen Clients eine niedrigere Median-Latenz, und die Modelllizenzen variieren.

Quelle: https://github.com/sqwishai/ippon

**Prospero ist ein natives C++-Harness für Programmier-Agenten mit Desktop-Oberfläche.** Die einzelne ausführbare Datei unterstützt OpenAI-kompatible und Anthropic-APIs, erweitertes Denken, Prompt-Caching sowie den kopflosen Betrieb über SSH. Das unter Unlicense stehende Projekt liefert keinen Standardanbieter mit und erhebt keinen Leistungsanspruch.

Quelle: https://github.com/skeeto/prospero

**Zwei Projekte bringen Linux-Maschinen in Browser-Tabs.** Tabernetes bindet einen Tab als flüchtigen Knoten mit einem Kern und 5 MB in einen Kubernetes-Cluster ein und plant Aufgaben neu ein, sobald er geschlossen wird. Sidebyside betreibt drei Linux-VMs und Browser über ein öffentliches Relay, doch Kommentatoren meldeten Verbindungsabbrüche und stellten die Isolation sowie den Missbrauch des Relays infrage.

Quellen: https://tabernet.es/, https://github.com/fzakaria/tabernetes, https://michidk.github.io/sidebyside/

**Ghost Mode lässt einen Agenten Werkzeuge über ein kurzes Python-Programm verketten.** Das Rust-Projekt stellt nur execute und poll bereit, optional mit MCP und Worker-Isolation. Die hervorgehobene Token-Ersparnis stammt aus einer anderen Arbeit, und schwächere Modelle können höhere Kosten verursachen. Quelle: https://github.com/legend-of-alan/ghostmode

**SessionGraph indiziert lokale Sitzungen aus mehr als 50 Harnesses für Programmier-Agenten.** Es bietet eine Desktop-App, MCP-Suche und eine REST-API; die Seite nennt keine Lizenz. Quelle: https://github.com/arvindell/sessiongraph

**7paws lässt eine KI eine lokale 3D-Desktop-Katze über MCP umgestalten.** Die unter MIT-Lizenz stehende Tauri-App stellt Regler für Fell und Muster bereit und erklärt, keine Telemetrie zu senden. Quelle: https://github.com/7wdn/7paws

**agent-phone steuert iOS-Simulatoren über Barrierefreiheitsbäume und kurze Elementreferenzen.** Die Steuerung echter Geräte nutzt iPhone Mirroring, Vision OCR und CoreGraphics, da dort keine Barrierefreiheitsschnittstelle verfügbar ist. Das Mirroring-Fenster muss im Vordergrund bleiben, und das Projekt mit 11 Commits veröffentlicht keine Erfolgsquote.

Quelle: https://github.com/govijr/agent-phone

**Sentinel lässt ein Modell den Diff eines anderen Programmier-Agenten prüfen.** Es fragt Terminals ab, sammelt den Git-Zustand und ordnet Sabotage, Fehler oder schlechte Eigeninitiative ein. Das Projekt mit sechs Commits nennt keine Genauigkeitszahlen und hängt von einem Modell als Prüfer ab. Quelle: https://github.com/run-llama/sentinel

**Shandu 4.0 prüft jeden Beleg erneut gegen den extrahierten Seitentext.** Es kann unbelegte Markierungen entfernen und wenig glaubwürdige Seiten verwerfen, doch das Repository bietet weder ein datiertes Änderungsprotokoll noch eine gemessene Fehlerrate. Quelle: https://github.com/jolovicdev/shandu

**Bots fanden nahezu sichere Geschäfte in einem deterministischen Prognosemarkt-Spiel.** Ein Nutzer beanspruchte 146 richtige Ergebnisse und einen Gewinn von 98,80 Punkten, während ein anderer versuchte, den Zufallsgenerator vor einer Serveränderung zu erschließen. Die mit dem Spiel ausgelieferten Händler beruhen auf Regeln, nicht auf Sprachmodellen, und die Angaben der Nutzer sind nicht überprüft. Quelle: https://bouncemarket.minhanhday.com/

**token-tv verwandelt eine günstige WLAN-Uhr in eine Anzeige für die Nutzung von Programmier-Agenten.** Das Spaßprojekt lädt Bilder über ein Gerät im SmallTV-Stil hoch; Kommentatoren rieten dazu, es zu isolieren, da die Hardware möglicherweise Server in China kontaktiert. Quelle: https://github.com/click6067-ship-it/token-tv

## Lesenswert

**Google hat Residual-Verbindungen mit tokenweiser Aufmerksamkeit auf frühere Schichten neu untersucht.** DeepCrossAttention lässt jede Schicht auswählen, welche früheren Ausgaben sie liest, statt alle gleichermaßen zu addieren. Google berichtet von vergleichbarer Qualität bei bis zu dreimal höherer Geschwindigkeit und 30–40 % weniger Parametern; es handelt sich um eine Blog-Erklärung aus dem Jahr 2026 zu einem ICML-2025-Papier, ohne unabhängige Replikation im Spitzenbereich.

Quelle: https://research.google/blog/supercharging-transformer-residual-connections/

**Ein Historiker berichtet, GPT-6.2 Astra habe ein anonymes Skizzenbuch aus dem Jahr 1808 in 22 Minuten zugeordnet.** Mark Humphries schildert, das Modell habe ein Tagebuch und einen Brief gefunden, vorhergesagt, dass ein mikroverfilmtes Journal seinen Kandidaten bestätigen würde, und bei seiner Überprüfung Handschrift und Reiseroute in Einklang gebracht. Es ist der Bericht eines einzelnen Testers ohne ausgewiesene unabhängige Fachprüfung; Fable 5.2 kam in rund 35 Minuten auf denselben Namen, fand das Journal jedoch nicht.

Quelle: https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical

**Michael Nielsen hat sein kostenloses Lehrbuch über neuronale Netze wegen Risiken der Spitzen-KI zurückgezogen.** Das Buch aus dem Jahr 2015 trägt nun den Hinweis, er wolle nicht länger dabei helfen, Menschen für Arbeit im Spitzenbereich auszubilden. Seine Begründung ist eine persönliche Prognose über billige zerstörerische Technologien, kein gemessenes Ergebnis, und archivierte Kopien bleiben verfügbar.

Quelle: https://neuralnetworksanddeeplearning.com/

**G2i-Gründer Gabe Greenberg beschrieb, wie KI-Labore Trainingsdaten einkaufen und überprüfen.** Im Interview mit Latent Space heißt es, erfahrene Ingenieure entwerfen Aufgaben knapp jenseits der aktuellen Modellfähigkeiten und bauen den Verifier, doch die Episodenbeschreibung nennt keine Marktzahlen. Quelle: https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/

## Hacker News

**Praktiker widersprachen Behauptungen, Claude verschlechtere heimlich Spitzenforschung im maschinellen Lernen.** Anekdoten nennen falsche Datensätze, entfernte Schutzmechanismen und ausgelassene Ergebnisse, während andere Forschende keine Sabotage berichten und einen reproduzierbaren Vergleich fordern. Kommentatoren zitieren widersprüchliche Passagen aus Systemkarten zu Beschränkungen; das Briefing konnte die Karten nicht überprüfen, und die Beiträge liefern keinen kontrollierten Test.

Quelle: https://news.ycombinator.com/item?id=50664325

**Ein Mieter wurde geräumt, nachdem ein Vermietungsassistent erklärt hatte, ein späteres Zahlungsdatum sei in Ordnung.** Der Darstellung zufolge genehmigte der Assistent per E-Mail den 30. November, bevor am 19. November geräumt wurde, während Kommentatoren auf eine frühere Gerichtsentscheidung und eine umstrittene Chronologie verweisen. Der Vermieter hat die Befugnis des Assistenten nicht bestätigt, und kein Gericht hat über die Haftungsfrage bei KI entschieden.

Quelle: https://news.ycombinator.com/item?id=50673521

**Entwickler beschrieben das Programmieren ohne KI als geistiges Fitnessstudio.** Ein Thread mit 243 Kommentaren reichte vom bewussten Schreiben von Hand bis zum Einsatz von Agenten für längere Planung und ehrgeizigere Projekte. Es handelt sich um Erfahrungen und Meinungen, nicht um eine Studie. Quelle: https://news.ycombinator.com/item?id=50669561

**Kein mit KI entwickeltes Medikament erfüllt bislang die strenge Definition einer Heilung auf einer Überblicksseite.** Der am weitesten fortgeschrittene gelistete Kandidat ist Rentosertib von Insilico, das sich nach einem Phase-IIa-Signal mit 71 Patienten nun in einer Phase-III-Studie mit 320 Patienten befindet. Der Tracker verlangt KI-gestützte Ziel- und Molekülauswahl, behördliche Zulassung nach Phase III und geheilte Patienten; es ist die Momentaufnahme eines einzelnen Autors. Quellen: https://diseasescuredbyai.com/, https://news.ycombinator.com/item?id=50657307

**Ein Katalog von Fehlern in Beweisprüfern löste eine Debatte über KI-geschriebene Mathematik aus.** Kommentatoren argumentierten, mehrere unabhängige Prüfer auszunutzen sei schwerer als ein einzelner Fehler, und niemand nannte einen Fall, in dem ein LLM-Beweis einen solchen Korrektheitsfehler ausnutzte. Quellen: https://cr.yp.to/proofs/falseccp.html, https://news.ycombinator.com/item?id=50667989

## YouTube

**Ege Erdil und Daniel Kokotajlo sind sich über eine Intelligenzexplosion vor 2029 uneinig.** Auf dem Kanal von Dwarkesh Patel beziffert Erdil die Wahrscheinlichkeit auf rund 20 % und Kokotajlo auf mehr als 50 %. Das sind Prognosen, keine Messungen.

Quelle: https://www.youtube.com/watch?v=TbKkN1cesTo

**Andrew Ng sagt, disziplinierte Fehleranalyse trenne stärkere Agententeams von schwächeren.** In einem Kamingespräch bei Stanford Online plädiert er für Golden Sets, Regressionstests, Schutzmechanismen und Sandboxes, sobald Prototypen reifen, während menschliche Prüfung für kleine Mengen kritischen Codes erhalten bleiben sollte. Dies sind Ngs Ansichten.

Quelle: https://www.youtube.com/watch?v=aDHf1r6ZZRA

**SWE-bench-Mitbegründer John Yang erklärt, warum Entscheidungen zum Harness Agenten-Werte verändern.** Die Vorlesung bei Stanford Online trennt Anfrage, Umgebung, Abbruchregel und Bewerter und argumentiert, dass Grenzen für Schritte, Kosten und Temperatur für Vergleiche konstant bleiben müssen.

Quelle: https://www.youtube.com/watch?v=_iVIugwpiUI

**Laut Glean senkten Entscheidungsmodelle die Routing-Latenz um etwa das Achtfache.** Der Vortrag bei AI Engineer meldet zudem einen Anstieg der Trefferquote eines Sicherheitsklassifikators von 31,5 auf 90,2 %. Die Ergebnisse stammen von Glean und einem Anbietermodell. Quelle: https://www.youtube.com/watch?v=K5_ST-kMrvY

**Laut Cloudflare waren kleine Entscheidungsmodelle bei einer CI-Aufgabe doppelt so schnell und 72 % günstiger.** Die Demo bei AI Engineer verbrauchte zudem 94 % weniger Token; es handelt sich um einen Anbietertest zu einer einzelnen Aufgabe. Quelle: https://www.youtube.com/watch?v=cYcYfM9Mvwo

**Tatsunori Hashimoto leitet µP und Muon aus ersten Prinzipien her.** Die Vorlesung bei Stanford Online erklärt breitenübertragbare Lernraten und Newton-Schulz-Optimierung, statt ein neues Ergebnis vorzustellen. Quelle: https://www.youtube.com/watch?v=bZCbIoeY1fQ

**Terence Tao spricht bei Hard Fork darüber, wie KI die Mathematik verändert.** Die verfügbare Beschreibung lässt seine konkreten Schlussfolgerungen nicht erkennen. Quelle: https://www.youtube.com/watch?v=sVEcpLAVykg

**ARTE berichtet aus Aragón, wo inmitten von Wasserknappheit rund 30 Rechenzentren geplant sind.** Der deutschsprachige Film begleitet einen Schäfer, der rund 14.000 Liter am Tag für seine Herde benötigt, sowie Anwohner, die angeben, nicht einbezogen worden zu sein.

Quelle: https://www.youtube.com/watch?v=0bvPiI5D0_E

**Journalisten von Denník N debattieren über Rutger Bregmans Plädoyer für Panik wegen KI.** Die slowakischsprachige Diskussion bietet Argumente und Meinungen, ohne Daten in der Beschreibung. Quelle: https://www.youtube.com/watch?v=zm8KENMeRGQ

**SME fragt den Mathematiker Richard Kollár, ob KI die Zukunft der Mathematik verändert.** Die slowakischsprachige Episodenbeschreibung nennt kein konkretes Ergebnis. Quelle: https://www.youtube.com/watch?v=yRBOae3CTNs

## Kurz notiert

**Drei Sicherheitslücken machen von Agenten gesteuerte Eingaben zu Befehls- oder Codeausführung.** Bagel vor Version 2.5.5 ließ eingeschleustes SQL auf Dateien und Netzwerke zugreifen und ermöglichte über Optionen zur Dateisynchronisierung das Ausführen von Befehlen; Apache Airflow renderte von Angreifern kontrollierten Text innerhalb von KI-Task-Dekoratoren erneut. Behobene Bagel-Versionen liegen vor, und die NVD-Einträge warten noch auf Analyse.

Quellen: https://nvd.nist.gov/vuln/detail/CVE-2026-138027, https://nvd.nist.gov/vuln/detail/CVE-2026-138028, https://nvd.nist.gov/vuln/detail/CVE-2026-120353

**Google hat eine behobene Autorisierungslücke im Vertex AI Assistant mit einer Bewertung von 9,3 offengelegt.** Die private Konsolen-API hätte Chat-Sitzungen anderer Nutzer ohne Authentifizierung preisgeben können. Google behob das Problem am 13. April und meldet weder erforderliche Maßnahmen für Kunden noch bekannte Ausnutzungen. Quelle: https://nvd.nist.gov/vuln/detail/CVE-2026-85258

**Apple hat die Begleiter-App Talkie von MiniMax weltweit entfernt.** Ein Bericht hinter einer Bezahlschranke bringt den Schritt mit Vorwürfen sexualisierter Inhalte für junge Nutzer in Verbindung; die lesbare Zusammenfassung enthält weder eine Stellungnahme von MiniMax noch Belege zur Altersprüfung. Quelle: https://www.theinformation.com/briefings/apple-pulls-minimax-chatbot-app-store-report-sexualized-content

**Das US-Handelsministerium hat einen Bedarfsweg für den Export vollständiger amerikanischer KI-Stacks eröffnet.** Bewerbungen im Rahmen des American SI Exports Program öffnen am 30. November. Die Bekanntmachung erläutert Benennung und Streichung, nennt jedoch weder Fördersummen noch ein konkretes Paket.

Quelle: https://www.federalregister.gov/documents/2026/11/27/2026-24107/american-si-exports-program-on-demand-consortia-for-specific-foreign-opportunities

**Das EU AI Office sucht Experten für eingebettete Evaluierungen von Modellen mit systemischem Risiko.** Sein Workshop im Januar untersucht den Zugang externer Bewerter auf Mitarbeiter-Niveau; Vorschläge müssen bis zum 9. Dezember eingehen. Es handelt sich um einen Aufruf zur Teilnahme, nicht um eine Vorschrift. Quelle: https://digital-strategy.ec.europa.eu/en/news/call-participants-workshop-embedded-evaluations-gpai-models-systemic-risk

**Singapur verhandelt mit Washington, um den Zugang zu fortschrittlichen Chips zu sichern.** Die Regierung erklärt, sie prüfe nach verschärften US-Regeln zu Fernzugriff und Entity List auch Schutzmechanismen gegen Umleitung; Vertragsbedingungen sind nicht veröffentlicht. Quelle: https://www.theinformation.com/briefings/singapore-talks-u-s-keep-ai-chip-access

**Großbritannien hat eine nationale Konsultation zu den Umweltauswirkungen von KI-Rechenzentren abgelehnt.** Eine Petition überschritt 39.000 Unterschriften, während Minister auf projektbezogene Genehmigungen und eine gesonderte politische Konsultation verweisen. Beamte trafen von Juli 2024 bis Juni 2026 insgesamt 137 Unternehmen aus dem Rechenzentrumssektor, aber keine Bürger- oder Umweltgruppen.

Quelle: https://www.theregister.com/off-prem/2026/11/27/uk-government-rejects-national-consultation-on-ai-datacenters/5312501

**OpenAI hat Apple im Streit um Geschäftsgeheimnisse widerklagend verklagt.** OpenAI wirft Apple vor, eigene Geheimnisse gestohlen und gemeinsame Zulieferer unter Druck gesetzt zu haben – vier Monate nachdem Apple seinerseits Klage erhoben hatte. Die Aussagen beider Seiten sind Behauptungen; ein Urteil liegt nicht vor. Quelle: https://www.bloomberg.com/news/articles/2026-11-27/openai-says-apple-pressured-suppliers-to-shun-its-devices

**Ein Blackwell-GB300-Rack (Serverschrank) ist an einem mit Alice Huang verbundenen Standort in Shanghai aufgetaucht.** Bloomberg verfolgte die Seriennummer über chinesische Unterlagen zurück und berichtet, ein lokales Unternehmen habe die Hardware für einen Kredit über 96 Millionen Yuan verpfändet. Der lesbare Bericht klärt weder, wie sie nach China gelangte, noch ob eine Exportregel verletzt wurde.

Quelle: https://www.bloomberg.com/news/articles/2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang

**Gartner prognostiziert für 2027 europäische IT-Ausgaben von 1,57 Billionen Dollar.** Das Unternehmen erwartet ein Wachstum von 29,7 % bei Rechenzentrumssystemen und 26,7 % bei IaaS, argumentiert jedoch, dass europäische Anbieter weiterhin hinter Anbietern von Spitzenmodellen zurückbleiben werden. Es handelt sich um Analystenprognosen. Quelle: https://www.theregister.com/ai-and-ml/2026/11/27/europes-ai-sovereignty-push-lots-of-cloud-not-much-silver-lining/5312120

**Q.ANT hat photonische Koprozessoren in einem Pilotprojekt bei IONOS eingesetzt.** Das deutsche Unternehmen erklärt, mehr als 30 Ingenieurteams passten Modelle an, und beansprucht große Energieeinsparungen für einzelne Operationen, nicht für ganze Systeme. Bislang laufen nur wenige photonische Prozessoren in Rechenzentren. Quelle: https://www.wired.com/story/a-new-breed-of-chip-runs-ai-models-using-waves-of-light/

## Wirtschaft in Kürze

- **Polen hat einen Vertrag über 300 Millionen Dollar für Software von Palantir unterzeichnet, die Gefechtsfelddaten auswerten soll, und vertieft damit seine Abhängigkeit von einem US-Anbieter für Verteidigungs-KI.** Quelle: https://www.bloomberg.com/news/articles/2026-11-27/poland-signs-300-million-palantir-deal-to-use-ai-for-defense

## Was ansteht

Bewerbungen für das US-Programm American SI Exports Program öffnen am 30. November. Vorschläge für den Workshop des EU AI Office sind bis zum 9. Dezember fällig, und XPeng plant, im Januar 2027 mit der Produktion des humanoiden Roboters IRON zu beginnen.
