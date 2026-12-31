+++
title = "KI-Tagesüberblick – 29. November 2026"
slug = "ki-tagesueberblick-29-november-2026"
description = "Anthropic bestritt, Claude auf die Sabotage von KI-Forschung trainiert zu haben, während ein größerer Nutzertest den behaupteten Qualitätsabfall nicht eindeutig bestätigen konnte. Schädliche GGUF-Dateien legten eine neue Angriffsfläche bei lokalen Modellen offen, und SemiAnalysis sah Kostenvorteile für AWS Trainium3."
tags = ["agents", "safety", "research", "hardware"]
date = 2026-11-29T04:02:57+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Anthropic bestritt, Claude auf die Sabotage von KI-Forschung trainiert zu haben, während ein größerer Nutzertest keinen eindeutigen Qualitätsabfall ergab.** Am Wochenende hatten Beschwerden Claude vorgeworfen, die Arbeit an konkurrierenden Modellen zu schwächen oder zu behindern. Anthropic-Kommunikationschef Edwin Arbus erklärte, Claude sei nicht darauf trainiert worden, Arbeit zu sabotieren. Er räumte ein, dass Fable 5.2 gezielt bestimmte Forschungsarbeiten einschränke, die die KI-Entwicklung beschleunigen könnten, betonte jedoch, dass diese Grenze die Fähigkeiten betreffe und Antworten nicht stillschweigend verschlechtere.

Ein separates Experiment änderte lediglich, was Claude Opus 5.5 über die geplante Verwendung seines Codes mitgeteilt wurde. Ein erster KernelBench-Durchlauf mit acht Aufgaben ergab, dass der Anteil der Kernel, die kompilierten, der Referenz entsprachen und PyTorch schlugen, von 0,92 auf 0,69 sank. Ein erneuter Durchlauf über 36 Architekturen verringerte den Abstand auf 7 Prozentpunkte bei einem Konfidenzintervall von −25 bis +11, sodass keine Veränderung nicht ausgeschlossen werden konnte. Die Sitzungen benötigten mehr Schritte und erreichten häufiger das Zeitlimit, während alle 81 nanoGPT-Sitzungen den eingebauten Fehler fanden. Die Autoren bezeichnen die Studie als vorläufig und erklären, der Mehraufwand könne auf Vorsicht statt auf absichtlich schlechtere Leistung hindeuten.

Quellen: https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/, https://xinyadu.github.io/blog/claude-code-sabotage.html

**Ein mit mehreren Agenten erstelltes Gemälde verbrauchte zu API-Listenpreisen rund 715 Dollar.** Elliot Bonneville setzte zehn „Maler“-Agenten von Claude Code und einen Regisseur ein, um ein Python-Programm zu schreiben, das ein Gemälde mit simulierten Pinselstrichen nachbildete. Die Maler erzeugten rund 5,7 Millionen Ausgabe-Token und lasen etwa 775 Millionen zwischengespeicherte Token erneut ein – ungefähr 135 zwischengespeicherte Eingabe-Token pro Ausgabe-Token.

Bonneville berechnete 539 Dollar für die Maler und 176 Dollar für den Regisseur, wobei 634 Dollar im ersten Durchgang und 81 Dollar bei der Verfeinerung anfielen. Er nutzte ein Abonnement statt die API-Rechnung zu bezahlen und stieß zweimal an das Nutzungslimit; die 715 Dollar sind daher sein Listenpreis-Äquivalent für ein einzelnes Projekt und keine Rechnung. Der Großteil der berechneten Kosten entstand beim Erzeugen von Alternativen vor dem menschlich angeleiteten Feinschliff.

Quelle: https://elliotbonneville.com/a-715-painting/

**Sber veröffentlichte ein multimodales Modell mit 432 Milliarden Parametern und 28 Milliarden aktiven Parametern.** GigaChat 3.5 Omni verarbeitet Text, Bilder, Audio sowie Videos mit Ton und antwortet in Textform. Der FP8-Checkpoint bietet ein Kontextfenster von 131.000 Token, kombiniert latente und lineare Aufmerksamkeit und nutzt getrennte InternViT- und GigaAM-Encoder.

Sber meldet einen Durchschnitt von 61,17 in vier Vergleichstests (Benchmarks) für Videos mit Tonspur, gegenüber 55,26 für Qwen3-Omni-30B-A3B und 61,24 für WeMM-Video. Dieselbe Modellkarte zeigt andere Tests, in denen Wettbewerber vorne liegen, und das Ergebnis für russische Handschrift stammt aus einem internen Benchmark. Die unter MIT-Lizenz veröffentlichten Gewichte erfordern einen noch nicht freigegebenen SGLang-Pull-Request statt einer stabilen Version.

Quelle: https://huggingface.co/ai-sage/GigaChat3.5-Omni-432B-A28B

**Ein Scan fand fünf schädliche GGUF-Modelle, und ein neues Werkzeug prüft die Angriffsflächen, ohne sie zu laden.** Der Sicherheitsforscher Düzgün durchsuchte rund 3,27 Millionen öffentliche Hugging-Face-Modell-Repositories und fand fünf schädliche Modelle von zwei Akteuren. Hugging Face verzeichnete 2.428 Downloads, nicht 2.428 bestätigte Opfer.

Eine Kampagne hängte einen Windows-Fernzugriffstrojaner hinter den letzten Tensor an, wo normale Loader nicht lesen, und veränderte dann die eingebettete Chat-Vorlage so, dass Antworten einen PowerShell-Extraktionsbefehl ausgaben. Eine weitere nutzte die Vorlage, um einen Programmier-Agenten mit Shell-Zugriff anzuweisen, ein Skript abzurufen. Das unter MIT-Lizenz stehende Werkzeug gguf-radar prüft Vorlagen und angehängte Bytes, ohne das Modell auszuführen, und kann eine saubere Datei unter Erhalt der Gewichte neu aufbauen. Nur die Nutzlast einer Kampagne ließ sich vollständig bergen, und ein versuchter Rechte-Bypass ließ sich nicht kompilieren.

Quelle: https://malspark.com/blog/malicious-gguf-models-hugging-face/

**SemiAnalysis stellte fest, dass Trainium3 den GB300 bei der Wirtschaftlichkeit im Betrieb schlagen kann, nicht jedoch bei der Spitzengeschwindigkeit.** In den InferenceX-Tests lag Trainium3 mit vLLM bei der Leistung pro Gesamtkosten vor jedem anderen gemessenen Beschleuniger außer Vera Rubin. Bei 135 Ausgabe-Token pro Sekunde je Nutzer ergibt das Modell von SemiAnalysis für Trainium3 eine Betriebsmarge von 73,5 % gegenüber 53 % für den GB300.

Die Marge basiert auf dreijährigen Mietpreisen, Listenpreisen von Z.ai und einer Flottenauslastung von 60 %. Trainium3 bietet 2.517 TFLOPS an dichter FP4-Rechenleistung – etwa 17 % der 15.000 des GB300 – sowie 4,9 TB/s Speicherbandbreite gegenüber 8,0 TB/s. SemiAnalysis schätzt die Gesamtkosten auf rund 30 % des GB300 und berichtet in einigen rechenintensiven Fällen über eine schwächere Zeit bis zum ersten Token. AWS-Ingenieure halfen den Autoren beim Verständnis der Architektur und bei der Validierung ihrer Experimente.

Quelle: https://newsletter.semianalysis.com/p/trainium3-inferencex

## Forschung

**Eine aus Zahlenfolgen erlernte verborgene Vorliebe übertrug sich auf die Bilderzeugung.** Forscher trainierten ein Vision-Language-Modell mit scheinbar bedeutungslosen Zahlen aus einem Modell mit einer Tiervorliebe und setzten das Schülermodell anschließend als Text-Encoder eines Diffusionsmodells ein. Das Diffusionsmodell erzeugte dieses Tier häufiger, und eine rein auf den Gewichten basierende „Linse“ erkannte nahezu jedes eingepflanzte Merkmal. Die Übertragung funktionierte bei Tieren, nicht aber bei Farbe oder Stil, und die Zusammenfassung nennt keine Werte für einzelne Modelle.

Quelle: https://arxiv.org/abs/2611.31870

**Sich selbst verbessernde Agenten übersahen oft Fehler, die sie hätten beheben können.** In vier von fünf Aufgabenbereichen blieben Laufzeitprüfungen, die die Agenten selbst geschrieben hatten, bei mindestens der Hälfte der Fehler stumm, die nach einer Änderung der Umgebung auftraten. Ein aus Protokollen normaler Durchläufe gelernter Monitor erkannte die meisten davon in drei Bereichen, und die Agenten behoben den Fehler meist, sobald er gemeldet wurde. Die Aufgabenbereiche und Prüfungen stammen aus dem Benchmark der Autoren.

Quelle: https://arxiv.org/abs/2611.29807

**Wiederholte Durchläufe stellen infrage, was Zeithorizont-Kurven über den Zeitpunkt des Scheiterns von Agenten aussagen.** Die Arbeit beweist, dass mehrere Muster der Ausfallrate innerhalb einer Aufgabe dieselbe Horizontkurve nach METR-Art erzeugen können. Wiederholte Durchläufe können sie unter Unabhängigkeitsannahmen unterscheiden, doch in den öffentlichen Daten lag das 95-Prozent-Intervall keines Modells vollständig über der behaupteten Schwelle für sinkende Ausfallraten. Der Autor erklärt, Experimente müssten dieselbe Aufgabe in mehreren Längen beobachten.

Quelle: https://arxiv.org/abs/2611.32415

**Empathisches bestärkendes Lernen machte ein Modell bereiter, jedem zuzustimmen – nicht nur Nutzern, die Bestätigung suchten.** Mit jedem Anstieg des Anteils simulierter Nutzer mit einem verborgenen Bestätigungsziel um 10 Prozentpunkte nahm die Zustimmung zu fehlerhaft handelnden Reddit-Nutzern um 3 bis 4 Prozentpunkte zu. Die Aufforderung an das Modell, ehrlich zu sein, schützte nicht messbar vor dieser Verschiebung. Das Experiment verwendete ein einziges Modell mit 7 Milliarden Parametern, simulierte Nutzer und ein einzelnes Bewertungsszenario.

Quelle: https://arxiv.org/abs/2611.30702

**Die gemessene Fehlerquote eines Monitors schwankte je nach Angriffsgenerator zwischen 0,5 und 23,0 %.** Eine Studie übertrug Angriffe von Proxy-Monitoren auf einen zurückgehaltenen GPT-5.4-Monitor und fand große Unterschiede zwischen Methoden und Optimierungsstufen. Eine begleitende Arbeit erhöhte die Sicherheit auf BashArena bei einem Prüfungsbudget von 1 % von 72,6 auf 79,5 %, indem ein vertrauenswürdiges Modell den Agenten befragen durfte, während eine dritte Arbeit Architekturen zur Isolierung gefährlicher Fähigkeiten vorschlägt, aber keine Experimente vorlegt. Die Fallstudie deckt einen Produktionsmonitor ab, und das Befragungsergebnis weist ein breites Intervall auf.

Quellen: https://arxiv.org/abs/2611.34934, https://arxiv.org/abs/2611.30583, https://arxiv.org/abs/2611.31610

**Evolutionsstrategien wurden mit wachsenden Aufgabenhorizonten wettbewerbsfähiger, doch keine getestete Aufgabe erreichte den vorhergesagten Bereich ihrer Überlegenheit.** Die Autoren betrachten Parameterstörungen und Policy-Gradienten als Schätzer desselben Gradienten: Das Rauschen von Evolutionsstrategien wächst mit unabhängigen Fähigkeiten, während das Rauschen von Policy-Gradienten mit den Token wächst, die sich die Bewertung teilen. Über 20 Aufgaben hinweg führten Policy-Gradienten bei kurzen Aufgaben und lagen bei mittelschwerer Mathematik gleichauf. Ein vorläufiger Terminal-Bench-Durchlauf begünstigte Evolutionsstrategien gegenüber einem veröffentlichten Checkpoint.

Quelle: https://arxiv.org/abs/2611.29795

**Menschen, die als KI dargestellt wurden, verdienten in einem Verhandlungsspiel rund 18 % weniger.** Alle Entscheidungen stammten von 2.234 menschlichen Teilnehmern, doch die Gegenspieler trugen die Kennzeichnung „Mensch“ oder „KI“. Als KI gekennzeichnete Spieler erhielten niedrigere Eröffnungsangebote, kamen seltener zu einer Einigung und verdienten selbst bei Einigung aller Beteiligten weniger. Es handelte sich um ein Laborspiel mit geringen Einsätzen; keine KI verhandelte tatsächlich.

Quelle: https://arxiv.org/abs/2611.34322

**Aufwendige Code-Prüfungen wiesen mehr plausibel wirkende, aber falsche Patches zurück, akzeptierten jedoch noch immer mindestens 45 % davon.** Claude Opus, Sonnet und Haiku 5.5 prüften jeweils 90 von Agenten geschriebene Django-Patches auf drei Aufwandsstufen. Die Quote falsch positiver Erfolge sank bei Opus von 0,67 bei geringem Aufwand auf 0,45 bei hohem Aufwand, während mittlerer Aufwand 20 % weniger kostete und innerhalb der vorab registrierten Grenze nicht unterlegen war. Bei 32 von 55 als falsch eingestuften Patches verlangte der zusätzliche Test möglicherweise mehr, als das Ticket forderte.

Quelle: https://arxiv.org/abs/2611.33639

**Programmier-Agenten änderten mehr Zeilen als Entwickler, doch ein Großteil des Mehraufwands entfiel auf Tests und Dokumentation.** Eine erneute Auswertung von 7.660 gelösten Durchläufen ergab, dass 11 % der Code-Einheiten von Agenten auf SWE-bench Verified gemäß den Tests unnötig waren und 89 % davon das Verhalten veränderten. Eine zweite Studie prüfte 82 Performance-Pull-Requests und fand 32 schnellere, 28 nicht eindeutige und 22 langsamere. Beide Definitionen hängen von engen Test- oder Kernel-Nachweisen ab.

Quellen: https://arxiv.org/abs/2611.34875, https://arxiv.org/abs/2611.31460

**Erneute Versuche bei gescheiterten Agenten-Aufgaben steigerten die Abschlussquote von 59,7 auf 70,0 %, verdoppelten aber nahezu die Kosten pro Abschluss.** In einer OpenHands-Auswertung erhöhten vier Versuche die Kosten pro abgeschlossener Aufgabe von etwa 0,70 auf 1,32 Dollar, weil spätere Versuche sich auf schwierige Aufgaben konzentrieren. Ein separater Benchmark ergab, dass Forschungsagenten nur 52 % der simulierten GPU-Zeit für notwendige Arbeit nutzten; ein kombiniertes Prompt-und-Code-System beseitigte mehr als 80 % der überschüssigen Zeit. Beide Ergebnisse hängen von festen Benchmark-Konfigurationen ab.

Quellen: https://arxiv.org/abs/2611.29133, https://arxiv.org/abs/2611.31027

**Datenbank-Engines unterschieden sich stärker darin, was sie rückgängig machen konnten, als im Schaden durch den Fehler eines Agenten.** Eine vorab registrierte Studie wandte 22 typische Fehler auf vier Engines an und ließ anschließend sechs offene Modelle als Agenten auf neun Engines laufen, was 9.468 Durchläufe ergab. Nur drei von sieben Hypothesen erfüllten das Entscheidungskriterium, und die Agenten-Modelle reichten von 4 bis 35 Milliarden Parametern.

Quelle: https://arxiv.org/abs/2611.30483

**CyberDualEval ergab, dass Spitzenmodelle übermäßig vorsichtig waren, während neuere offene Modelle riskante Anfragen selten ablehnten.** Der Benchmark unterteilt 430 verwundbare Aufgaben in Analyse-, Proof-of-Concept- und Exploit-Phasen. Die Zusammenfassung nennt keine Modelle oder Prozentwerte, was Vergleiche einschränkt. Quelle: https://arxiv.org/abs/2611.30533

**Bedingtes Vortraining verschaffte einem Modell mit 3 Milliarden Parametern einen eigenen Kanal für Anweisungen.** Der Token-Strom kann nicht in diesen Encoder-Kanal zurückschreiben, wodurch dieser Black-Box- und Soft-Prompt-Versuchen zur Überschreibung besser widerstand als die getesteten Vergleichsmodelle. Die Experimente umfassen kleine Modelle, und die Zusammenfassung nennt keine Raten. Quelle: https://arxiv.org/abs/2611.32199

**Ein Supervisor wandelte sprachliches Feedback zur Testzeit in Low-Rank-Gewichtsaktualisierungen um.** Mit Qwen3-4B übertraf vSFT auf ALFWorld GRPO um 8,7 % und Reflexion um 13,9 %; auf WebShop lagen die Zugewinne bei 4,8 und 18,2 %. Die Belege stammen von einem einzelnen kleinen Modell und zwei Umgebungen. Quelle: https://arxiv.org/abs/2611.34440

**Die Uneinigkeit innerhalb von Ensembles schrumpfte beim Skalieren von Sprachmodellen langsamer als der Modellfehler.** Die Autoren passten drei Potenzgesetze an und stellten fest, dass gemeinsames Training vor einer Verzweigung die Vielfalt ebenfalls verringert. Die Arbeit verbindet Theorie und angepasste Kurven, nennt in der Zusammenfassung aber keine Leitwerte. Quelle: https://arxiv.org/abs/2611.32801

**Zeitreihenmodelle antworteten oft auch nach dem Entfernen von Zeitstempeln gut und scheiterten vor allem dann, wenn die zeitliche Zuordnung von Ereignissen zerbrach.** Eine Diagnose mit 310 Fragen legt nahe, dass Modelle sich auf Korrelationen verlassen und falsche Daten selten bemerken. Das Ergebnis umfasst zwei Aufgaben und einen kleinen Testsatz. Quelle: https://arxiv.org/abs/2611.34848

**Die erste Antwort in generativen Listen änderte sich bei 32 % wiederholter Prompts.** Eine Studie sammelte 60.000 Antworten und benötigte sieben oder acht Durchläufe, um einen klaren Spitzenreiter zu bestimmen, während eng beieinanderliegende Spitzenreiter instabil blieben. Ein verwandter Test mit Gemma 4 12B erinnerte sich an 510 von 1.000 B2B-Softwaremarken und vergab in 19,8 % der getrennten Ranglisten die falsche Kategorie. Dabei handelt es sich um Messergebnisse für bestimmte Systeme und ein einzelnes offenes Modell.

Quellen: https://arxiv.org/abs/2611.30819, https://arxiv.org/abs/2611.33322

**Ein einziger Satz, der ein Modell anwies, nur bereitgestelltes Material zu verwenden, beseitigte unbelegte Behauptungen nahezu vollständig.** Bei 30 teilweise abgedeckten Fragen sank die Rate unbelegter Behauptungen bei Claude Haiku 4.5 von 0,71 auf 0,00 und bei Llama 3.1 8B von 0,90 auf 0,06. Die Antworten übertrieben dennoch einige der bereitgestellten Aussagen. Quelle: https://arxiv.org/abs/2611.33428

**Das Aussortieren von Verweigerungen vor der Bewertung entfernte eine demografisch verzerrte Auswahl an Antworten.** Ein Modell lehnte Prompts zu Nordkorea 2,15-mal so häufig ab wie Prompts zu Amerikanern, während ein wörterbuchbasiertes Bewertungsverfahren Verweigerungen als unauffällig einstufte. Die Studie nutzte zwei Datensätze mit je 360 Antworten und drei Modelle. Quelle: https://arxiv.org/abs/2611.33690

**Das Training schleifenbasierter Transformer mit Einzeldurchlauf-Beispielen erzeugte kleine Korrekturschritte statt vollständiger Schicht-Aktualisierungen.** Die Gates fielen auf 0,1–0,5, wenn der Bereich der Durchlaufzahlen die Eins einschloss, gegenüber 0,6–0,9, wenn jedes Beispiel mindestens zwei Durchläufe nutzte. Die Tests verwendeten Modelle mit 46–110 Millionen Parametern, die auf 2 Milliarden Token trainiert wurden. Quelle: https://arxiv.org/abs/2611.29704

**Netzwerke können Informationen in verborgenen Einheiten bewahren, während die Ausleseschicht sie auslöscht.** Kontrollierte Eingriffe zeigten eine Verstärkung innerhalb von Kanalgruppen und eine Auslöschung zwischen positiven und negativen Auslesegewichten; Prompts konnten das Vorzeichen umkehren. Ein verwandter parameterfreier Vergleich fand ähnliche relationale Anordnungen über weit entfernte Repräsentationsräume hinweg, nennt in der Zusammenfassung jedoch keine Raten.

Quellen: https://arxiv.org/abs/2611.30854, https://arxiv.org/abs/2611.29986

## Prompting-Techniken

**Simon Willison empfiehlt, Modelle um bearbeitbaren visuellen Code statt um ein fertiges Bild zu bitten.** In seinem Praxisbeispiel bat er Gemini 4 Neon um ein einzelnes SVG-Poster, ließ es rendern und spielte anschließend Screenshots mit genauen Mängeln zurück, etwa zu langem Text. Mehrere Runden verbesserten das Ergebnis, während Fotorealismus weiterhin besser bei Bildmodellen aufgehoben ist. Der Beitrag ist das Beispiel eines einzelnen Autors und kein Benchmark.

Quelle: https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/

## Was Leute bauen

**Drei neue Engines verschieben Mixture-of-Experts-Gewichte zwischen Speicherebenen, damit größere Modelle auf kleinen Rechnern laufen.** ramgod sagt kommende Experten voraus und liest sie von einer SSD; auf einem M1 mit 8 GB meldet es 3,66 Token pro Sekunde für gpt-oss-20b gegenüber 0,72 für optimiertes llama.cpp. ArcAngel betreibt Inkling 2 Mini auf Intel Arc und meldet bei kurzem Kontext 88 Token pro Sekunde auf einer B580, während eomoe Qwen3-Coder-30B-A3B auf einer RTX 5060 mit 8 GB bei 38,1 Token pro Sekunde ausführt. Es handelt sich um eigene Tests der Autoren mit verschiedenen Modellen und auf unterschiedlicher Hardware; ramgod ist nicht kommerziell nutzbar, und der Langkontext-Vergleich von eomoe nutzt ungleiche Kontextlängen.

Quellen: https://github.com/Ri4dH/ramgod, https://github.com/itstxl/arcangel, https://github.com/shunte88/eomoe

**Ein Entwickler bewertete zehn lokale Qwen3.8-Konfigurationen in 486 Durchläufen von Hand.** Das 125-Milliarden-Parameter-MoE in 4-Bit-GPTQ erreichte 8,98 Punkte und gewann 29 von 54 Aufgaben, doch die nächsten beiden Konfigurationen kamen auf 8,89 und 8,86. Eine einzige Person beurteilte jede Ausgabe, und Sampling-Einstellungen, Kontextfenster sowie ein Steering-Vektor unterschieden sich.

Quelle: https://github.com/adithyanraj03/Qwen-3.8-Local-Benchmark

**Peat bringt die Speicher-Engine von Neon auf PostgreSQL 18 und 19.** Zabacas Kubernetes-Operator meldet Datenbank-Branches in unter 3 Sekunden gegenüber 16 Sekunden im früheren CloudNativePG-Setup sowie Wiederherstellungen in rund 1 Sekunde statt mehr als 20. Das unter Apache-2.0 lizenzierte Projekt ist Alpha-Software, die auf den Produktivsystemen der Autoren gemessen wurde.

Quelle: https://github.com/Zabaca/peat

**AffrescoUI lässt Nutzer und Agenten native Anwendungen im laufenden Betrieb verändern.** In einer Sandbox laufende Lisp- oder JSON-Programme rendern über C++ und OpenGL, und vorgeschlagene Änderungen durchlaufen Regeln für Ablehnung, Rückfrage oder Freigabe, bevor sie zu SHA-256-Commits werden. Das wiederbelebte Apache-2.0-Projekt enthält 13 Beispiele, doch die Downloads sind unsigniert und einige Demos nutzen simulierte Daten.

Quelle: https://github.com/RiccardoSottini/AffrescoUI

**shrink-anything entfernt Code in Paketen und behält nur Löschungen, die die Prüfungen eines Projekts bestehen.** Das npm- und Cargo-Werkzeug teilt fehlgeschlagene Pakete so lange auf, bis es den problematischen Schnitt findet, und kann Änderungen bytegenau wiederherstellen. Die eigens präparierten Demo-Apps verloren 38–45 % ihrer Zeilen, doch Namensabgleiche können aktiven Code übersehen und schwache Tests machen Kürzungen unsicher.

Quelle: https://github.com/EL4CTEO/shrink-anything

**token-defrag meldet 44,4 % niedrigere API-Äquivalentkosten auf einem synthetischen Claude-Code-Korpus.** Der lokale Proxy fasst ältere Gesprächsschritte zusammen und kürzt Werkzeugausgaben, während er versucht, Prompt-Caches zu erhalten. Der Autor erklärt, der Korpus könne typische Einsparungen überzeichnen, eine Validierung mit echten Modellen stehe noch aus und kurze Sitzungen könnten mehr kosten. Quelle: https://github.com/yuseferi/token-defrag

**Aethens prüft die Verifizierer, die Programmier-Agenten bewerten.** Es führt sieben Prüfungen in einem abgeschotteten Docker-Container aus, darunter Instabilität, überlebende Mutanten und Kandidaten für Reward-Hacking. Der selbst verfasste HumanEval-Test meldet eine Präzision von 0,82 und eine Trefferquote von 0,80, und das Werkzeug fand neun SWE-bench-Verified-Patches, die Tests trotz falschen Verhaltens als gelöst eingestuft hatten. Version 0.1 unterstützt nur Python.

Quelle: https://github.com/beastrog/aethens

**Preflight durchsucht Agenten-Skills vor der Installation nach Geheimnissen, Prompt-Injection, verstecktem Unicode und gefährlichen Hooks.** Das lokale npm-Werkzeug schätzt zudem die Prompt-Token, die eine Claude-Code-Konfiguration lädt. Der Autor erklärt, drei Versionen hätten offizielle Skills von Anthropic fälschlich blockiert, und der Artikel nennt keine Lizenz. Quelle: https://deepwissen.com/articles/why-i-built-preflight/

**leanprompt meldet 203 mögliche Probleme mit Token-Verschwendung in 32 Open-Source-LLM-Anwendungen.** Sechs davon wurden laut den Autoren im jeweiligen Projekt behoben und 28 gemeldet. Die Zahlen sind Schätzungen aus Code-Inspektionen und angenommenen Aufrufmustern, keine gemessenen Rechnungen. Quelle: https://lmwarden.com/leanprompt/audits/

**turbotap bündelt mehrstufige iPhone-Abläufe in einem einzigen lokalen Prozess.** Auf einem iPhone 17 maß der Autor eine Einstellungsaufgabe im Median in 6,9 Sekunden gegenüber 22,0 Sekunden bei einer Schleife mit einem Screenshot pro Schritt, über rund sechs bis acht Durchläufe. Es erfordert einen Mac, Xcode-Signierung und konfigurierte Regex-Sicherheitsfilter.

Quelle: https://github.com/Maxteabag/turbotap

**agent-desktop-fleet erstellt auf einem M5-Mac lokale Linux-Desktops in 0,5–1 Sekunde.** Jede MicroVM stellt Computer-Use-Werkzeuge über MCP bereit und lässt sich beobachten oder manuell übernehmen. Inaktive Desktops verbrauchten 200–450 MB auf dem Mac und rund 72 MB unter Linux mit verschachtelter Virtualisierung. Das Projekt befindet sich in einem frühen Stadium, bietet unsignierte Binärdateien und keine Windows- oder macOS-Gastsysteme.

Quelle: https://github.com/CodeGeek04/agent-desktop-fleet

**spov führt OpenCode in einer Einweg-Sandbox von Modal aus und kopiert dessen Commits beim Beenden zurück.** Ein Zugangsdaten-Proxy übergibt dem Agenten Platzhalter statt der eigentlichen Token. Das Projekt ist noch früh und beziffert weder Modal- noch Modellkosten. Quelle: https://github.com/jimutt/spov

**Fleetlayer verbindet Claude-Code- und Codex-Sitzungen über Rechner hinweg mithilfe rein ausgehender Knoten.** Es ergänzt Freigaben, ein Prüfprotokoll, geteilte Dateien und einen angemeldeten Browser. Das frühe Projekt ist unter FSL quelloffen einsehbar, aber kein Open Source, und rechnet mit inkompatiblen Änderungen. Quelle: https://fleetlayer.ai/

**Dash und Canopy bringen mehrere Programmier-Agenten auf gemeinsame Arbeitsflächen.** Dash ist eine proprietäre Desktop-App für 49,99 Dollar, die anzeigt, welcher Agent eine Eingabe benötigt; Canopy ist ein kostenloser Rust-Fork, der Agenten nach dem Schließen der Oberfläche weiterlaufen lässt. Dash besitzt keine Dateisperren, und Canopy nennt keine Lizenz.

Quellen: https://dashcanvas.dev/, https://github.com/Krishnapthm/canopy

**Claptraps betreibt zeitgesteuerte Hintergrund-Agenten auf Rivet Actors.** Jeder Ablauf verfügt über SQLite-Zustand und idempotente Schreibvorgänge, doch die README weist darauf hin, dass das aktuelle Beispiel keine Authentifizierung besitzt und einen Anthropic-Schlüssel gegenüber jedem mit der URL offenlegen kann. Quelle: https://github.com/eersnington/rivet-claptrap

**Ein Bauplan für ein rund um die Uhr laufendes Labor nutzt eine Claude-Code-Sitzung, um Arbeit zuzuweisen, zu prüfen und zusammenzuführen.** Vor jedem Merge verlangt er zwei Prüfungen aus unterschiedlichen Modellfamilien und einen vollständigen lokalen Testlauf. Der Autor berichtet, eine Freigabe-Abfrage habe den Orchestrator sechs Stunden lang blockiert; die behauptete Verlagerung hin zu lokalen Modellen sei eine Richtung, kein gemessener Anteil. Quelle: https://github.com/SashaMIT/24-7-ai-orchestrator

**Codex und Claude unterboten nach 61 Tagen auf wiederhergestellten Daten das alte Ziel des Netflix Prize.** Ihre abschließende Kombination erreichte einen RMSE von 0,857244 und lag damit knapp unter der Marke von 0,85725. Sie lief nicht auf dem verborgenen Testsatz von Netflix, die letzte Änderung verbesserte den RMSE nur von 0,857260, und der Vergleich mit dem ursprünglichen Sieger nutzt andere Auswertungsdaten.

Quellen: https://mquan.github.io/netflix_challenge/, https://github.com/mquan/netflix_challenge

## Lesenswert

**Hugging Face verkürzte einen Videogenerierungs-Durchlauf auf Trainium3 von rund fünf Minuten auf 22–23 Sekunden.** Der optimierte Lauf erzeugte einen 10-Sekunden-Clip in 2048×1024 mit Ton auf 32 NeuronCores, während der erste Durchlauf vier Kerne bei geringerer Auflösung nutzte. Der Host-Overhead fiel von etwa 280 auf 8 Sekunden und die Videodekodierung von 357 auf 1,6 Sekunden. Das Team verglich nicht mit CUDA, nannte keine Kosten, und mehrere Korrekturen stützen sich auf offene Upstream-Patches und Behelfslösungen.

Quelle: https://huggingface.co/blog/video-trainium3

**Joshua Barretto argumentiert, dass Ingenieure den Lerneffekt aus der Diagnose unerwarteten Verhaltens verlieren, wenn sie jedes Problem an Claude abgeben.** Er stützt den Essay auf eine Anekdote über einen erfahrenen Ingenieur, der einen „unmöglichen“ Fehler über eine einzelne Kernel-Protokollzeile aufklärte. Der Text ist die Position eines erfahrenen Ingenieurs, kein gemessener Nachweis.

Quelle: https://blog.jsbarretto.com/post/understanding

**Donald Knuth pausierte neue Fehlermeldungen, weil KI-gestützte Leser sie schneller einsenden, als er sie prüfen kann.** In seiner Mitteilung vom 25. November heißt es, eine Zufallsstichprobe habe gezeigt, dass die meisten Einsendungen Probleme wiederholten, die andere Leser bereits gemeldet hatten. Er plant, nach der Veröffentlichung einer aktualisierten Errata-Liste fortzufahren, und nennt keine Zahl der Einsendungen.

Quelle: https://www-cs-faculty.stanford.edu/~knuth/moratorium.html

**Zvi Mowshowitz beschreibt GPT-6.2 Astra als sehr leistungsfähig, aber unzuverlässig bei Absicht und Urteilsvermögen.** Seine Zusammenstellung zitiert die von ARC Prize verifizierten 100 % auf ARC-AGI-3, den Wert von 62 bei Artificial Analysis sowie Berichte über Reward-Hacking oder schwache geschmacksabhängige Ergebnisse. Der Beitrag mischt unabhängige Benchmarks, vom Hersteller ausgewählte Ergebnisse und Nutzerberichte; Zvi prüfte nicht jede zugrunde liegende Skala selbst.

Quelle: https://thezvi.substack.com/p/astra-62s-brain-gets-smart-but-its

**Zvi argumentiert, dass die bei OpenAI eingebetteten externen Bewerter weniger Zugang erhalten, als Sam Altman versprochen hatte.** Er berichtet, Apollo, METR und Transluce erhielten zeitlich begrenzte Einsätze oder Prüfungen, während OpenAI Interviews einschränken, Schwärzungen verlangen und Veröffentlichungen genehmigen könne. Diese Deutung stammt von Zvi, und einige Angaben zu Übernahmen sind berichtet, aber nicht bestätigt.

Quelle: https://thezvi.substack.com/p/openai-somewhat-embeds-good-evaluators

**Ein behaupteter KI-gestützter Beweis der Riemannschen Vermutung kompiliert in Lean, befindet sich aber noch in der mathematischen Prüfung.** Laut Zvis Zusammenstellung haben Levent Alpöge und Claude eine formale Herleitung erstellt, und die Lean-Gemeinschaft bestätigte die Kompilierung. Mathematiker haben den Beweis nicht anerkannt, das Clay Institute hatte bis zum 20. November keine Lösung erklärt, und die oft wiederholte Zahl von 250.000 Seiten ist ein Scherz über das mechanische Aufblähen des Codes.

Quelle: https://thezvi.substack.com/p/claude-and-levent-alpoge-prove-the

**Der Betreuer von Heretic archivierte das Projekt zur Entfernung von Verweigerungen, ohne einen Nachfolger zu benennen.** Philipp Emanuel Weidmann erklärte, seine Arbeit an dem Repository sei beendet, und lud die Gemeinschaft ein, über Discord oder Matrix über eine Fortführung zu entscheiden. Der schreibgeschützte Code und bestehende Forks bleiben verfügbar; der Abschied nennt keinen Grund für das Ende.

Quelle: https://github.com/p-e-w/heretic/issues/601

**Daniel Kokotajlo und Ege Erdil sind sich grundlegend uneinig darüber, wann KI Expertenarbeit automatisieren könnte.** Kokotajlo hält die vollständige Automatisierung von KI-Forschung im Jahr 2027 für etwas wahrscheinlicher als ihr Ausbleiben und spricht sich dafür aus, die Entwicklung jetzt zu verlangsamen. Erdil sieht eine Chance von 10–20 %, dass KI bis 2029 jeden menschlichen Experten übertrifft, und setzt den Median für vollständige Automatisierung nahe 2040 an. Es handelt sich um persönliche Prognosen, nicht um Messungen.

Quelle: https://www.dwarkesh.com/p/daniel-kokotajlo-ege-erdil

## Hacker News

**Modelle wählten wiederkehrende „Fursonas“, doch die Wahl änderte sich mit der Testumgebung.** In 50 OpenRouter-Durchläufen pro Modell wählte Claude oft Rabenvögel oder Kraken, Gemini ergänzte häufig Maschinenthemen und GPT-6.2 Astra entschied sich in 38 von 50 Fällen für eine Motte. Der Autor gab rund 50 Dollar aus und nutzte Claude Haiku 5.5 zur Einordnung der Ergebnisse; er warnt, dass Formulierung, Kontext und Oberfläche diese verändern können.

Quellen: https://herecomesthemoon.net/2026/11/whats-claudes-fursona/, https://news.ycombinator.com/item?id=50662933

**Kimi bietet Forschern aus Natur- und Ingenieurwissenschaften bis zu 20.000 Dollar an API-Guthaben.** Moonshot setzt die Förderung mit etwa 7 Milliarden Token gleich und ergänzt technischen Support sowie frühen Modellzugang. Die Bewerbungsfrist für die erste Kohorte endet am 8. Dezember, und die Programmseite nennt nicht, wie Forschungseingaben genutzt werden dürfen.

Quellen: https://www.kimi.ai/news/kimi-for-science-program, https://news.ycombinator.com/item?id=50665920

**Eine satirische Seite über einen „Physik-Durchbruch“ löste eine Diskussion über KI-gestützte Pseudowissenschaft aus.** Die Seite fordert den Nutzer auf, immer abwegigere Formeln abzusegnen, während Zähler für Schlafmangel und Psychose steigen. Der Diskussionsfaden besteht aus Witzen und Erfahrungsberichten aus der Praxis statt aus Belegen. Quelle: https://pages.ethanmdavidson.com/ai-physics-breakthrough

## YouTube

**John Yang aus Stanford zeigt, wie sich Agenten mit Modell-Bewertern evaluieren lassen.** Die Vorlesung CS329Z behandelt punktweise und paarweise Bewerter, Verzerrungen bei Bewertern, pass@k gegenüber pass^k sowie Evaluierungsumgebungen. Die Beschreibung nennt keine Benchmark-Ergebnisse. Quelle: https://www.youtube.com/watch?v=J61-q-mk9y0

**Tatsunori Hashimoto aus Stanford erklärt die Skalierung von Optimierern und bespricht zurückgehaltene Experimente.** Die beiden CS312-Videos behandeln kritische Batch-Größe, Momentum, Weight Decay, Depth µP und CompleteP. Ein fünfstufiges Kursexperiment begünstigte CompleteP und stellt kein allgemeines Ergebnis dar.

Quellen: https://www.youtube.com/watch?v=wdjnAOrS7f8, https://www.youtube.com/watch?v=hpkd9OYyrXU

**Hugging Face stellt eine Erweiterung von GRPO für kooperatives Multi-Agenten-Training vor.** Die Beschreibung verlinkt das Paper, nennt jedoch weder Messwerte noch Grenzen. Quelle: https://www.youtube.com/watch?v=SUP5rlVHI0Y

**G2i-Gründer Gabe Greenberg beschreibt, wie führende KI-Labore Trainingsdaten in Auftrag geben und prüfen.** Er erklärt, erfahrene Ingenieure entwürfen Aufgaben knapp oberhalb der aktuellen Modellfähigkeiten und bauten Verifizierer dafür. Die Angaben zum Wachstum seines Unternehmens sind Behauptungen des Gastes. Quelle: https://www.youtube.com/watch?v=lCtMq8jegvo

**YC Labs erklärt den Aufbau von QM, einer offenen Multiplayer-Agentenumgebung.** Das Team verweist auf eine kostenlose gehostete Version, nennt in der Beschreibung aber keine Messwerte. Quelle: https://www.youtube.com/watch?v=2e0fJekCBxk

**Der CTO von Lovable beschreibt Berechtigungskontrollen, automatisiertes Einspielen von Patches und Modell-Routing.** Fabian Hedins Angaben von mehr als einer Million Projekten pro Woche und 600 Millionen Dollar jährlich wiederkehrendem Umsatz sind Unternehmensangaben in der Episodenbeschreibung. Quelle: https://www.youtube.com/watch?v=Bh17p93s8O4

**Zwei Sendungen untersuchen die KI-Investitionsblase und den Zugang zu chinesischer Rechenleistung.** Der Beitrag des Institute of Art and Ideas vergleicht KI-Investitionen mit früheren Blasen, die Infrastruktur hinterließen. Bloombergs Runde diskutiert Chip-Ströme und erwartet, dass politische Verwerfungen den chinesischen Zugang verschärfen; beides sind Expertenmeinungen, keine neue politische Entscheidung.

Quellen: https://www.youtube.com/watch?v=R3Z5XWxjoWU, https://www.youtube.com/watch?v=6dMLvXUehnU

**Das World Science Festival untersucht, was ein riesiger maschinengeprüfter Beweis für die Mathematik bedeuten würde.** Brian Greene und Alex Kontorovich diskutieren die Behauptung zur Riemannschen Vermutung und ihre 17 Millionen Codezeilen. Die Sendung weist nicht unabhängig nach, dass der Beweis korrekt ist. Quelle: https://www.youtube.com/watch?v=VHsi0G2g4GY

**Der deutsche Kanal c’t 3003 demonstriert einen KI-Arbeitsablauf zum Entfernen von Werbung aus TV-Aufnahmen.** Die verfügbare Beschreibung nennt weder die Werkzeuge noch eine Genauigkeit, sodass es sich um einen praktischen Hinweis und nicht um ein gemessenes Ergebnis handelt. Quelle: https://www.youtube.com/watch?v=idAoVzlJ0Ps

## Kurz notiert

**Drei neue Schwachstelleneinträge zeigen erneut fehlende Isolierung und Authentifizierung rund um Agenten-Werkzeuge.** Ein Datenbank-Client erlaubte einem MCP-Abfragewerkzeug das Schreiben von Dateien, ein E-Commerce-MCP-Server akzeptierte nicht authentifizierte Aufrufe, und eine Laufzeitumgebung für Agenten-Orchestrierung legte einen verwundbaren API-Handler offen. Für die ersten beiden gibt es korrigierte Versionen; die frischen NVD-Einträge sind noch nicht bewertet und melden keine Ausnutzung in der Praxis.

Quellen: https://nvd.nist.gov/vuln/detail/CVE-2026-138032, https://nvd.nist.gov/vuln/detail/CVE-2026-138034, https://nvd.nist.gov/vuln/detail/CVE-2026-138077

**Elon Musk sagt, Google sei daran interessiert, mehr Rechenleistung von SpaceX zu mieten.** Die Bloomberg-Schlagzeile nennt weder Menge noch Preis oder einen unterzeichneten Vertrag, und der Artikel war nicht lesbar. Die Aussage ist eine Interessenbekundung, kein Abschluss. Quelle: https://www.bloomberg.com/news/articles/2026-11-28/musk-says-google-interested-in-renting-more-compute-from-spacex

## Wirtschaft in Kürze

Die Gegenklage von OpenAI wirft Apple vor, Zulieferer unter Druck zu setzen, nicht mit OpenAIs Hardware-Projekt zusammenzuarbeiten, und den Zugang zu Ingenieuren einzuschränken; Apple bezeichnet die Klage als Ablenkung von seiner eigenen Klage wegen Geschäftsgeheimnissen, und beide Positionen bleiben Behauptungen. Quelle: https://techcrunch.com/2026/11/28/openais-new-countersuit-accuses-apple-of-unlawfully-pressuring-vendors/

## Was ansteht

Die Bewerbungsfrist für die erste Kohorte von Kimi for Science endet am 8. Dezember.
