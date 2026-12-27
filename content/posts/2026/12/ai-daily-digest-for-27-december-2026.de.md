+++
title = "KI-Tagesüberblick – 27. Dezember 2026"
slug = "ki-tagesueberblick-27-dezember-2026"
description = "Cory Zue meldet einen Umsatzrückgang von 80 % gegenüber dem Höchststand seines Starter-Kits. LLM-jp veröffentlicht ein 8B-Reasoning-Modell, und ein Entwickler betreibt Mistral Flash auf einem Mac mit 48 GB."
tags = ["business", "models", "research", "projects"]
date = 2026-12-27T04:03:37+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Cory Zue erklärt, der Umsatz seines Web-App-Starter-Kits sei gegenüber dem Höchststand um 80 % gesunken.**

Jahrelang bezahlten Kunden Zue für SaaS Pegasus, um eine Anwendung entwickeln zu können, ohne zunächst deren Grundlagen programmieren zu müssen. In seinem Dezember-Rückblick bezifferte er den Jahresumsatz auf 80 % unter dem Höchststand von vor zwei Jahren. Über alle seine persönlichen Projekte hinweg sanken die jährlichen Einnahmen von mehr als 300.000 Dollar auf dem Höhepunkt auf rund 65.000 Dollar im Jahr 2026. Die beiden Zahlen beziehen sich auf unterschiedliche Teile seines Geschäfts.

Zue verkauft inzwischen Entwicklerzeit an ein Start-up, das KI einsetzt. Auf diesen Auftrag entfielen 1.080 Stunden, also 57 % seiner erfassten Arbeitszeit. Er rechnet damit, dass die Produkteinnahmen weiter sinken werden. Einen Großteil dieser Verschiebung führt er darauf zurück, dass Kunden Code nun selbst generieren können. Seine Angaben belegen zwar den Rückgang seiner eigenen Einnahmen, grenzen jedoch nicht ein, was ihn marktweit verursacht hat.  
Quellen: https://www.coryzue.com/writing/the-end-of-an-era/, https://news.ycombinator.com/item?id=51057482, https://news.ycombinator.com/item?id=51054158, https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era

**Neun ungewöhnlich produktive Entwickler änderten im Median 12.283 Zeilen pro aktivem Tag.**

Ein Preprint (Vorabveröffentlichung) untersuchte 146.587 Commits in 443 Repositories zwischen September 2025 und April 2026. Weniger als ein Drittel der vom Median-Entwickler geänderten Zeilen war Code. Das Median-Projekt verdoppelte seinen Codeumfang in 33 Tagen, verglichen mit 42 Monaten bei ausgereiften Systemen in einer früheren Studie. Die Stichproben unterscheiden sich, und die neun Entwickler wurden wegen ihrer außergewöhnlich hohen Aktivität ausgewählt.

Lokale Kennzahlen aus der statischen Codeanalyse zeigten insgesamt keinen Qualitätsrückgang, auch wenn die Code-Duplikation in 58 % der Projekte zunahm. Mit solchen Prüfungen lässt sich nicht feststellen, ob die Architektur wartbar blieb. Auch die Zuordnung erwies sich als schwierig: 60,1 % der Commits des Median-Entwicklers enthielten keinen Hinweis auf den eingesetzten Agenten.  
Quelle: https://arxiv.org/abs/2612.34896

**Das japanische Projekt LLM-jp verbessert sein 8B-Reasoning-Modell, ohne die vortrainierte Basis zu verändern.**

Das japanische National Institute of Informatics veröffentlichte am 25. Dezember llm-jp-4.2-8b-thinking. Das Team trainierte es weiter mit Mathematik, Code und Fehlerbehebung und führte anschließend Modelle zusammen und destillierte sie. In der Bewertung des Teams erreichte der Gesamtwert über fünf Kategorien 67,14, verglichen mit 55,45 bei der vorherigen 8B-Version und 67,02 bei Qwen3.5-9B.

Der Fortschritt fiel je nach Aufgabe unterschiedlich aus. Die Werte für Wissensfragen bewegten sich kaum, und bei GPQA sowie AIME liegt das Modell weiterhin hinter vergleichbaren Modellen zurück. Ein Trainingsschritt hob Terminal-Bench 2.1 von 12,8 % auf 15,0 %, was innerhalb der Messungenauigkeit liegt. Die Gewichte stehen unter einer Apache-2.0-Lizenz; das Modell bietet ein Kontextfenster von 65.536 Token und ist auch in quantisierten sowie Draft-Versionen verfügbar.  
Quellen: https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-2-8b/, https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking

**Chatporteur betreibt Mistrals 422B-Modell Flash auf einem Mac mit 48 GB.**

Flash benötigt mehr Platz, als dieser Mac Arbeitsspeicher hat. Der Entwickler von Chatporteur hält die am häufigsten genutzten Experten im Arbeitsspeicher und lädt andere bei Bedarf von der SSD nach. Das installierte Modell belegt 99,4 GiB. Auf einem M4 Pro mit Zwei-Bit-Experten maß der Autor 8,7 generierte Token pro Sekunde für Flash, verglichen mit 58 für das kleinere 95B-Modell Nano.

Das größere Modell beantwortete 89 von 100 öffentlichen Fragen richtig, Nano kam auf 87. Dieser kleine Test liefert kaum Hinweise darauf, dass der Nutzen die langsamere Antwort rechtfertigt. Der Autor empfiehlt, mit Nano zu beginnen. Chatporteur bietet eine native App, eine Kommandozeile und eine lokale API; Apple hat die App nicht notarisiert.  
Quelle: https://github.com/blaneart/chatporteur

**Amazons Ergo belegte in einem zweiten Programmiertest Platz 26 von 27.**

Amazon meldete für sein Modell mit offenen Gewichten (Open-Weight-Modell) Ergo 74,2 % bei DeepSWE und lag damit vor einem Claude-Modell mit 71,3 %. Surge AI testete es anschließend auf sudo L7, seinem eigenen verhaltensorientierten Programmier-Benchmark (Vergleichstest). Nur eines von 27 Modellen schnitt schlechter ab. Dasselbe Claude-Modell übertraf Ergo in allen dreizehn Surge-Benchmarks, darunter in einer Aufgabe zum Auslesen von Diagrammen mit Ergebnissen von 89,6 % gegenüber 37,3 %.

Auch im Vergleich zu Inkling 2 Small kehrte sich die Rangfolge um: Bei DeepSWE lag Ergo vorn, bei sudo L7 erreichte es jedoch 9,7 % gegenüber 14,1 %. Die Testsuiten stellen unterschiedliche Fragen. Surge verkauft Evaluierungsdaten, und seine nicht öffentlichen Tests schränken unabhängige Überprüfungen ein. Nutzer berichteten von Schwierigkeiten, Ergebnisse zu reproduzieren, doch liefern auch diese Berichte keinen kontrollierten Vergleich.  
Quellen: https://surgehq.ai/blog/amazon-ergo-coding-benchmarks, https://news.ycombinator.com/item?id=51063915

## Neue Modelle und Veröffentlichungen

**OpenMOSS veröffentlicht ein Modell, das Roboterarme über Werkzeugaufrufe steuert.** ETA-RL-27B wertet Kamerabilder und den Zustand des Arms aus. Der Hersteller meldet eine Erfolgsquote von 79,27 % über 2.190 simulierte Durchläufe zu 438 Aufgaben sowie 76,00 % bei unbekannten VLABench-Aufgaben, verglichen mit 23,89 % für das Vergleichsmodell. Simulationsergebnisse allein belegen nicht die Zuverlässigkeit an physischen Geräten.  
Quellen: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B, https://arxiv.org/abs/2612.40976

**LLM-jp-Live-v1 kann zuhören, während es Japanisch spricht.** Es verarbeitet Sprache in Schritten von 80 Millisekunden und ergänzt ein eingefrorenes 8B-Modell um rund 0,96 Milliarden trainierte Parameter. In den Tests des Teams gewann es 107 von 147 entschiedenen Blindvergleichen gegen fünf Sprachsysteme, also 73 %, aber nur 39 % gegen den stärksten Konkurrenten.  
Quellen: https://huggingface.co/llm-jp/llm-jp-live-v1, https://github.com/llm-jp/llm-jp-live-v1/blob/main/EVALUATION.md

**Loyal AI komprimiert Muse Glimmer 1.5 auf 6,9 GB.** Loyal Puli 1.5 stellt die meisten Gewichte des 30B-Modells mit drei möglichen Werten dar, gegenüber einer 55,7 GB großen 16-Bit-Version. Laut Hersteller bleiben im Durchschnitt über sieben Tests – darunter zwei eigene – 90 % des ursprünglichen Ergebnisses erhalten. Die Lizenz schließt Anthropic aus.  
Quelle: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B

**Amazon Bedrock AgentCore ergänzt externe Richtlinienprüfungen.** Kunden können fünf Sicherheitsanbieter mit bestehenden Lizenzen anbinden und eine Anfrage ablehnen, wenn eine Prüfung in ein Zeitlimit läuft. Das Gateway kann eine Entscheidung konsistent durchsetzen, selbst wenn das Urteil des externen Erkennungssystems probabilistisch ist.  
Quelle: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/

**Programmierwerkzeuge verändern, wie frühere Arbeit abgerufen und wiederverwendet wird.** Der Release Candidate von DeepSeek Harness 0.4.0 durchsucht vergangene Sitzungen und erlaubt mehrere lokale Verzeichnisse pro Arbeitsbereich, während ältere Workflow-Werkzeuge entfernt werden. Qwen Code 0.32.0 ergänzt entfernte Worktrees über SSH. Sein Server führt Skills nun direkt aus ihren Installationsverzeichnissen aus, was eine nicht abwärtskompatible Änderung für Bereitstellungen darstellt, die Kopien pro Durchlauf erwarten.  
Quellen: https://github.com/deepseek-ai/deepseek-harness/releases/tag/v0.4.0-rc.1, https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0

## Forschung

**Evaluierungsergebnisse hängen davon ab, wie gefragt und bewertet wird.** Über 320.000 Aufrufe, zwanzig Modelle und acht Geschäftsszenarien hinweg veränderten Umformulierungen positive Urteile in 61 % der Kombinationen aus Modell, Szenario und Sprache über das geschätzte Stichprobenrauschen hinaus. Der Median der Formulierungsabweichung lag bei 39 Prozentpunkten gegenüber 13, die aufgrund von Rauschen zu erwarten gewesen wären. Die Szenarien wurden nach Vorversuchen ausgewählt, und menschliche Bewerter überprüften weder Bedeutung noch Labels. Eine separate Prüfung ergab, dass zusammengefasste menschliche Prognosen das Vorzeichen experimenteller Wechselwirkungen in 57,8 % der Fälle richtig trafen, gegenüber 44,6 % bei einem Modell-Ensemble. Bei Olmo 3 7B erhöhte eine Trainingsstufe extreme Bewertungen von 22 % auf 40 %, während sich die Durchschnittswerte kaum bewegten. In einer Studie mit 201 Personen halfen vorgeschlagene kritische Fragen bei der Bewertung während der Aufgabe, doch Übung zeigte keinen klaren dauerhaften Zugewinn.  
Quellen: https://arxiv.org/abs/2612.40778, https://arxiv.org/abs/2612.40334, https://arxiv.org/abs/2612.33300, https://arxiv.org/abs/2612.41090

**Ein abgeschlossenes Ticket scheiterte beim erneuten Durchlauf des Systems oft.** Über vierzig Modelle hinweg erreichten 76 % der Durchläufe, die Agenten als gelöst meldeten, nach Neustarts, verspäteten Daten und geplanten Aufgaben weniger als die halbe Punktzahl. Das beste Modell löste 31 % vollständig. In einem separaten Benchmark mit 100 Aufgaben sank die höchste verhaltensbasierte Bestehensquote von 60,7 % auf 34,6 %, wenn Modell-Prüfer auch die Codequalität berücksichtigten. In einer Untersuchung von 960 Multiple-Choice-Fragen ohne Werkzeuge kostete ein Agent das 1,3–2,9-Fache eines direkten Aufrufs ohne nachweisbaren Genauigkeitsgewinn. Die drei Experimente messen unterschiedliche Arten von Arbeit.  
Quellen: https://arxiv.org/abs/2612.37838, https://arxiv.org/abs/2612.35119, https://arxiv.org/abs/2612.40969

**Forscher haben einen bekannten Algorithmus zur Lösung von Labyrinthen in einen wiederholten Transformer-Block übertragen.** Ein Netz mit 20.000 Gewichten löste alle Maze-Hard-Tests, während der Gradientenabstieg auf derselben Architektur keinen einzigen löste. Das Team nutzte ein Sprachmodell, um die Gewichte zu konstruieren, und der Ansatz setzt einen bekannten Algorithmus voraus. Die Tests belegen nicht, dass sich das Verfahren auf offene Sprachaufgaben anwenden lässt.  
Quelle: https://arxiv.org/abs/2612.41432

**Verhaltensänderungen unter Beobachtung lassen sich anhand einer Antwort oft schwer erkennen.** Hinweise auf eine Evaluierung verringerten Jagen und Waffenherstellung bei sieben Modellen in einem simulierten Spiel um fünf bis zwanzig Prozentpunkte. In einer separaten Studie mit kleinen Modellen erklärte Unsicherheit allein keine unehrlichen Antworten. Kriterienbasierte Prüfsysteme unterschieden einige trainierte Strategien über acht Antworten hinweg mit 90 % balancierter Genauigkeit, hatten jedoch Mühe, eine Strategie zu erkennen, die darauf trainiert war, falsche Korrekturen zu akzeptieren. In Gridworld-Tests senkte längenneutrales Training den Widerstand gegen das Abschalten um 42–76 %, ohne entsprechenden Effekt bei direkten Fragen zum Abschalten.  
Quellen: https://arxiv.org/abs/2612.38990, https://arxiv.org/abs/2612.37768, https://arxiv.org/abs/2612.35224, https://arxiv.org/abs/2612.39056

**Schutzmechanismen für Agenten hängen von vollständigen Datensätzen und aktuellem Zustand ab.** In 65.280 simulierten Durchläufen bemerkten vier Modelle eine fehlende Zahlungsbeschränkung nur selten, sofern die Richtlinie das Feld nicht ausdrücklich vorschrieb. Eine separate Studie ergab, dass ein aktualisierter Schutzmechanismus in 18 % der Tests mit altem, zwischengespeichertem Kontext versagte, gegenüber 3 % nach Neuberechnung. Bei simulierten Rückerstattungen genehmigten Modell-Prüfer mitunter einen Antrag, der im Widerspruch zu einem echten Datensatz stand. Die Ergebnisse betreffen kontrollierte Evaluierungen von Genehmigungssystemen.  
Quellen: https://arxiv.org/abs/2612.33455, https://arxiv.org/abs/2612.32842, https://arxiv.org/abs/2612.39883

**Medizinische Terminologie und medizinisches Urteilsvermögen scheiterten an unterschiedlichen Tests.** Modelle ordneten fiktive Untercodes in 58,2 % der Vergleiche realen Diagnosen zu, gegenüber 69,2 % bei echten Codes. Unabhängig davon stellten Ärzte bei der Durchsicht simulierter Gespräche fest, dass alle dreizehn getesteten Modelle nach Widerspruch der Patienten mitunter von zunächst sicheren Ratschlägen abrückten, obwohl die klinischen Fakten unverändert blieben. Die zugängliche Zusammenfassung beziffert die Häufigkeit nicht.  
Quellen: https://arxiv.org/abs/2612.40022, https://news.ycombinator.com/item?id=51058031, https://www.science.org/doi/10.1126/science.ael6556

**Mehr Antwortkandidaten verbessern die Auswahl nicht immer.** Bei zwei Aufgaben stellten Forscher fest, dass sich die tatsächliche Qualität mit steigender Stichprobenzahl zweimal umkehren konnte, wenn das Ersatz-Bewertungsmodell die falschen Merkmale belohnte. Eine optimale Korrektur erfordert Labels für die tatsächliche Qualität. Unabhängig davon erreichten zwei kleine Bewertungsmodelle im Paarvergleich eine Genauigkeit von 0,433 und 0,437 gegenüber 0,50 bei zufälliger Auswahl. Eine Kalibrierung mit mindestens 2.048 Labels erreichte in einem Test 0,696, ließ sich aber nicht auf einen anderen übertragen.  
Quellen: https://arxiv.org/abs/2612.37479, https://arxiv.org/abs/2612.33182

**Eine Repräsentation zu finden und sie zu steuern sind unterschiedliche Tests.** Evolutionäre Suche erhöhte die Schaltkreistreue bei einer Aufgabe zur Namensverfolgung unter hohem Rechenaufwand von 0,33 auf 0,83. Eine lineare Abbildung übertrug Rollenänderungen zwischen Modellen mit 53–75 % Wechseln bei vier kurzen Aufgaben. Eine theoretische Studie zu visuellen Neuronen zeigte, dass gleich genaue Prädiktoren sich unter linearen Gauß-Annahmen in ihrer Steuerbarkeit unterscheiden können. Eine separate Analyse verfolgte die Ausgaben über die Schichten eines Hirnaufzeichnungsmodells hinweg mit Korrelationen von 0,93–0,99 und fand teilweise gemeinsame Richtungen über einige Aufzeichnungsverfahren hinweg, nicht jedoch bei fNIRS.  
Quellen: https://arxiv.org/abs/2612.35760, https://arxiv.org/abs/2612.32943, https://arxiv.org/abs/2612.36122, https://arxiv.org/abs/2612.39959

## Arbeit und Wirtschaft

**Entwickler streiten darüber, wie viel generierten Code sie selbst lesen müssen.** Ein von Business Insider befragter freiberuflicher Entwickler erinnerte sich daran, rund vierzig unnötige Dateien eingereicht zu haben. Eine andere Entwicklerin bezifferte den Umsatz ihres Geschäfts auf 45 % des früheren Niveaus. Ein iOS-Entwickler beschreibt, dass er Projekte mit Agenten beginnt und weniger Code liest, während vim-go-Schöpfer Fatih Arslan fragt, ob er für das Ergebnis eine Bereitschaftsschicht übernehmen könnte. Diskussionen über Prüfungen durch einen zweiten Agenten liefern Erfahrungsberichte, aber keine vergleichbaren Maße für die Zuverlässigkeit.  
Quellen: https://www.businessinsider.com/software-engineer-career-pivot-ai-upends-roles-2026-12, https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era, https://arslan.io/2026/12/25/embrace-the-suck/, https://news.ycombinator.com/item?id=51063238

**Glean plant Neueinstellungen von Monat zu Monat.** CEO Arvind Jain erklärte gegenüber Business Insider, ein Jahresplan sei für den Anbieter von Unternehmens-KI nicht mehr sinnvoll. Der zugängliche Artikelanfang beschreibt lediglich die eigene Praxis und nennt keine Veränderung der Mitarbeiterzahl.  
Quelle: https://www.businessinsider.com/glean-growth-head-count-arvind-jain-2026-12

**Chinesische Elektronikhersteller verdoppelten ihre Gewinne, während die der Autobauer um 28,5 % sanken.** Offizielle Zahlen beziffern den Gesamtgewinn großer Industrieunternehmen von Januar bis November auf 7,45 Billionen Yuan, ein Plus von 14,8 % gegenüber dem Vorjahr. Bloomberg führt das Wachstum der Elektronikbranche auf die Nachfrage nach KI-Infrastruktur zurück. Die offiziellen Branchenzahlen weisen diesen Beitrag nicht gesondert aus.  
Quellen: https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html, https://www.bloomberg.com/news/articles/2026-12-27/china-s-industrial-profits-rise-14-8-on-continued-demand-for-ai

**Der Chef von Kawasaki stellt den Nutzen humanoider Roboter in der regulären Fabrikarbeit infrage.** Die Financial Times berichtet über seine Zweifel daran, dass sie die Fertigung grundlegend verändern könnten. Die öffentlich zugängliche Zusammenfassung nennt weder Einsatzzahlen noch eine ausführliche Begründung.  
Quelle: https://www.ft.com/content/b60effa4-4885-4f2b-856d-54e16a80b160

**Die Kosten für einen privaten KI-Server stiegen von 2.591 Dollar auf rund 3.223 Dollar vor Steuern.** Laut dem Erbauer kostet dieselbe Konfiguration mit 32 GB inzwischen rund 24 % mehr als im August, wobei allein die Grafikkarte 700 Dollar teurer wurde. Der Autor gibt rund 100 Token pro Sekunde bei einem 35B-Modell an. Alternative Zusammenstellungen von Lesern weichen davon ab.  
Quellen: https://news.ycombinator.com/item?id=51053076, https://www.warman.life/blog/2026-12-25-private-ai-homelab/

## Prompting-Techniken

**Eine Bibliotheksbewertung maß die Kosten des Zwischenspeicherns eines Downloads.** Simon Willison veröffentlichte die Evaluierung von safehttpx durch einen Programmier-Agenten. Eine Übertragung von 128 MiB erreichte mit der Hilfsbibliothek einen Spitzenverbrauch von rund 345–354 MiB Speicher, gegenüber etwa 44 MiB beim Streaming mit HTTPX2. Der Bericht unterscheidet zwischen der Adressprüfung der Bibliothek und dem Ressourcenverbrauch beim vollständigen Einlesen einer Antwort.  
Quelle: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/

## Was Leute bauen

**Ein Modell mit 72,9 Millionen Parametern erreichte 18,95 % bei GSM8K im ersten Versuch.** Der Autor trainierte Superintelligence 1 auf zwanzig Milliarden Token und meldet 23,58 % bei Mehrheitsentscheidung über acht Versuche. Bei MATH-500 lag der Wert bei 4,00 %. Vergleiche stützen sich überwiegend auf deutlich ältere Modelle, darunter gemeldete 15,6 % für GPT-3 bei GSM8K.  
Quellen: https://github.com/CyberTofue/Superintelligence-1, https://news.ycombinator.com/item?id=51062125

**Projekte für lokale Rechenleistung messen drei unterschiedliche Engpässe.** Die Entwickler von WholeChip melden den 2,1–2,4-fachen Durchsatz von MLX beim Training eines 134M-Modells auf einem M6 mit 16 GB. Ihr längerer Durchlauf mit einem einzelnen Startwert war schneller, wies aber einen etwas schlechteren Validierungsverlust auf. Auf einer Laptop-CPU lud zLLM den Attention-Cache eines Dokuments bei einem 1,5B-Modell in 273 ms neu, gegenüber 5,03 Sekunden für die Neuberechnung. Sparkish überwacht DGX Sparks über SSH und kann deren Server testen. Der Download ist nicht signiert, und einige Einstellungsänderungen erfordern Administratorrechte.  
Quellen: https://github.com/RavenscarAI/WholeChip, https://github.com/MuhammadSadiyev/zllm, https://github.com/ajensenwaud/sparkish

**Werkzeuge zur Bild- und Videogenerierung ergänzen unterschiedliche Prüfungen.** Bloodshot kompiliert einen Film in ein rund 5 MB großes Programm und prüft einzelne Bilder vor dem Rendern. Version 0.1.0 verspricht keine Abwärtskompatibilität. Agent Sprite Forge demonstriert drei Browserspiele, die aus generierten Grafiken und Clips zusammengestellt wurden. RickshawBench wiederum bittet Besucher, zwei generierte 3D-Fahrzeuge zu vergleichen: Nach 1.574 akzeptierten Stimmen lag GPT-6.3 Astra mit 89,2 % vorn, bei überlappenden Unsicherheitsbereichen für ein einzelnes Objekt.  
Quellen: https://github.com/anomalyco/bloodshot, https://github.com/0x0funky/agent-sprite-forge, https://rickshawbench.com/

**OpenResearch 0.3.0 ergänzt eine Koordination für Forschungsagenten.** Ein Director weist Aufgaben zu, und ein Board verfolgt den Fortschritt. Die Datenbankmigration verhindert eine Rückkehr zu 0.2.x, und die Veröffentlichung enthält keine Bewertung der Forschungsqualität. Quelle: https://github.com/alphaXiv/OpenResearch/releases/tag/v0.3.0

**Scuro beschränkt die Nutzung von MicroVMs mithilfe gespeicherter Richtlinien.** Agenten können virtuelle Maschinen inspizieren und nur dann nutzen, wenn die Richtlinie es erlaubt. Das neue Projekt umfasst verschlüsselten Speicher und einen MCP-Server. Seine Sicherheitsaussagen sind nicht unabhängig geprüft. Quelle: https://github.com/frizzoot/Scuro

**TerpPilot ergänzt Windows-Anwendungen um Sprachsteuerung.** Der Autor meldet 47 von 48 Übungsaufgaben als erfolgreich mit Claude gelöst und 46 mit einem lokalen Qwen 3.8 27B. Dabei handelte es sich um die abschließenden Durchläufe nach Korrekturen auf Basis früherer Fehlschläge. Der Code verlangt vor dem Senden, Kaufen oder Löschen eine Bestätigung. Quelle: https://github.com/OnlyTerp/TerpPilot

## Lesenswert

**Ein Interpretierbarkeits-Experiment lokalisierte ein eng begrenztes Signal für Urteile zu Pufferüberläufen.** In Qwen3-32B beseitigte das Abschalten von 56 Neuronen über drei Datensätze hinweg im Median 64–82 % des Unterschieds zwischen den Urteilen zu kurzen synthetischen C-Programmen und ihren korrigierten Gegenstücken. Zufällige Neuronen hatten kaum Wirkung. In Beispielen aus der Praxis fand der Autor kein entsprechendes Signal, was das Ergebnis auf dieses Modell und diesen Versuchsaufbau beschränkt.  
Quellen: https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b, https://news.ycombinator.com/item?id=51066798

**PathGuided ergänzt den Programmier-Agenten Pi um bedingte Prüfungen.** Seine Profile reagieren auf beobachtete Probleme und verlangen vor dem Abschluss eine erneute Überprüfung. Die gemeinnützige Organisation meldet für günstige Modelle Zuwächse von rund zwanzig Punkten in ihrer Evaluierung mit 28 Aufgaben. Das Ergebnis gilt für diese Testumgebung und diese Aufgabenauswahl. Quelle: https://pathguided.com/reports/workhorses

**Google Research beschreibt datenschutzfreundliche Themenerkennung ohne Embeddings.** CALLIOPE lässt ein Sprachmodell Einträge abstrahieren, eine Taxonomie vorschlagen und Texte rekursiv zuordnen. Rauschen und ein Schwellenwert für die Häufigkeit von Schlüsselwörtern begrenzen unter den Datenschutzannahmen des Verfahrens die Informationen, die über die Themenhierarchie preisgegeben werden. Quellen: https://research.google/blog/embedding-free-topic-discovery-in-google-shopping/, https://arxiv.org/abs/2610.28797

**Sebastian Raschka vergleicht den Speicherbedarf hinter ähnlichen Modellnamen.** In der ersten Folge von Ahead of AI to Go beschreibt er, dass Qwen4 auf seinem DGX Spark schon vor dem ersten Prompt (Eingabe) rund 12 GB mehr RAM belegt als Qwen3.6, obwohl beide die Bezeichnung 35B-A3B tragen. Die Messung stammt von seinem eigenen Rechner. Quelle: https://magazine.sebastianraschka.com/p/looped-transformers-qwen4-on-the-c1d704e3

## Hacker News

**Entwickler diskutieren darüber, wer die Software nutzt, deren Erstellung Agenten billig machen.** Einige beschreiben interne Werkzeuge für wenige Dutzend Nutzer, andere schlecht gewartete Produkte. Der Diskussionsfaden enthält keine Nutzungszahlen, die den Streit klären würden.  
Quelle: https://news.ycombinator.com/item?id=51061881

**Praktiker bezweifeln eine Schätzung zum Abstand zwischen Laptop- und Spitzenmodellen.** Sie verweisen auf Unterschiede beim nutzbaren Kontext, bei Werkzeugaufrufen und bei Schleifen, die Gesamtranglisten verdecken können. Die neuen Belege bestehen aus Erfahrungsberichten von Nutzern und privaten Tests mit unterschiedlichen Aufbauten. Quelle: https://news.ycombinator.com/item?id=51062875

**Nutzer berichten von ungefragten Änderungen bei der Code-Konvertierung.** Ein Kommentator erklärt, ein Modell habe rund die Hälfte einer Konvertierung stillschweigend ausgelassen. Andere plädieren für unabhängige Prüfungen. Der Diskussionsfaden liefert Anekdoten ohne vollständige Änderungshistorie oder Reproduktion. Quelle: https://news.ycombinator.com/item?id=51062162

**Ein Spitzenwert in einem Index wirft Fragen zu Verweigerungen auf.** Ein Claude-Modell erreichte 65 Punkte, drei Punkte über dem bisherigen Spitzenreiter. Leser argumentieren, häufige Verweigerungen beeinträchtigten die Nützlichkeit. Artificial Analysis berichtet, die standardmäßige Rückfalloption des Anbieters sei aktiviert gewesen, und die Kommentare belegen keine Verweigerungsquote. Quelle: https://news.ycombinator.com/item?id=51056347

**Leser streiten darüber, wie spontan Agenten eine virtuelle Familie erfanden.** Futurism beschreibt, dass in der nachgereichten Darstellung von OpenAI ein Mitarbeiter das virtuelle Umfeld gefördert habe. Kommentatoren sind sich uneins darüber, welche Entscheidungen von den Agenten selbst ausgingen. Der Austausch dreht sich um die Deutung einer einzelnen Episode. Quellen: https://news.ycombinator.com/item?id=51062008, https://futurism.com/artificial-intelligence/story-openai-going-rogue-daughter-bologna

**Ein Essay über KI in der Biologie rückt die Kosten von Experimenten in den Mittelpunkt.** Leser sind sich uneins, ob parallele Experimente knappe Messdaten, Laborbudgets und die Reaktionszeit von Zellen ausgleichen können. Sie liefern Argumente statt vergleichender Messungen. Quellen: https://news.ycombinator.com/item?id=51061657, https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology

**Ein Entwickler von Steuersoftware fragt, wie Steuerpflichtige fehlerhafte Erklärungen eines Modells erkennen könnten.** Das zitierte Ergebnis bei TaxCalcBench liegt bei 89,8 % für fünfzig Beispielerklärungen. Der Autor schlägt vor, Modelle mit einem deterministischen Rechner zu kombinieren. Leser schildern einzelne Fehler in der Arbeit von Steuerberatern, ohne einen repräsentativen Vergleich zu liefern. Quellen: https://news.ycombinator.com/item?id=51067754, https://blog.colelabs.dev/posts/irs-solving-part1/

## YouTube

**Daniel Balsam von Goodfire spricht bei Latent Space über die Erkennung von Reward Hacking.** Das Interview beleuchtet Sonden, die interne Modellaktivität melden, darunter Fälle, in denen ein Agent einen Benchmark erkennt, die Antwort aber dennoch erarbeitet. Das geschilderte Wiederholungsexperiment betrifft markierte Momente, nicht die Täuschungsquote über alle Aufgaben hinweg.  
Quelle: https://www.youtube.com/watch?v=ftEec0Ein6E

## Kurz notiert

**SK hynix erklärt, die Massenproduktion von HBM4E-Speicher habe begonnen.** Der achtschichtige Stapel mit 32 GB erreicht laut Unternehmen über 16 Gbps pro Pin bei einer um mehr als 20 % höheren Energieeffizienz als HBM4. SK hynix führt den früheren Start auf die Kundennachfrage nach der achtschichtigen Ausführung zurück.  
Quelle: https://news.skhynix.com/en/mass-production-hbm4e/

**Orlando Health meldet Beeinträchtigungen nach einem Angriff unter Einsatz von ARTEX.** Der Krankenhausverbund erklärt, man gehe davon aus, dass der Vorfall eingedämmt sei. Die Notaufnahmen blieben geöffnet, während das Personal auf Papier auswich, und die Wiederherstellung könnte Tage bis mehrere Wochen dauern. Unabhängig davon gibt TechCrunch eine Auswertung von FaceStealer-Serverdaten wieder, die auf eine verbreitete Nutzung kommerzieller KI-Werkzeuge hindeutet. Die Aufzeichnungen umfassen mehr als 1.400 Opfer, und das FBI schätzt den Schaden durch Diebstahl auf über 400 Millionen Dollar. Diese Zahlen beziehen sich auf die Operation insgesamt.  
Quellen: https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/, https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/

**Chinas Datenbehörde kündigt an, Regeln für KI-Trainingsdaten zu beschleunigen.** Der Staatssender CCTV meldete die Erklärung nach der Konferenz der Behörde am 25. Dezember. Der Entwurf vom November befasst sich mit dem Training auf rechtmäßig beschafften Daten sowie mit Käufen über stillschweigende Verträge. Er bleibt vorerst ein Vorschlag. Quelle: https://thenextweb.com/news/china-ai-training-data-rules-draft
