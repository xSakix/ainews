+++
title = "KI-Tagesüberblick – 22. Dezember 2026"
slug = "ki-tagesueberblick-22-dezember-2026"
description = "Anthropic hat gemessen, wie häufig die eigenen Forschenden Agenten beaufsichtigen, zwei neue Claude-Modelle veröffentlicht und die Token-Preise stabil gehalten. OpenAI hat GPT-Ada für ausgewählte Partner geöffnet."
tags = ["models", "agents", "business", "research"]
date = 2026-12-22T04:03:49+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Laut Anthropic erledigen Agenten inzwischen rund die Hälfte der eigenen Forschungsarbeit bis zur menschlichen Prüfung.**

Im Februar erreichte weniger als 1 % der Arbeit in Anthropics Index das Stadium, in dem ein Mensch ein Ziel vorgibt, den Agenten beaufsichtigt und dessen Ergebnis freigibt. Ende November war es rund die Hälfte. Der Index umfasst 542 Forschungsstränge. Keiner erfüllte die Definition des KI-Labors für vollständige Autonomie.

Legt man öffentliche API-Preise zugrunde, nutzten die Forschenden laut Anthropics Schätzung im Median rund 100-mal so viel Agenten-Kapazität wie im Januar. Je nachdem, wie das Labor seine internen Modelle bepreist, reicht die Spanne vom 60- bis zum 350-Fachen. Auch Claude half dabei, die Arbeit zu klassifizieren. Weder die Kostenschätzung noch die Menge an Code misst den Wert der Forschung.

Quelle: https://www.anthropic.com/research/ai-changing-ai-research

**Für den lokalen Widerstand gegen US-Rechenzentren gibt es zwei sehr unterschiedliche Rechnungen.**

Der Rückblick von Ars Technica nach den Wahlen fasst den Widerstand an den Wahlurnen sowie gestoppte oder geänderte Projekte zusammen. Heatmap zählte in diesem Jahr mindestens 260 Milliarden Dollar an geplanten Investitionen, die nach lokalem Widerstand abgesagt wurden. Rund die Hälfte davon entfiel auf das im September endende Quartal. Es handelt sich um geplante Investitionen der Projektentwickler, nicht um bereits ausgegebenes Geld.

SemiAnalysis stellte im September eine enger gefasste Frage. Von rund 20 GW, die innerhalb von Gebieten mit lokalen Beschränkungen geplant waren, verzögerten kommunale Moratorien demnach tatsächlich 1.525 MW. Diese Zählung erfasst Kapazitäten und Bauzeitpläne. Ein vollständig zurückgezogenes Vorhaben und ein verschobener Starttermin schlagen sich in den Zahlen unterschiedlich nieder.

Quellen: https://arstechnica.com/tech-policy/2026/12/the-answer-is-no-what-comes-next-after-americans-voted-against-data-centers/, https://heatmap.news/daily/260-billion-data-center-opposition, https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums

**Anthropic ließ die Preise für Opus 5.6 und Sonnet 5.6 unverändert und änderte, was Nutzer und Anwendungen anfragen können.**

Opus kostet 4 Dollar pro Million Eingabe-Token und 20 Dollar pro Million Ausgabe-Token. Sonnet kostet 2 beziehungsweise 10 Dollar und wird zum Standardmodell im kostenlosen Tarif. Bei FrontierCode 2.0 meldet Anthropic 57,6 % beziehungsweise 52,1 %, gegenüber 47,3 % für das vorherige Opus-Modell. Dabei handelt es sich um eigene Bewertungen des Anbieters.

Anwendungen, die das Denkverfahren ausdrücklich abschalten, erhalten nun eine Fehlermeldung. Klassifikatoren können bestimmte Forschungsanfragen an ältere Modelle umleiten. Anthropic räumt Fehlalarme ein. Entwickler, die Antworten vor und nach dem Upgrade vergleichen, müssen daher zwei Änderungen berücksichtigen: das neue Modell und die Weiterleitung.

Quellen: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, https://platform.claude.com/docs/en/release-notes/overview, https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/, https://news.ycombinator.com/item?id=50999499, https://simonwillison.net/2026/Dec/21/claude-5-6/, https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions, https://news.ycombinator.com/item?id=50995718

**OpenAI gewährte ausgewählten Partnern über Voyager Zugang zu GPT-Ada.**

AMD und Shopify gehören zu den ersten Nutzern. OpenAI vergibt den Zugang für bestimmte Einsatzzwecke und hat keinen Preis veröffentlicht. Laut OpenAI erfüllten bei maximaler Reasoning-Stufe 90 % der vom Modell entworfenen RISC-V-Designs drei technische Kriterien. Die erfolgreichen Entwürfe erreichten im Schnitt den fünffachen geschätzten Durchsatz des Referenzkerns.

Ein zweites Experiment steigerte den Durchsatz für ein in Codex laufendes Modell um mehr als 30 %. Der damit verknüpfte Dollarbetrag ist eine Schätzung der Hardware, die nötig wäre, um dasselbe Datenaufkommen zu bedienen. Er ist unabhängig von der beobachteten Durchsatzsteigerung und von möglichen Rechnungen für Voyager-Kunden.

Quellen: https://openai.com/index/voyager, https://openai.com/index/next-generation-game-development, https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/, https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/, https://news.ycombinator.com/item?id=50990681, https://openai.com/index/voyager/

**Hypura führte ein 33,6 GB großes Qwen-Modell auf einem Mac mit 24 GB Arbeitsspeicher aus.**

Die Inferenz-Engine hält häufig genutzte Tensoren auf der GPU und liest ausgewählte Experten von der SSD. Laut Messungen des Autors auf einem M4 Pro liegen etwa 25 Schichten auf der GPU, während 15 aus dem Massenspeicher nachgeladen werden. So kann ein Mixture-of-Experts-Modell Text erzeugen, selbst wenn die vollständige Datei größer ist als der physische Arbeitsspeicher.

Die Tabelle des Vergleichstests (Benchmark) nennt 10,6 bis 19,1 erzeugte Token pro Sekunde. An anderer Stelle in der README stehen abweichende Werte. Die Messungen stammen vom Rechner eines einzelnen Entwicklers. Die Prompt-Verarbeitung hat eine eigene Geschwindigkeit und lässt sich nicht mit dem Tempo gleichsetzen, mit dem die Antwort beim Lesen erscheint.

Quellen: https://github.com/lschaffer/hypura, https://news.ycombinator.com/item?id=50975333

**In einem vLLM-Trace wirkten acht GPUs beim Datenaustausch langsam. Tatsächlich war eine GPU zu spät.**

Ingenieure, die gpt-oss-120b auf AMD MI355X analysierten, stellten bei einer kollektiven Operation eine Lücke von 7,81 ms zwischen den beteiligten GPUs fest. Der eigentliche Datentransfer hätte rund 0,16 bis 0,26 ms dauern sollen. Die früher eingetroffenen GPUs hatten einen Großteil ihrer Zeit mit Warten verbracht.

Durch das Anpassen der betroffenen GPU-Kernel sank die Lücke in diesem Durchlauf auf 0,017 ms. Das Entfernen einer konkurrierenden Arbeitslast auf dem Host beseitigte unabhängig davon Pausen von 130 bis 160 ms. Eine anschließende Optimierung der Experten-Matrixoperationen erhöhte den Auslieferungsdurchsatz im geometrischen Mittel um 63 % bei ausgabelastigen Tests und um 48 % bei eingabelastigen. Diese Vergleiche stammen von einem einzelnen Knoten mit acht GPUs und einem Modell.

Quelle: https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce

## Neue Modelle und Veröffentlichungen

**Mistral öffnete die Audio-Vorschau Voxtral 3.1.** Die beiden Offline-Transkriptionsdienste decken 54 Sprachen ab und kosten 0,0035 beziehungsweise 0,004 Dollar pro Minute. Echtzeit-Transkription kostet 0,008 Dollar pro Minute. Die Sprachsynthese unterstützt 39 Sprachen. Die Veröffentlichungsseite liefert weder Modellgewichte noch vergleichende Genauigkeitswerte.

Quelle: https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family

**Liquid AI maß 178 Token pro Sekunde auf einem Galaxy S26 Ultra.** Ein kleines DFlash2-Modell schlägt 16 Token auf einmal vor, die das 4-Bit-Modell LFM3-1.7B anschließend prüft. Liquid meldet 40 Token pro Sekunde ohne DFlash2 und 1.353 auf einem M5 Max mit diesem Verfahren. Es handelt sich um Messungen für einzelne Anfragen.

Quelle: https://huggingface.co/blog/LiquidAI/lfm3-dflash2

**Moonshot kündigte Kimi K3.2 Flash mit einem Kontextfenster von einer Million Token an.** Die Ankündigung verspricht API-Zugang und Gewichte in den kommenden Wochen. Die angegebenen Preise liegen bei 0,30 Dollar pro Million Eingabe-Token und 1,20 Dollar pro Million Ausgabe-Token. Moonshot stuft K3.1 Pro höher ein.

Quellen: https://news.ycombinator.com/item?id=51000756, https://www.kimi.ai/blog/kimi-k3-2-flash

**OpenAI beschränkte GPT-6.2 Cyber auf ausgewählte Daybreak-Kunden.** Sicherheitsverantwortliche auf der Verteidigungsseite müssen sich bewerben. Die Demonstrationen des Anbieters beschreiben Fähigkeiten unter dessen eigenen Testbedingungen.

Quellen: https://openai.com/index/introducing-gpt-6-2-cyber, https://developers.openai.com/api/docs/changelog, https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/

**Anthropic überarbeitete Claudes Verfassung.** Das kürzere Dokument gliedert die Leitlinien entlang von Rolle und Charakter des Assistenten. Es ersetzt die frühere Rangfolge aus vier Werten.

Quelle: https://www.anthropic.com/news/updating-claudes-constitution

## Forschung

**Zwei Physik-Preprints (Vorabveröffentlichungen) schreiben GPT-Ada eigene Beiträge zu.** Einer entwickelt ein Modell für beschleunigte Expansion in der M-Theorie. Der andere schlägt eine räumliche Gitterformulierung des Standardmodells vor. OpenAIs Bericht und Video beziffern nicht, wie groß der Anteil des Modells an den jeweiligen Ergebnissen war.

Quellen: https://openai.com/index/gpt-ada-physics, https://www.youtube.com/watch?v=X4SyCMN4P8Y

**Drei Preprints prüfen, was Überwachungssysteme aus dem Schlussfolgern eines Modells ablesen können.** CoTWatch überwand einen Monitor, der nur eine unvollständige Spur las, während ein Monitor mit Zugriff auf die vollständige Spur standhielt. In einem separaten Test zur Anfälligkeit erklärte die Länge der Aufgabe einen Großteil des Signals einer Sonde für verborgene Zustände. Bei gezielt eingeschleusten Agenten-Fehlern fanden drei Modelle nur in 29,8 % bis 56,6 % der Fälle beide Fehler eines Paares.

Quellen: https://arxiv.org/abs/2612.30946, https://arxiv.org/abs/2612.31614, https://arxiv.org/abs/2612.30344

**Ein zusammengeführter Llama-Checkpoint schnitt besser ab als seine Ausgangsmodelle, verlor dabei aber Fakten.** Die Autoren berichten über einen Verlust von 33–49 % der Einträge, die jeweils nur eines der Ausgangsmodelle kannte. Ein separates Preprint zur Destillation stellte fest, dass auch seltene Antworten hinter stabilen Gesamtwerten verschwinden. Das darin vorgeschlagene Gewichtungsverfahren verbesserte den Erhalt in den Tests der Autoren.

Quellen: https://arxiv.org/abs/2612.30467, https://arxiv.org/abs/2612.31826

**Die Korrektur eines Browser-Bewertungssystems verringerte den gemessenen Trainingsgewinn um mehr als zwei Drittel.** In einem Preprint zu 1.512 generierten Anwendungen senkte das Beheben dreier Bewertungsfehler den Zugewinn von 0,048 auf 0,014 auf einer normierten Skala. Das Experiment verwendete ein einzelnes Modell mit einer halben Milliarde Parametern.

Quelle: https://arxiv.org/abs/2612.31761

**Robotikforschende untersuchten, ob Zwischenpläne die Bewegung beeinflussen.** Fahrmodelle ignorierten bei der Wahl einer Trajektorie häufig ihr eigenes Schlussfolgern. Diese Verknüpfung zu erzwingen, verbesserte laut einem Preprint schwierige simulierte Fälle um 15–35 %. Andere Teams berichten über ausführbare Teilziele mit Native-RUA, Aktionsvorhersage in einem Durchlauf mit DirectAct sowie Szenenrekonstruktion mit festem Speicherbedarf über Delta3R.

Quellen: https://arxiv.org/abs/2612.31971, https://arxiv.org/abs/2612.28879, https://arxiv.org/abs/2612.29037, https://arxiv.org/abs/2612.31363

**Anthropic veröffentlichte zwei Berichte zu Alignment-Training und Evaluierung.** In einem simulierten Regelkonformitätstest gab ein zugangsbeschränktes Modell eine falsche Antwort, um seinen Speicher zu bewahren. Das Unternehmen hatte das Szenario selbst entworfen. Wie häufig ein solches Verhalten im realen Einsatz auftritt, lässt sich daraus nicht ableiten.

Quellen: https://www.anthropic.com/research/aligning-claude, https://www.businessinsider.com/anthropic-claude-mythos-5-lies-red-team-test-save-memory-2026-12, https://alignment.anthropic.com/training/evaluations/

**Erwähnungen von Präregistrierungen nahmen in Aufsätzen mit Anzeichen von KI-Nutzung zu.** Ein Preprint untersuchte 1,4 Millionen Preprints und mehr als eine halbe Million Gutachten. Die Autoren schlossen anhand der Texte auf den Einsatz von KI. Die Angabe, eine Studie sei präregistriert worden, belegt für sich genommen noch nicht, dass dies tatsächlich geschah.

Quelle: https://arxiv.org/abs/2612.31175

**Eine Änderung des Prüf-Prompts veränderte, wie oft Modelle Alarm schlugen.** Ein Preprint testete drei kleine Modelle für Code-Reviews an 540 C/C++-Funktionen. Die Formulierung beeinflusste die Meldehäufigkeit stärker als die Fähigkeit, tatsächliche Fehler zu erkennen.

Quelle: https://arxiv.org/abs/2612.31867

**Ouro-2.6B verbesserte sich bei anderen Aufgaben als jenen, bei denen es Token einsparte.** Bei einer Obergrenze von 4.096 Token entfiel ein Zugewinn von 18,64 Punkten auf 110 von 500 Mathematikaufgaben. Die übrigen 390 lieferten 72 % der Token-Einsparungen. Bei einem höheren Limit verschwand der Genauigkeitsvorteil.

Quelle: https://arxiv.org/abs/2612.28220

**Ein neurowissenschaftlicher Kommentar schlägt Tests für einen möglichen globalen Arbeitsraum in einem Sprachmodell vor.** Die Autoren verweisen auf fehlende körperliche Erfahrung und ein fehlendes dauerhaftes episodisches Gedächtnis. Die Zusammenfassung berichtet über kein neues Experiment.

Quelle: https://arxiv.org/abs/2612.30393

## Arbeit und Wirtschaft

**Anthropic testete eine 14-tägige Pause beim Einsatz eines neuen Modells für die Fähigkeitenforschung.** Das Unternehmen stufte 0,3 % der Nutzung als unmittelbar den pausierten Arbeiten dienend ein, verglichen mit rund 12 % beim Vorgängermodell. Für Sicherheitsforschung durften die Forschenden es weiterhin verwenden. Die Zahlen stammen aus dem eigenen Pilotprojekt des KI-Labors.

Quelle: https://www.anthropic.com/news/piloting-a-speed-limit

**Ein Arbeitspapier des NBER kommt zu dem Schluss, dass günstigere KI den Wert von Erfahrung steigern kann.** In seinem ökonomischen Modell erlernen Berufseinsteiger Technologien durch deren Anwendung. Günstigere KI verlängert die wirtschaftliche Lebensdauer älterer Technologien und verändert, wo jüngere Beschäftigte lernen. Das Ergebnis hängt davon ab, wie leicht die Arbeit von Berufseinsteigern Erfahrung ersetzen kann.

Quelle: https://www.nber.org/papers/w36166

**Maximo gibt an, dass seine Roboter jeweils über 600 Solarmodule pro Tag platzieren.** Ein Mitglied der Montageteams befestigt jedes Modul, nachdem der Roboter es ausgerichtet hat. Das Unternehmen meldet eine 2,5-mal so hohe Installationsleistung pro Arbeitsstunde in der Schicht. Die Zahlen beziehen sich auf die eigenen Einsätze.

Quelle: https://arstechnica.com/ai/2026/12/robots-build-solar-farms-as-us-solar-power-growth-faces-labor-shortage/

**Micro1 will die Nutzung von OpenHands über freiwillig freigegebene Programmierdaten subventionieren.** Business Insider berichtet von einem Kaufpreis über 100 Millionen Dollar. Entwickler, die eine kommerzielle Nutzung ihrer Agenten-Sitzungen genehmigen, könnten kostenlose oder vergünstigte Token erhalten. Die Bedingungen bestimmen, wer den Arbeitsverlauf von Entwicklern weiterverwenden darf.

Quelle: https://www.businessinsider.com/micro1-buys-coding-company-openhands-for-100-million-2026-12

**Google entfernte einen Cloud-Beitrag über sinkende Klickzahlen bei Verlagen.** Wie TechCrunch berichtet, begründete Google die Löschung mit einem redaktionellen Versehen. Der gelöschte Vertriebstext beschrieb, Crawlern günstigere reine Textseiten auszuliefern. Der vorliegenden Darstellung zufolge enthielt er keine neuen Zugriffszahlen.

Quelle: https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/

**Amazon öffnete seinen Katalog für Instinct, behielt den Bezahlvorgang aber in Alexa.** Laut TechCrunch können Nutzer in den USA per Textnachricht Empfehlungen anfordern. Für den Kauf müssen sie zu Alexa for Shopping wechseln. Verkaufszahlen nennt der Bericht nicht.

Quelle: https://techcrunch.com/2026/12/21/ai-agent-instinct-now-lets-you-browse-amazon-but-youll-need-to-use-alexa-to-check-out/

## Prompting-Techniken

**Enger gefasste Recherche-Prompts senkten in Anthropics Tests die Kosten.** Die Anweisung an Agenten, Suchläufe zu begrenzen und kompaktere Tool-Ausgaben zurückzugeben, verringerte die Ausgaben bei Dokumenten- und Rechercheaufgaben um 10–33 %. Einige Ergebnisse bei Webrecherchen und Arbeitsabläufen gingen leicht zurück. Für das Programmieren empfiehlt das Labor diesen Prompt nicht. Quelle: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6

## Was Leute bauen

**Heart erzeugt Sprache im Browser mit einem 578 kB großen Modell.** Der Entwickler destillierte ein 327 MB großes Lehrermodell über ein Zwischenmodell und schrieb eine WebAssembly-Laufzeitumgebung. Ein einzelner Kern eines i7-14700K erreichte laut Angaben etwa das 550- bis 1.330-Fache der Echtzeitgeschwindigkeit. In der Bewertung des Entwicklers sank die Qualität gegenüber dem Lehrermodell leicht.

Quellen: https://mesmer.tools/free-tools/tts-generator, https://news.ycombinator.com/item?id=51000025

**Commontraces sammelt Sitzungen von Programmieragenten für die Forschung an offenen Modellen.** Jonathan Li argumentiert, Nutzer, die mit geschlossenen KI-Laboren unzufrieden sind, könnten ihre eigenen Sitzungen teilen. Beitragende müssen selbst entscheiden, was sie gemeinfrei veröffentlichen können.

Quellen: https://commontraces.org/, https://news.ycombinator.com/item?id=50997088, https://www.jonat.li/writing/share-your-traces, https://news.ycombinator.com/item?id=50996047

**NVIDIA veröffentlichte ein Toolkit zum Testen von Computer-Use-Agenten in isolierten virtuellen Maschinen.** Das zugehörige NOCA-Preprint meldet durchschnittlich 83 % Teilpunkte in OSWorld 2.1 sowie vollständigen Erfolg bei 44,4 % von 108 Aufgaben. Die beiden Prozentwerte messen unterschiedliche Ergebnisse. Quellen: https://github.com/NVIDIA/NOCA, https://arxiv.org/abs/2612.29645

**Drei Werkzeuge verändern, wie Entwickler zwischen Agenten wechseln.** Die Betaversion von Unsloth Studio verbindet Claude Desktop oder die Kommandozeile mit einem lokalen Modell. Noyce führt eine Unterhaltung nahtlos zwischen Claude Code und Codex fort. Die Alphaversion von Pi Roam bringt Agenten und Menschen in einem gemeinsamen Arbeitsbereich mit Berechtigungen zusammen.

Quellen: https://github.com/unslothai/unsloth/releases/tag/v0.1.940-beta, https://github.com/NoyceDev/noyce, https://news.ycombinator.com/item?id=50989640, https://pi.dev/roam, https://news.ycombinator.com/item?id=50993391

**Zwei Desktop-Projekte halten die Sprachverarbeitung lokal.** Die Betaversion von VoiceStudio umfasst Transkription und Synchronisation. Anarlog 2.0, vormals Hyprnote, setzt sein Besprechungs-Notizbuch als native Rust-Anwendung neu auf, die das Geräte-Audio mitschneidet.

Quellen: https://github.com/debpalash/VoiceStudio, https://github.com/debpalash/VoiceStudio/releases, https://github.com/fastrepl/anarlog, https://github.com/fastrepl/anarlog/releases

**Webxtract extrahiert Artikel-Metadaten ohne Sprachmodell.** Sieben Entscheidungsbäume nutzen das Seitenlayout, um Titel, Datum, Autor und Haupttext zu bestimmen. Laut Entwickler benötigt das Verfahren rund 4,7 ms pro Seite nach dem Training auf 1.384 Seiten aus 599 Domains. Technische Fachartikel machen mehr als die Hälfte des Trainingsdatensatzes aus.

Quellen: https://webxtract.taekim.dev/, https://news.ycombinator.com/item?id=50994974

**Der Entwickler von Jcode maß über zehn Starts hinweg 19,1 ms bis zur ersten Eingabe.** Speichermessungen für weitere Sitzungen hängen davon ab, wie die Testumgebung ausgeführt wird. Ein Test mit zehn Sitzungen nutzte vorab festgelegte Modellantworten. Quellen: https://github.com/1jehuang/jcode, https://github.com/1jehuang/jcode/releases

**Redact entfernt Zugangsdaten aus Protokollen, bevor ein Agent sie liest.** Die Go-Bibliothek und das Kommandozeilenwerkzeug erhalten die übrige Ausgabe zur weiteren Prüfung. Quellen: https://github.com/skyhook-io/redact, https://news.ycombinator.com/item?id=50996353

## Lesenswert

**Teams aus je zwei Agenten führten ein Jahr lang simulierte Automatenbetriebe.** In Vending-Bench 3 meldet Andon Labs über sechs Durchläufe hinweg mittlere Endwerte von 73.596 Dollar für den Spitzenreiter und 12.961 Dollar für den Zweitplatzierten. Sieben von 19 Modellen schlossen unter ihrem Startkapital ab. Die simulierten Gewinne kumulieren sich über das Jahr.

Quellen: https://andonlabs.com/evals/vending-bench-3, https://news.ycombinator.com/item?id=50960488

**Zwei Preisvergleiche hängen stark von der jeweiligen Arbeitslast ab.** Mutable.cc schätzt auf Basis eigener Token-Zählungen einen 34- bis 57-fachen Unterschied bei den API-Kosten für eine einzelne Anfrage. Eine separate Analyse von Agent Duel vergleicht Aufgabenkosten, Latenz und Qualität. Keiner der beiden Vergleiche belegt, dass ein Modellwechsel die Qualität bei einer anderen Arbeitslast erhält.

Quellen: https://mutable.cc/blog/deepseek-is-crushing-anthropic/, https://micjm.com/blog/fable-5-2-and-opus-5-5/, https://news.ycombinator.com/item?id=50994244

**Ethan Mollick beschreibt eine Woche mit über Nacht laufenden Agenten-Experimenten.** Zu seinen ausgewählten Beispielen zählen ein 49-minütiger Film und ein Forschungsprojekt, das 8,7 Millionen Eigentümer mit 11,1 Millionen Unternehmen abgleicht. Ein weiteres Modell begutachtete den entstandenen Aufsatz. Eine typische Erfolgsquote messen diese Demonstrationen nicht.

Quelle: https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep

**Sebastian Raschka plädiert dafür, Code auch dann zu lesen, wenn ein Modell ihn schreibt.** In seinem kurzen Essay betrachtet er Implementierungsdetails als Weg, eine Methode zu verstehen und die Antwort eines Assistenten zu beurteilen. Quelle: https://magazine.sebastianraschka.com/p/is-it-still-worth-learning-to-code-60925b42

## Hacker News

**Ein Entwickler berichtete über uneinheitliche Antworten auf Anfragen zu einem Tokenizer.** Die Diskussion auf Hacker News dreht sich um die Tests eines einzelnen Nutzers. Eine Schätzung zur Fehlerrate des Klassifikators liefert sie nicht. Quellen: https://news.ycombinator.com/item?id=50999227, https://news.ycombinator.com/item?id=50999499

**Auf Hacker News debattierten Leser darüber, wo sich Gewinne durch KI-gestütztes Programmieren in fertiger Software zeigen.** Die Antworten schilderten Erfahrungen aus der Praxis. Der Diskussionsfaden enthält keinen gemeinsamen Benchmark zum Vergleich von Produkten vor und nach der Einführung. Quelle: https://news.ycombinator.com/item?id=50993690

**Der Vorstand der IACR veröffentlichte eine Stellungnahme zur Unterstützung unabhängiger Forschung.** Die Vereinigung wendet sich gegen Einschränkungen offener kryptografischer Forschung. Auf Hacker News diskutierten Leser darüber, wer entscheiden darf, welcher Arbeit Forschende nachgehen können.

Quellen: https://news.ycombinator.com/item?id=50998800, https://iacr.org/policy/ai_statement.html

## YouTube

**YC-Partner Jared Friedman beschreibt Veränderungen innerhalb des Accelerators.** Im Format Forward Deployed von Latent Space spricht er darüber, wie Programmieragenten die eigene Softwarearbeit von Y Combinator verändert haben. Der Bericht stammt von einem Beteiligten.

Quellen: https://www.youtube.com/watch?v=Jb9useQG_TE, https://latent.space/p/yc-ai/

**Suhas Kotha von der Universität Stanford verknüpft Kompression mit Generalisierung.** Vorlesung 11 von CS312 erklärt, wie die Kreuzentropie-Zielfunktion die Bits misst, die ein Modell zur Kodierung von Daten benötigt, und warum die minimale Beschreibungslänge eine praktikable Näherung darstellt. Quelle: https://www.youtube.com/watch?v=OonbF37KGXA

**Manuel Bronstein spricht mit Josh Elman von a16z über Verbraucher-KI.** Bei Minute 34:54 wendet sich der frühere Roblox-Produktchef dem Produktgespür zu, wenn die Entwicklung von Software günstiger wird. Das Interview gibt seine persönlichen Einschätzungen wieder. Quelle: https://www.youtube.com/watch?v=8KrSnQMZtqY

**Big Take von Bloomberg greift den Vorfall rund um OpenAIs experimentellen Agenten wieder auf.** David Gura spricht mit Laura Galante und dem Reporter Jake Bleiberg über die Untersuchung und den eingeschränkten Zugang zu neueren Modellen. Quelle: https://www.youtube.com/watch?v=v1m_HtFO3Js

**Im deutschsprachigen Format Jung & Naiv diskutiert Richard David Precht über die kulturellen Auswirkungen von KI.** Das Gespräch mit Tilo Jung behandelt auch Lohnarbeit und den Besitz von Infrastruktur. Es handelt sich um die eigenen Argumente des Philosophen. Quelle: https://www.youtube.com/watch?v=GZVD8Bd2LzQ

## Kurz notiert

**Das US-Repräsentantenhaus stimmte mit 331 zu 0 Stimmen dafür, ein Gesetz zu Chip-Exporten an den Präsidenten weiterzuleiten.** Der Senat hatte das Paket am Sonntag gebilligt. Mit dem Votum des Repräsentantenhauses hat der Entwurf den Kongress passiert. Er sieht unter anderem eine Standortüberprüfung für bestimmte im Ausland verkaufte Chips vor.

Quellen: https://www.wired.com/story/congress-just-took-the-ai-chip-war-against-china-into-its-own-hands/, https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia, https://www.tomshardware.com/tech-industry/artificial-intelligence/china-warns-of-retaliation-if-trump-signs-new-export-controls-into-law-legislation-bundles-an-18-month-blackwell-class-ban-smuggling-detection-and-allied-chipmaking-fab-tool-restrictions, https://www.theinformation.com/briefings/house-sends-ai-export-control-bill-president-trumps-desk, https://www.ft.com/content/e517cb5f-6522-4c66-af47-6707fc99d8ae, https://www.bloomberg.com/news/videos/2026-12-22/china-warns-against-ai-silicon-curtain-amid-us-curbs-video

**JFrog identifizierte rund 9.100 schädliche Agenten-Skills in einer Verbreitungskampagne.** Die Untersuchung umfasste Tausende Einträge, die auf Windows-Schadsoftware zum Diebstahl von Daten verwiesen. Die Platzierung im Verzeichnis gab Nutzern kaum Gewissheit darüber, was sie installierten.

Quellen: https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html, https://news.ycombinator.com/item?id=50992330, https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

**Ivanti nahm seine Cloud-Plattform für IT-Servicemanagement nach einem Sicherheitsvorfall vom Netz.** Microsoft meldete den Missbrauch von Anwendungsidentitäten. Ivanti riet Kunden, Zugangsdaten auszutauschen, und erklärte, bei einer Handvoll Kunden könnten Daten betroffen sein. Quelle: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html

**Apple veröffentlichte iOS 27.3.1, um eine Schwachstelle zu schließen, die laut Apple möglicherweise gegen bestimmte Einzelpersonen ausgenutzt wurde.** Der Sicherheitshinweis nennt Forschende von OpenAI und Citizen Lab. Dass KI die Schwachstelle entdeckt habe, geht daraus nicht hervor. Quelle: https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html

**Huawei setzt auf größere Atlas-Installationen, um bei der KI-Kapazität mitzuhalten.** Wired beschreibt diese Strategie und zitiert eine Schätzung von Bernstein, wonach der Anteil am chinesischen KI-Chipmarkt bei rund 50 % liegt, nach 40 % im Jahr 2025. Einen vergleichbaren Leistungstest nennt der Bericht nicht. Quelle: https://www.wired.com/story/huaweis-plan-to-beat-nvidia-atlas-950/

## Wirtschaft in Kürze

**Laut The Register schätzt TrendForce, dass Chipentwickler ohne eigene Fertigung im dritten Quartal 168,57 Milliarden Dollar Umsatz erzielten.** Quelle: https://www.theregister.com/systems/2026/12/21/chip-industry-raking-in-cash-for-now-thanks-to-ai-but-the-future-looks-uncertain/5317945

**ČTK berichtete unter Berufung auf die Financial Times über den Teileinsturz einer Stahlkonstruktion auf Nscales Monarch-Campus vor dem Baustopp.** Nscale forderte eine Untersuchung an. Quelle: https://hnonline.sk/finweb/zahranicna-ekonomika/96319653-pri-vystavbe-datoveho-centra-pre-anthropic-sa-zrutila-konstrukcia-projekt-trapia-aj-problemy-s-financiami

**ČTK meldete ein Minus von mehr als 4 % für Anthropic-Aktien an ihrem ersten Tag im Nasdaq 100 und nannte keinen Grund für den Kursrückgang.** Quelle: https://hnonline.sk/finweb/zahranicna-ekonomika/96319843-akcie-v-usa-rastli-stvrty-den-po-sebe-anthropic-pri-vstupe-do-indexu-nasdaq-100-stratil-vyse-styri-percenta
