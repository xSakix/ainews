+++
title = "KI-Tagesüberblick – 14. Dezember 2026"
slug = "ki-tagesueberblick-14-dezember-2026"
description = "Kalifornien verpflichtet Arbeitgeber künftig dazu, durch Automatisierung weggefallene Stellen auszuweisen. GitHub hat seine Copilot-Nutzungszahlen korrigiert, und DeepMind testete zwei Ansätze gegen Überlastungen im Stromnetz."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Kalifornien verpflichtet Arbeitgeber künftig dazu, durch Automatisierung weggefallene Stellen auszuweisen.**

Ab dem 1. Januar 2027 muss ein betroffener Arbeitgeber, der eine Massenentlassung, Standortverlagerung oder Betriebsschließung ganz oder wesentlich auf Automatisierung zurückführt, dies in seiner kalifornischen WARN-Meldung als technologische Verdrängung kennzeichnen. Laut der auf Arbeitsrecht spezialisierten Kanzlei Littler muss die Meldung angeben, wie viele Stellen die Technologie verdrängt hat, wo die Beschäftigten arbeiteten, welche Tätigkeiten sie ausübten und welche Art von System die Arbeit übernommen hat.

Die Unterscheidung ist für Beschäftigte wichtig, deren gesamte Abteilung geschlossen wird, deren Stellen jedoch aus unterschiedlichen Gründen wegfallen. Das Gesetz überlässt es den Arbeitgebern zu beurteilen, was als wesentlicher Beitrag gilt. Die Arbeitsbehörde des Bundesstaates wird vierteljährliche Übersichten veröffentlichen. Diese Unterlagen werden zeigen, was die Arbeitgeber gemeldet haben – in einer Detailtiefe, die Pressemitteilungen selten liefern.

Quellen: https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub hat zwei Kennzahlen korrigiert, mit denen Arbeitgeber die Copilot-Nutzung erfassen.**

Entwickler, die Copilot für Code-Reviews nutzten, konnten zuvor in der Zahl der Cloud-Agenten-Nutzer auftauchen, selbst ohne den Cloud-Agenten gesondert eingesetzt zu haben. Ein einzelnes Review konnte zudem im Hintergrund mehrere Sitzungen auslösen, die jeweils als eigenes Review gezählt wurden. GitHub hat beide Kennzahlen ab den Berichten für den 10. Dezember korrigiert. Bei einem Team kann die Aktivität an diesem Datum daher rechnerisch sinken, obwohl die Entwickler exakt so weiterarbeiten wie zuvor.

Frühere Tage behalten die alten Definitionen bei. Über 28 Tage hinweg können gleitende Gesamtsummen daher Zahlen enthalten, die nach beiden Methoden ermittelt wurden. Laut GitHub bleiben Token-Summen, Anfragen, KI-Guthaben und die Abrechnung davon unberührt. Unabhängig davon teilte das Unternehmen mit, dass berechtigte Abonnenten bei der Nutzung von GPT-6.3 Astra im Rahmen der nutzungsbasierten Abrechnung den Listenpreis des Anbieters zahlen. Das Änderungsprotokoll nennt keinen Preis pro Token.

Quellen: https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind verringerte Leitungsüberlastungen in einem simulierten Stromnetz um 31 %.**

Ein Übertragungsnetzbetreiber kann Strom umverteilen, ohne eine neue Leitung zu bauen. Eine Möglichkeit besteht darin, die Einstellung eines Phasenschiebertransformators zu ändern. Eine andere ist das Öffnen oder Schließen eines Schalters. DeepMind entwickelte für jede dieser Entscheidungen ein eigenes Modell und koppelte dessen Vorhersagen mit einem Solver, der prüft, wie der Strom durch das Netz fließt.

In einer Simulation mit über 1.000 Umspannwerken und 29 regelbaren Transformatoren erreichte CANOS-PST die gleiche Verringerung der Überlastungen wie ein herkömmlicher Optimierer und lief dabei etwa 100- bis 1.000-mal schneller. CANOS-Switch senkte die Überlastungen um 21 %, verglichen mit 10 % bei einer schnellen Näherung und rund 20 % bei einem langsameren Solver. Dabei handelt es sich um Messungen von DeepMind an synthetischen Netzen. Keines der Ergebnisse bildet die Leistung in einer realen Leitwarte ab.

Quellen: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**Ein Entwickler baute eine spielbare 144 km² große Karte seiner polnischen Heimatstadt.**

Bartosz Kotrys wollte Besuchern das Zentrum von Kudowa-Zdrój zeigen. Seine Töchter wollten zum Haus ihrer Großeltern spazieren. Über drei Wochen hinweg nutzte er in seiner Freizeit einen Sprachassistenten auf einem alten Echo Dot, um einen Programmieragenten anzuleiten, der ein Browserspiel entwickelte und testete. Die Karte reicht inzwischen über die tschechische Grenze bis zu einem Flugplatz.

Kotrys berichtet von rund 1.000 Spielern in der ersten Woche. Sein Nutzungsexport verzeichnete 7,54 Milliarden Token in 370 Threads, darunter 7,41 Milliarden zwischengespeicherte Eingabe-Token. Er zahlte knapp unter 100 Dollar für sein Abonnement und schätzt, dass die im Export erfasste Arbeit zu Kurz-Kontext-API-Tarifen 2.791 Dollar gekostet hätte. Mehrere Rücksetzungen der Nutzungslimits sowie ein Messfehler beeinflussten den Vergleich.

Quelle: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Laut Modal bringt der höhere Durchsatz von Rubin nur einen geringeren Gewinn pro Joule.**

Im Vergleich zu Blackwell Ultra beziffern die Ingenieure von Modal den dichten FP4-Durchsatz als rund 2,3-mal so hoch und die Bandbreite vom High-Bandwidth-Memory zu den Recheneinheiten als 2,4-mal so hoch. Die Leistungsaufnahme am Nennlimit ist zugleich etwa 2,1-mal so hoch. Die Autoren schätzen die Verbesserung bei den Operationen pro Joule auf rund 10 %.

Entscheidend ist, wo ein Kernel seine Daten liest. Modal maß 8,6 TB/s bei lokalen Lesezugriffen gegenüber 3,6 TB/s, wenn die Daten auf den anderen Die übertragen werden mussten. In einem Verifizierungsschritt verkürzte eine veränderte Platzierung die Ausführungszeit um 4–5 % und senkte den Energieverbrauch um 2–4 %. Modal verkauft Inferenzdienste und testete eigene Workloads. Die größten Gewinne beschränkten sich auf bestimmte Kernel und Batch-Größen.

Quelle: https://modal.com/blog/reprogramming-rubin

## Neue Modelle und Veröffentlichungen

**GitHub hat Entscheidungsmodelle in die Copilot-CLI und das SDK aufgenommen.**

Ein einziger Aufruf kann bis zu 32 Multiple-Choice- oder Bewertungsfragen zu gemeinsamem Ausgangsmaterial stellen und für jede Antwort eine Wahrscheinlichkeit zurückgeben. Die Vorschauversion ist programmatisch in allen Tarifen verfügbar. GitHub nennt weder einen Benchmark (Vergleichstest) noch Preise oder die Modellgröße.

Quelle: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 ändert die Rückmeldung an Automatisierungen, wenn das Erstellen eines Prompts fehlschlägt.**

Text- und JSON-Läufe enden bei diesem Fehler nun mit dem Exit-Status 1. Zudem schützt die Version das installierte Programm vor Schreibzugriffen innerhalb seiner Sandbox und behebt das vorzeitige Abbrechen von Befehlen mit Zeitlimits über zehn Minuten.

Quelle: https://github.com/anthropics/claude-code/releases

**Nvidia hat Gewichte für EgoHand-v2-EA unter einer Evaluierungslizenz veröffentlicht.**

Der Eintrag weist ein am 11. Dezember hochgeladenes Fine-Tuning von Cosmos3-Nano aus. Die öffentlichen Metadaten enthalten weder eine Aufgabenbeschreibung noch Angaben zu Größe oder Benchmarks.

Quelle: https://huggingface.co/nvidia/EgoHand-v2-EA

## Forschung

**Ein so kurzes Wort wie der Artikel „an“ kann den scheinbaren Plan eines Modells tragen.**

In Tests zur Berufsergänzung mit Qwen3 reproduzierte das erneute Einspielen des dazwischenstehenden Artikels 82–94 % der gemessenen Veränderung bei der Wahrscheinlichkeit des ersten Substantiv-Tokens. Eingriffe zeigten jedoch auch dann eine interne Wirkung, wenn der Artikel festgehalten wurde. Das Ergebnis betrifft diese spezifische Sprachaufgabe.

Quelle: https://arxiv.org/abs/2612.17960

**Zusätzliche Schleifen halfen Modellen beim Abrufen von Fakten, selten aber beim Verknüpfen zweier ungesehener Fakten.**

Bei 52.827 Faktenfragen hatten die getesteten Modelle mit Schleifen Schwierigkeiten, wenn die beiden Fakten nie gemeinsam aufgetreten waren. Ein begleitendes Preprint (Vorabveröffentlichung) hielt ausstehende Operationen während des Trainings lesbar und erreichte nach einem Training mit höchstens zwei Schritten eine Genauigkeit von 99,92 % bei 2.048 Schritten. Dieses Ergebnis stammt aus synthetischen Aufgaben mit kontrollierten Regeln.

Quellen: https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**Bildverarbeitungsmodelle erreichten bei einigen flachen Farben menschliche Empfindlichkeit, fielen bei 3D-Objekten aber zurück.**

Die Forscher nutzten denselben Ausreißertest und dieselben Schwellenwerte für Menschen und 22 Modellkonfigurationen. Größere Modelle benötigten im Allgemeinen geringere Farbunterschiede. Keines erreichte bei gerenderten Objekten die allgemeine menschliche Empfindlichkeit, und die Aufgabe lässt keinen Rückschluss auf den internen Mechanismus zu.

Quelle: https://arxiv.org/abs/2612.18387

**Eine kleine Änderung der Formulierung machte das Training darüber zunichte, was ein Sprecher wissen konnte.**

Über vier offene Modelle hinweg fiel die mittlere Selektivität unter 30 %, sobald die Beschreibung eine zweite Gruppe von Objekten einführte. Das Training mit gepaarten Beispielen führte in einer 4B-Konfiguration zu 100 % Selektivität, wenn das Paar sichtbar war, gegenüber durchschnittlich 30 % bei einer Spanne von 25 Punkten, wenn Objekte einzeln erschienen. Die Tests deckten ein einzelnes sprachliches Phänomen ab.

Quelle: https://arxiv.org/abs/2612.14399

**Ein kleines Modell lernte selbst ohne abgestufte Belohnung aus fehlgeschlagenen Versuchen.**

Bei schwierigen Mathematikaufgaben berichten die Forscher, Qwen3-4B habe innerhalb von 4.096 Versuchen mehr Aufgaben gelöst und bei Aufgaben, die beide bewältigten, schneller eine erste Lösung erreicht als das eingefrorene Modell. Das Abstract nennt weder einen prozentualen Zugewinn noch einen Vergleich mit stärkeren Trainingsmethoden.

Quelle: https://arxiv.org/abs/2612.15433

**Quantisierte Versionen können bei Tests auf vergessene Inhalte vom Original abweichen.**

In einem Preprint zu kleinen Modellen und dem TOFU-Benchmark stellten einige komprimierte Versionen 18–46 % des früheren Rückgangs der Antwortwahrscheinlichkeit wieder her, verglichen mit 0,4 % bei gewöhnlicher Quantisierung. Nur eine von drei Methoden stellte eine klare Präferenz für korrekte Antworten wieder her. Die Prüfung des paketierten Modells setzt Zugang zur Version mit voller Genauigkeit voraus.

Quelle: https://arxiv.org/abs/2612.13071

**Eine Sonde sagte Abstürze in Optimierungscode bereits vor der Ausführung voraus.**

Die Autoren berichten von einem AUROC-Wert von 0,85 sowie einer Übertragbarkeit auf ein ungesehenes Problem. Der Test betraf generierte Optimierungsheuristiken. Quelle: https://arxiv.org/abs/2612.16837

**Forscher brachten Modellen bei, nur jenen Teil des Schlussfolgerns zu überarbeiten, den eine neue Anweisung ungültig machte.**

Auf Datensätzen außerhalb der Trainingsdomäne berichten die Autoren von Zugewinnen von 4,1 bis 8,6 Prozentpunkten gegenüber dem untrainierten Modell. Die Evaluierung nutzte eine synthetische Datenpipeline. Quelle: https://arxiv.org/abs/2612.17973

**Ein Optimierer nutzte seine gespeicherten Gradientenstatistiken, um das Vergessen zu verringern.**

Die Autoren berichten von Verbesserungen bei mehreren Architekturen, einschließlich eines vortrainierten GPT-2, ohne ältere Beispiele erneut einzuspielen. Das Speichern des Verlaufs kostet Arbeitsspeicher, und das Abstract nennt keine Effektgröße. Quelle: https://arxiv.org/abs/2612.16785

**Forscher veränderten während des Vortrainings die Häufigkeit von Wendungen wie „day to day“.**

Sowohl die Vielfalt der Beispiele als auch ihre Häufigkeitsverteilung beeinflussten die Generalisierung. Die Studie untersucht eine einzelne englische Konstruktion. Quelle: https://arxiv.org/abs/2612.17869

**Ein EEG-Test verglich 15 vortrainierte Encoder mit zufällig initialisierten Gegenstücken.**

Die Autoren berichten von einer Korrelation von 0,95 über getrennte Patientengruppen hinweg. Sechs von acht vorregistrierten Vorhersagen hielten einer Korrektur für multiples Testen stand. Der Index wurde an EEG-Modellen getestet. Quelle: https://arxiv.org/abs/2612.16910

## Arbeit und Wirtschaft

**Ein Lohnmodell erklärt, warum die Bezahlung allein nicht zeigt, ob Beschäftigte KI unterschätzen.**

Joshua Gans und sein Co-Autor modellieren Beschäftigte, die Berufe mit unterschiedlicher Anfälligkeit für Automatisierung wählen. Wenn Menschen das Risiko unterschiedlich einschätzen, können sich die Optimistischsten für die am stärksten betroffenen Berufe entscheiden. Das Arbeitspapier des NBER bietet eine theoretische Erklärung, liefert aber weder neue Lohndaten noch eine Schätzung zur Größe des Effekts.

Quelle: https://www.nber.org/papers/w36094

**Ein deutscher Mobilfunkanbieter erklärt, 25 Beschäftigte hätten seinen Dienst mit Hunderten Agenten aufgebaut.**

Simsalasim-Gründer Lars Hinrichs sagte dem Handelsblatt, sein Team habe Abrechnungs- und Kundenservice-Software für einen geplanten Tarif mit unbegrenztem Datenvolumen für 10 Euro im Monat entwickelt. Der Eigenbau solcher Systeme belässt allerdings auch Wartung und Haftung beim Anbieter. Der Dienst war noch nicht gestartet, und der Gründer legte keine Messwerte zu Verfügbarkeit, Kosten oder Fehlern vor.

Quelle: https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**Chinesische Robotikfirmen bezahlen Darsteller dafür, Tänze für Trainingsdaten zu wiederholen.**

Die South China Morning Post beschreibt Darsteller, die Bewegungsabfolgen sieben-, acht- oder manchmal Dutzende Male vor Sensoren wiederholen. Der Bericht stellt ausgefeilte Ballettbewegungen den Schwierigkeiten beim Umgang mit Tassen oder Wäsche gegenüber. Der zugängliche Artikel nennt weder Vergütungen noch Erfolgsquoten.

Quelle: https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## Prompting-Techniken

**Ein Programmier-Plugin half dem schwächsten Modell und verteuerte das stärkste pro Aufgabe.**

Ajay Chavda zitiert einen Test von Randal Olson anhand von 42 Aufgaben. Mit dem Plugin sank die Lösungsquote des stärksten Modells von 65,5 % auf 54,8 %, während die Mediankosten von 0,75 Dollar auf 2,19 Dollar stiegen. Das schwächste Modell verbesserte sich von 27,4 % auf 34,5 %. Unabhängig davon berichtet Chavda, Prüfungen außerhalb des Modells hätten in seinem eigenen System 3.787 Werkzeugaufrufe blockiert. Seine eigenen Anweisungen hat er an Olsons Benchmark bislang noch nicht getestet.

Quellen: https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan übersetzt ein Pixel-Art-Briefing in Prüfregeln, die ein Assistent auf Screenshots anwenden kann.**

Das Team legt eine einzelne Zeichenfläche, ganzzahlige Skalierung und eine Palette von 32 bis 48 Farben fest. Der vorgeschlagene Gehzyklus umfasst sechs bis acht Einzelbilder. Der Leitfaden bewirbt das eigene Werkzeug und liefert keine gemessene Verbesserung.

Quelle: https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## Was Leute bauen

**Carillon verteilte ein 35B-Modell auf 16 gemietete CPU-Rechner.**

Luca Persichini berichtet von 55–80 Token pro Sekunde für einen Nutzer sowie 18,2 Token pro Sekunde je Nutzer bei acht Nutzern über eine emulierte Gigabit-Verbindung. Ein einzelner 64-Kern-Rechner war im Einzelnutzer-Vergleich schneller. Der Prototyp lief unter Linux und wurde bislang noch nicht auf physischen Büro-PCs getestet.

Quelle: https://github.com/lucapersichini/carillon

**Fork-Heads beantworteten fünf Fragen nach nur einmaligem Lesen des Kontexts.**

Bei 150 SQuAD-Fragen erreichte ein modifiziertes Qwen3 0.6B eine exakte Übereinstimmung von 56,0 % in 1,99 Sekunden, gegenüber 56,7 % in 10,27 Sekunden bei getrennten Aufrufen. Die Genauigkeitsintervalle der Autoren reichen etwa acht Punkte in beide Richtungen. Sie testeten unabhängige Kurzantworten auf einem einzelnen Laptop.

Quelle: https://rev0.codes/research/subagents-are-inefficient

**Eine Vulkan-Optimierung wirkte auf einer Radeon und brachte auf einer anderen keinen Geschwindigkeitsgewinn.**

Der Betreuer von vk-evolve berichtet von einer um 18–19 % schnelleren Attention bei einem 8.192-Token-Prompt auf einer RX 6800 XT. Unabhängige Tests auf einer RX 9070 zeigten bei fünf Patches, die Korrektheitsprüfungen bestanden hatten, keinen reproduzierbaren End-to-End-Gewinn. RDNA 3 ist bislang ungetestet.

Quelle: https://accursedgalaxy.github.io/vk-evolve/

**OXIL beschleunigte lange Prompts auf einem Apple M1 Max.**

Der Autor berichtet von 717 Token pro Sekunde für einen kalten 16K-Token-Prompt, gegenüber 376 bei oMLX. Bei anhaltender Ausgabe verlangsamte sich das Dekodieren, als sich das Gerät erwärmte. Die erste Version unterstützt ausschließlich die Architektur Qwen4-35B-A3B im MLX-Format.

Quelle: https://github.com/zach0028/oxil

**KennelBench begleitet einen Programmieragenten durch 18 Überarbeitungen einer Hundetagesstätten-API.**

Zu den verborgenen Tests gehören die Wiederherstellung nach einem erzwungenen Abbruch sowie eine Last von 50 Anfragen pro Sekunde. Das Projekt verzeichnet 29 abgeschlossene Läufe. Drei Läufe pro Sprache lassen erhebliche Unsicherheit bestehen, und die für ungetestete Kombinationen genannten Kosten sind Schätzungen.

Quelle: https://www.kennelbench.pet/

**Eine 26 Jahre alte GeForce 2 MX führte ein kleines Sprachmodell aus.**

Mike Ayles berichtet von 8,4–8,6 Token pro Sekunde für sein Modell mit 27,8 Millionen Parametern sowie von 27 richtigen Antworten auf 30 feste Fragen. Die Demonstration erfordert zusätzliche Hardware, und der öffentlich zugängliche Rechner steht nur zur Verfügung, solange er eingeschaltet ist.

Quelle: https://www.mikeayles.com/geforce2llm/

**Pirate Face verteilt Modelldateien über BitTorrent.**

Nach Angaben des Projekts prüft sein Client Dateien anhand von Hugging-Face-Hashes und kann geteilte Kopien auch dann auffinden, wenn ein Eintrag verschwunden ist. Die dauerhafte Verfügbarkeit hängt von Seedern ab. Quelle: https://github.com/pirateface/pirateface_cli

**Turbo.cpp lädt ein quantisiertes 3B-Modell im Test seines Entwicklers in 140 Millisekunden.**

Die frühe x86-64-Engine stimmte bei der Greedy-Ausgabe etwa für die ersten 20 Token überein. Das README enthält keinen Vergleich der Generierungsgeschwindigkeit mit llama.cpp. Quelle: https://github.com/rithvik-708/turbo.cpp

## Lesenswert

**Eugene Yan zeigt, wie dieselbe Evaluierung unterschiedliche Werte liefern kann.**

Über 23 Läufe derselben LiveMCPBench-Konfiguration reichten die Ergebnisse von 57,9 % bis 76,8 %. Yan, der bei Anthropic arbeitet, stützt sich auf Messungen anderer Teams, um für die Überprüfung von Bewertungssystemen sowie die Erfassung menschlicher Nachprüfung und Nacharbeit zu plädieren.

Quelle: https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas modelliert, was ein weiterer Sprung bei den KI-Umsätzen erfordern würde.**

Seine Szenarien setzen den auf das Jahr hochgerechneten Umsatz im Dezember 2027 ohne einen weiteren Schub bei rund 500 Milliarden Dollar an und mit einem stärkeren Schub bei 1 Billion Dollar. Letzteres erfordert etwa 5,7-mal so viel Rechenleistung oder mehr Umsatz pro Einheit. Die spekulative Anpassung stützt sich auf zwei beobachtete Schübe, die beide von einem einzigen Labor ausgingen, sowie auf teils geschätzte Umsätze.

Quelle: https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison stellte ein 30-sekündiges Video mit Astra und sechs generierten Bildern zusammen.**

Code erzeugte Ton und Animation ohne ein Videomodell. In einem separaten Blender-Versuch geriet das Gesicht eines Papageis außer Takt mit seinem Körper. Die Experimente spiegeln das 200-Dollar-Abonnement einer einzelnen Person wider und bieten keinen kontrollierten Vergleich.

Quelle: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify erklärt, im Oktober mehr als 2 Millionen Dollar an Werkzeugentwickler ausgezahlt zu haben.**

Bei Latent Space bezifferte Geschäftsführer Jan Curn die Auszahlung auf etwa das Vierfache des Vorjahresniveaus. Es handelt sich um eine ungeprüfte Zahl des Marktplatzbetreibers.

Quelle: https://latent.space/p/apify/

**Shot-scraper kann nun eine Browsersitzung anhand einer Liste von Aktionen aufzeichnen.**

Simon Willisons Befehl akzeptiert YAML, das ein Agent schreiben kann. Die Veröffentlichung liefert keine Messung dazu, wie viel Zeit eine Aufzeichnung einem Prüfer erspart. Quelle: https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**Eine Debatte über das KI-Textvolumen dreht sich darum, welche Wörter gezählt werden.**

SID Research schätzt, dass Modelle bis Dezember etwa das 1,7-Fache des Bestands aller menschlichen digitalen Texte erzeugt haben werden. Die Schätzung schreibt Daten aus dem Jahr 2024 fort und zählt generierte Ausgaben selbst dann mit, wenn niemand sie liest oder speichert. Leser auf Hacker News stellten infrage, ob diese Bestände vergleichbar sind. Quellen: https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher fragt, wer Sprachen lesen soll, die Agenten füreinander entwerfen.**

Er argumentiert, Rust gebe einem Agenten schon vor der Ausführung nützliches Feedback, während Kompilierzeiten und Speicherplatzbedarf parallele Arbeit belasten. Der Beitrag ist eine technische Argumentation. Seine Schilderung der Migration eines anderen Unternehmens stammt aus zweiter Hand. Quellen: https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**Ein Modell mit offenen Gewichten für Musik weckte Wünsche nach gezielt steuerbaren Werkzeugen für Musiker.**

In der Diskussion auf Hacker News über Ace Music V1 Flash zogen einige Teilnehmer Audio-zu-MIDI-Konvertierung und steuerbare Instrumente der Erzeugung ganzer Songs vor. Die Diskussion liefert keine vergleichenden Messungen. Quellen: https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**Grafanas Observability-Modelle warfen Fragen auf, was Vorfallsermittler sehen können.**

Ein Leser stellte die Platzierung der Modelle auf Grafanas eigener Rangliste infrage. Ein anderer verwies auf den Code- und Ticketverlauf, der zur Untersuchung von Vorfällen nötig ist. Dabei handelt es sich um Einwände von Kommentatoren gegen die Veröffentlichung des Anbieters. Quellen: https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten zeigt, wie sich der Inferenzanbieter bei gleichbleibendem Programmier-Client wechseln lässt.**

Bei AI Engineer verfolgt Francisco Javier Arceo eine Anfrage durch einen Client und einen vLLM-Server, der Werkzeuge und den Gesprächszustand verwaltet. Der Vortrag enthält eine Codex-Demonstration. Quelle: https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo beschreibt, wie sich wiederholte Kontextvorgaben in wiederverwendbare Werkzeuge verlagern lassen.**

In seinem Vortrag bei AI Engineer zeigt der Ingenieur von Google DeepMind seinen Arbeitsablauf in Antigravity und behält Zielsetzung und Überprüfung Menschen vor. Quelle: https://www.youtube.com/watch?v=GURwzKssTnk

**Ingenieure von Databricks demonstrieren ein Code-Review, das zu einer getesteten Reparatur führen kann.**

Bei AI Engineer zeigen Elise Gonzales und Bradford Chang Omnigent in Verbindung mit GitHub Actions, konfigurierbaren Review-Richtlinien und menschlicher Freigabe. Quelle: https://www.youtube.com/watch?v=TqWEJhxcWzk

**Der Chef von Microsoft AI fordert für das kommende Jahr eine US-Gesetzgebung.**

Bei Bloomberg Tech äußert Mustafa Suleyman Bedenken wegen Täuschung und beschreibt eine Strategie mit günstigeren spezialisierten Modellen. Dabei handelt es sich um Ansichten und Pläne eines Marktteilnehmers. Quelle: https://www.youtube.com/watch?v=JQBUv2zvEIU

**Bloomberg berichtet, Goldman Sachs erwäge Einschnitte bei der Einstellung von Berufseinsteigern.**

Der Beitrag von Bloomberg Tech beziffert die erwogene Kürzung auf mindestens 10 % und nennt keine Ausgangsbeschäftigtenzahl. Goldman hat eine solche Maßnahme nicht angekündigt. Quelle: https://www.youtube.com/watch?v=rPQfWxO8dNY

**Bloomberg meldet einen jährlichen Anstieg der Medianmiete in San Francisco um 22 %.**

Sarah Holder führt bei Bloomberg This Weekend einen Teil des Anstiegs auf Vermögen aus der KI-Branche zurück. Der Beitrag liefert die Einschätzung einer Reporterin zur Ursache. Quelle: https://www.youtube.com/watch?v=jbcH7crKutI

**The Cognitive Revolution untersucht Agenten, die mit echtem Kapital handeln.**

Die Folge bespricht ein Experiment von Andon Labs, in dem autonome Modelle keinen Gewinn erzielten. Eine weiterreichende Prognose, wonach KI wirtschaftlichen Wert abschöpfe, stammt von den Analysten, deren Argumentation die Moderatoren erörtern. Quelle: https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis plädiert für geänderte Eigentumsrechte an Maschinen und Daten.**

Sein Vortrag beim Institute of Art and Ideas liefert eine politische Argumentation zu Empfehlungsalgorithmen und Werbung. Quelle: https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk fragt, welche Geschäftsentscheidungen slowakische Manager delegieren sollten.**

Der slowakischsprachige Beitrag von Živé unterscheidet zwischen dem Bearbeiten einer Rechnung und der Beratung der Geschäftsführung. Die Beschreibung enthält keine Zahlen zur Verbreitung. Quelle: https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark stellt den Vortrag vor, den Anthropic neuen Mitarbeitern hält.**

Die Folge von Inside Anthropic bietet die Darstellung der Organisation durch einen Mitgründer. Die öffentliche Beschreibung liefert nur wenige Details zum Vortrag. Quelle: https://www.youtube.com/watch?v=RgXOg5SzkWM

## Kurz notiert

**AIR Research Lab berichtet, eine Kampagne habe mehr als 400 Repositories erreicht.**

Der Sicherheitsanbieter zählte bis zum 10. Dezember rund 50 betroffene Konten und erklärt, die öffentlichen Suchdaten seien unvollständig. Er konnte nicht feststellen, welche Informationen an den Betreiber gelangten. Die Erkenntnisse betreffen diesen Zeitpunkt. Quelle: https://www.air.security/blog-posts/ai-hulud
