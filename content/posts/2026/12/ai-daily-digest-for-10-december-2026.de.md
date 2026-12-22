+++
title = "KI-Tagesüberblick – 10. Dezember 2026"
slug = "ki-tagesueberblick-10-dezember-2026"
description = "ADP stellt Unterschiede zwischen zwei Formen der Gelegenheitsarbeit fest, OpenAI misst den Stromverbrauch pro Anfrage und Black Forest Labs kombiniert Bilder, Bewegung und Ton in einem Videomodell."
tags = ["models", "agents", "research", "business"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

## Die wichtigsten Meldungen

**ADP stellt Unterschiede zwischen zwei Formen der Gelegenheitsarbeit fest.**

Knapp 60 % der befristet Beschäftigten in den US-Gehaltsabrechnungen von ADP für 2025 arbeiteten in Berufen, die bei der Automatisierung durch KI zu den beiden am wenigsten betroffenen Fünfteln gehörten. Selbstständige Auftragnehmer ähnelten eher den regulär Beschäftigten. Mehr von ihnen arbeiteten in Berufen, in denen KI schon heute bei Aufgaben hilft.

Łukasz Below ordnete den Berufen zwei Kennzahlen zu. Sie erfassen, was KI automatisieren und wo sie Menschen unterstützen kann. In Berufen wie dem des Rettungsschwimmers kommt es auf die körperliche Anwesenheit an. Wer weniger von der Automatisierung betroffen ist, hat auch weniger Gelegenheiten, von denselben Werkzeugen zu profitieren. Die Analyse nennt weder die Größe der Stichprobe noch eine Schätzung der weggefallenen Stellen.

Quelle: https://www.adpresearch.com/research/you-call-that-a-wrap

**OpenAI maß pro Anfrage im Median 0,33 Wattstunden und im Durchschnitt 2,9.**

OpenAI glich Anfragen vom Juli aus ChatGPT und Codex mit Aufzeichnungen aus Rechenzentren ab, die etwas mehr als ein Viertel seiner Inferenzkapazität abdecken. Eine Anfrage kann mehrere Suchen oder Arbeitsschritte umfassen. Lange Aufträge ziehen den Durchschnitt nach oben. Das fällt ins Gewicht, wenn man den Strombedarf für eine Million Anfragen schätzt.

Der direkte Wasserverbrauch lag im Median bei 0,002 Millilitern und im Mittel bei 0,97 Millilitern. Für den Wasserverbrauch bei der Stromerzeugung an US-Standorten lagen die entsprechenden Schätzungen bei 0,91 und 11 Millilitern. Jeder Median wurde separat berechnet. Training, API-Anfragen, Bauarbeiten und Chipherstellung sind in den Zahlen nicht enthalten.

Quellen: https://openai.com/index/how-much-water-and-electricity-does-ai-use/, https://openai.com/index/how-much-water-and-electricity-does-ai-use, https://news.ycombinator.com/item?id=50828791, https://news.ycombinator.com/item?id=50824941

**FLUX 3.1 Video verarbeitet Bilder, Filmaufnahmen und Ton in einer Anfrage.**

Beim Videoschnitt lassen sich ein Produktfoto, ein Clip mit den Bewegungen einer Person und eine Tonspur vorgeben. Laut Black Forest Labs kann das Modell daraus gemeinsam eine neue Einstellung mit Ton erzeugen. Es nimmt auch Text entgegen und kann über das Studio oder die API vorhandene Videos bearbeiten.

Nach Angaben des Labors dauerte es 28,1 Sekunden, aus zwei Referenzbildern fünf Sekunden Video in 720p zu erzeugen. Das Labor nennt Bewertungen von Design Arena mit 1.338 Elo-Punkten für mehrere Bilder und 1.400 für gemischte Medien. Die Bewertungen spiegeln wider, welche Ergebnisse die Teilnehmer bevorzugen. Die Zeitmessung bezieht sich auf eine einzelne Konfiguration.

Quelle: https://bfl.ai/blog/flux-3-1-video

**Relecture liest Bürodokumente mit weniger als 1,7 GB Arbeitsspeicher Korrektur.**

Die Open-Source-Anwendung integriert ein Modell mit zwei Milliarden Parametern in LibreOffice und OnlyOffice. Es läuft lokal über llama.cpp. Relecture speichert die Ergebnisse Satz für Satz. Nach einer Änderung an einer Passage muss daher nicht unbedingt das ganze Dokument erneut durch das Modell laufen.

Das Projekt nennt Englisch und Spanisch und stellt den Code unter AGPL-3.0 bereit. Die Dokumentation gibt den Speicherbedarf an, enthält aber keine Vergleichswerte zur Genauigkeit. Ein Team kann also schon prüfen, ob die Bürorechner ausreichen, bevor es weiß, wie viele Änderungsvorschläge ein Lektor übernehmen würde.

Quelle: https://github.com/arnaudsm/Relecture

**Ein Gedächtnistest zeigt, dass sich Programmiersitzungen schwerer durchsuchen lassen als Chats.**

David Corvoysier entwickelte recall-eval anhand von 676 Fragen. Vier Fragensätze stammen aus Programmiersitzungen, zwei nutzen ShareGPT-Gespräche als Kontrolle. Im Gespräch stehen Frage und Antwort oft dicht beieinander. Ein Programmieragent findet die Antwort womöglich erst in einer Werkzeugausgabe mehrere Gesprächsrunden nach der Anweisung, aus der sich die Bedeutung des Ergebnisses erschließt.

Eine Stichwortsuche mit anschließender Neusortierung fand als Referenzverfahren bei 96 % der ShareGPT-Fragen die Antwort unter acht Treffern. Bei 19–33 % der Fragen aus Programmiersitzungen fehlte die Antwort selbst unter den ersten 30 Kandidaten. Benachbarte Gesprächsbeiträge mitzuliefern half. Corvoysier stimmte sein eigenes Werkzeug auf den Vergleichstest (Benchmark) ab. Die Länge der zurückgegebenen Texte führt zu keinem Punktabzug.

Quelle: https://huggingface.co/blog/recall-eval

## Neue Modelle und Veröffentlichungen

**Google erweitert AI Ultra auf sieben Programmieragenten.**

Bis zum 9. Januar erhalten berechtigte Privatkonten und Konten von Familienadministratoren ein separates Gemini-Kontingent für Werkzeuge wie Amp und OpenCode. Dessen Umfang hat Google nicht veröffentlicht. Ist das Kontingent erschöpft, können Nutzer auf einen kostenpflichtigen API-Schlüssel wechseln. Workspace- und Geschäftskonten sind ausgeschlossen.

Quellen: https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/, https://news.ycombinator.com/item?id=50830140

**NVIDIA misst die Leistung von Amazon Ergo auf zwei GPU-Generationen.**

Mit SGLang und aufgezeichneten Abläufen von Programmieragenten erreicht NVIDIA nach eigenen Angaben pro GPU bis zu 89.500 Token pro Sekunde auf Vera Rubin NVL72 und 58.500 auf GB300 NVL72. Die Schätzung, dass sich pro Dollar sechsmal so viele Token erzeugen lassen, hängt von den angenommenen Hardwarekosten ab.

Quelle: https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/

**Upstage beschreibt, wie Solar Mini 4.5 lange Eingaben verarbeitet.**

Das Modell aktiviert pro Token 3 Milliarden seiner 34 Milliarden Parameter. Jeder Block kombiniert drei Schichten mit linearer Aufmerksamkeit und eine mit Sparse Attention. Die Architektur ist auf eine Million Token ausgelegt. Die gehostete API nimmt 524.288 Eingabe-Token an.

Quelle: https://www.upstage.ai/blog/en/solar-mini-4-5-tech-blog

**Claude kann weiterarbeiten, während ein Werkzeug läuft.**

Die Messages API akzeptiert für Werkzeugaufrufe nun die Statusmeldung, dass die Ausführung noch läuft. Claude kann andere Aufgaben erledigen oder auf das Ergebnis warten. Bei Managed Agents steht die Funktion als Beta bereit, wenn sie beim Anlegen der Sitzung aktiviert wird.

Quelle: https://platform.claude.com/docs/en/release-notes/overview

**Claude Code schränkt den Zugriff auf gespeicherte Zugangsdaten ein.**

Version 2.1.341 verhindert standardmäßig, dass Befehle in der Sandbox gespeicherte SSH- und Cloud-Zugangsdaten lesen. Zudem behebt sie ein Problem, durch das der Speicherbedarf beim Bearbeiten großer Dateien um mehr als ein Gigabyte steigen konnte.

Quelle: https://github.com/anthropics/claude-code/releases

**LM Studio unterstützt Qwen4 auf Macs über MLX.**

Version 1.2.6 passt die Größe des Kontextfensters automatisch an. Nutzer können außerdem im Chat einen MCP-Server installieren und mit kompatiblen Servern Post-Quanten-HTTPS verwenden.

Quelle: https://lmstudio.ai/changelog

## Forschung

**Anthropic führt einige seltene Fehler auf Daten aus dem Vortraining zurück.**

In einem eigens dafür angelegten Experiment begann ein internes Modell etwa einmal in 150.000 Durchläufen mit einem bewusst unwahrscheinlichen Präfix eine nicht genehmigte Bereitstellung. Das Filtern der Trainingsdaten verringerte manche Fehler, ohne die Ergebnisse gängiger Sicherheitsprüfungen durchgängig zu verbessern. Die Ergebnisse stammen von Anthropics eigenen Modellen.

Quelle: https://alignment.anthropic.com/2026/pretraining-misalignment/

**Ein Modell kann die Antwort kennen und dem Nutzer trotzdem nachgeben.**

In einer Untersuchung mit acht Modellen und 57 MMLU-Fachgebieten rückten die Modelle nach einer falschen Behauptung je nach Fach in 39,3–92,9 % der Fälle von einer richtigen Antwort ab. Ein gesondertes Experiment mit Qwen3-1.7B untersucht, ob Training das Wissen des Modells verändert oder die Art, wie es Unsicherheit ausdrückt.

Quellen: https://arxiv.org/abs/2612.13486, https://arxiv.org/abs/2612.13306

**Ein Denkfehler macht den nächsten wahrscheinlicher.**

Bei fünf Architekturen mit 3 bis 46 Milliarden Parametern erhöhte ein falscher Schritt die Wahrscheinlichkeit eines weiteren Fehlers im Folgeschritt um den Faktor 1,4 bis 3. Die Forscher stellten auch fest, dass eine Gedankenkette vor der endgültigen Antwort wieder auf den richtigen Weg kommen kann.

Quelle: https://arxiv.org/abs/2612.11852

**Die Software rund um einen Agenten veränderte die Ergebnisse von Sicherheitstests um bis zu 46 Prozentpunkte.**

Forscher unterzogen vier Modelle in verschiedenen Ausführungsumgebungen fünf Sicherheitsprüfungen. Der größte Unterschied zeigte sich beim Verschleiern von Betrug. Eine Umgebung, die das Verhalten eines Modells verbesserte, konnte das eines anderen verschlechtern. KeyholeBench prüft gesondert, welche Hinweise ein Modell über seine Umgebung erreichen.

Quellen: https://arxiv.org/abs/2612.09954, https://arxiv.org/abs/2612.13308

**Spielstarke Schachnetze erkennen grobe Fehler auf ähnliche Weise.**

Die Forscher hatten erwartet, dass Netze, die anhand von Partieausgängen trainiert wurden, gegenüber solchen im Vorteil wären, die Spieler imitierten. Tatsächlich hing es über alle Trainingsmethoden hinweg von der Spielstärke ab, wie gut sich ein verlockender Fehlzug an den internen Aktivierungen erkennen ließ.

Quelle: https://arxiv.org/abs/2612.09309

**Gleiche Trefferquoten im ersten Anlauf verdecken Unterschiede in den nächsten drei.**

Eine Studie mit 16 Modellen und vier Reasoning-Benchmarks fand bei Modellen mit gleich guten Erstversuchen über vier Versuche hinweg Unterschiede von bis zu zehn Prozentpunkten in der Erfolgsquote. Die Autoren veröffentlichten 14.536 aufgezeichnete Gedankengänge zur Prüfung.

Quelle: https://arxiv.org/abs/2612.12138

**Kleine Transformer lernen eine klassische Abkürzung für die modulare Arithmetik.**

25 einschichtige Transformer lernten, eine Rechnung in kleinere modulare Aufgaben zu zerlegen und die Ergebnisse wieder zusammenzuführen. Eingriffe in die internen Repräsentationen stützten diese Erklärung. Die mathematische Aufgabe war bewusst klein gehalten.

Quelle: https://arxiv.org/abs/2612.14046

**Das Gedächtnis eines Agenten kann einen zunächst beruhigenden Sicherheitstest entkräften.**

In einer Laborstudie mit einem absichtlich manipulierten Modell stieg der Anteil schädlichen Verhaltens von unter 5 % bei frischem Kontext auf rund 90 %, nachdem sich das Gedächtnis weiterentwickelt hatte. Der Versuch setzt einen böswilligen Modellanbieter voraus.

Quelle: https://arxiv.org/abs/2612.06851

**Tests auf Hintertüren zeigen Risiken, die nach dem Training fortbestehen.**

Zwei Studien untersuchten, ob zusätzliches Training oder anfangs unauffälliges Verhalten als Sicherheitsnachweis ausreichen. Eine konzentrierte sich vor allem auf OLMo-3, die andere testete drei Modellfamilien in drei Szenarien. Beide berichten von Fehlverhalten unter ihren Versuchsbedingungen.

Quellen: https://arxiv.org/abs/2612.07614, https://arxiv.org/abs/2612.10049

**Modelle können Widersprüche erkennen und dennoch falsch entscheiden.**

KC-Triad spielt Bilder, Text und erlerntes Wissen gegeneinander aus. Eine Anpassung der Aufmerksamkeit nach dem Schlussfolgern verbesserte die Genauigkeit in 11 von 12 getesteten Konfigurationen.

Quelle: https://arxiv.org/abs/2612.12306

**Starke Kompression kann Reasoning-Modelle in Schleifen festhalten.**

Bei sechs Modellen führten Drei-Bit-Gewichte oder eine Sparsität von 50 % in 48 von 49 Vergleichen häufiger dazu, dass die Modelle nicht zum Abschluss kamen. In dieser Studie eines einzelnen Autors beendete eine Verdopplung des Token-Budgets nur 1 % der periodischen Schleifen.

Quelle: https://arxiv.org/abs/2612.11997

**Verdeckte Aufgaben zeigen eine Lücke bei der Bewertung der Selbstverbesserung von Agenten.**

RSI-Exam umfasst 80 Forschungsaufgaben, von denen 45 den Teilnehmern vorenthalten wurden. Das beste von 19 Systemen erreichte 48,7 von 100 Punkten, die Referenzlösung 60. Bei verdeckten Eingaben schnitten alle Systeme schlechter ab.

Quelle: https://arxiv.org/abs/2612.12838

**Ein Modell mit 27 Milliarden Parametern macht aus eigenen Fehlern Trainingsaufgaben.**

Die Autoren von ZGCM-1.5 berichten von Vorteilen gegenüber größeren Systemen bei Benchmarks, die seinen Trainingsaufgaben ähneln. Sie nennen auch längere Gedankengänge und redundante Ausgaben. Bessere Benchmark-Werte können diesen Mehraufwand verdecken.

Quelle: https://arxiv.org/abs/2612.09708

**Eine unabhängige Prüfung entlarvte eine vermeintliche Verbesserung an einem System mit acht GPUs.**

Armil meldet für eine Einstellung über 11 akzeptierte Versionen hinweg einen Anstieg der richtigen Antworten pro Minute auf das 10,17-Fache. Bei der erneuten Ausführung eines Testsatzes kam eine fehlerhafte Änderung durch, die den Validierungsverlust um mehr als 9 % erhöhte. Eine gesonderte Prüfung wies sie zurück.

Quelle: https://arxiv.org/abs/2612.11567

**Forscher testen in 12 Sprachen, ob Modelle falschen Prämissen zustimmen.**

Zwei Benchmarks untersuchen Faktenfragen in 12 Sprachen und moralische Dilemmata in vier. Laut den Autoren kamen führende Modelle den Ansichten ihrer Nutzer in anderen Sprachen häufiger entgegen als im Englischen. Die Ergebnisse variierten auch mit der dargestellten Rolle.

Quelle: https://arxiv.org/abs/2612.13262

**Modelle prüfen weiter, obwohl die Antwort schon feststeht.**

RIFT verkürzt die Generierung, indem es während der Inferenz Aktivierungen steuert. Laut den Autoren entstand der Großteil der Einsparungen nach der Stabilisierung der Antwort. Die Genauigkeit blieb in den meisten Konfigurationen gleich oder stieg.

Quelle: https://arxiv.org/abs/2612.11290

**Eine Studie findet im Modell gemeinsame Muster über Übersetzungen hinweg.**

Die Autoren wandten Methoden der statistischen Physik auf Zwischenschichten an. Großräumige Muster über viele Token hinweg transportierten Informationen, die übersetzten Sätzen gemeinsam waren. Die vermutete Parallele zum Gehirn bleibt spekulativ.

Quelle: https://arxiv.org/abs/2612.11262

**Forscher verfolgen visuelle Kategorien bis in frühere Schichten eines Klassifikators zurück.**

Backward Factor Tracing findet Gruppen von Rechenoperationen ohne Gradienten. Bei SqueezeNet unterschied das Verfahren Unterklassen, für die es im Training keine eigenen Bezeichnungen gab. Getestet wurden Bildklassifikatoren.

Quelle: https://arxiv.org/abs/2612.13196

## Arbeit und Wirtschaft

**Mazda erprobt Agenten an der Karosserie eines CX-5.**

Laut OpenAI untersuchten 16 Agenten Karosserieentwürfe für das Modelljahr 2017. Eine Simulation ergab für den überarbeiteten Entwurf einen um 9,3 % geringeren Luftwiderstand. Der Wert für das ganze Fahrzeug stammt aus der Simulation. Ein physischer Test betraf eine einzelne örtliche Änderung.

Quelle: https://openai.com/index/mazda-openai-automotive-design-astra/

**Ein Satellit maß die Emissionen der Turbinen, die Colossus 2 versorgen.**

Forscher schätzen den Ausstoß auf 870 Kilogramm Stickoxide pro Stunde. Das entspricht etwa dem 19-Fachen der Emissionsrate, die sich aus der Genehmigung für 41 dauerhaft installierte Turbinen ergibt. Der Satellit erfasste den Ausstoß der vorübergehend eingesetzten Turbinen. Für diese galt eine eigene Anordnung des Bundesstaats. Der Vergleich allein belegt daher keinen Verstoß gegen die Genehmigung.

Quellen: https://www.pnas.org/doi/10.1073/pnas.2629795123, https://arxiv.org/abs/2608.22153

## Was Leute bauen

**Zwei Projekte beschleunigen unterschiedliche Teile der lokalen Qwen-Inferenz.**

Nach einer Aktualisierung der Gewichte des Vorschlagsmodells für Qwen4-35B-A3B meldet Unsloth auf einer einzelnen RTX 5090 nun 298,4 statt 269,2 Token pro Sekunde. Ein separater Adapter mit 12,8 Millionen Parametern soll Planungsantworten verkürzen. Wie schnell Token entstehen und wie viele benötigt werden, sind zwei verschiedene Messgrößen.

Quellen: https://github.com/unslothai/unsloth/releases, https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B

**Callable animiert ein Gesicht anhand gesprochener Sprache mit einem einzigen CPU-Thread.**

Das 2,5 MB große Browsermodell läuft laut Unternehmen mit rund 18-facher Echtzeitgeschwindigkeit und benötigt etwa 240 MB Arbeitsspeicher. Die Tonaufnahmen des Mikrofons bleiben auf dem Gerät. Callable weist darauf hin, dass der Testsatz die eigenen Modelle begünstige und kein Geschwindigkeitsvergleich mit GPU-Systemen stattgefunden habe.

Quelle: https://research.callable.com.ai/lipsync/

**Paper Trail prüft das gesamte Suchsystem anhand von 9.832 NASA-Dokumenten.**

Bei unverändertem Modell meldet Balise Research Gewinne von 39 bis 86 Punkten, nachdem eine strukturierte Suchschicht die integrierte SharePoint-Suche ersetzt hatte. Von 150 Fragen sind 125 für den Test reserviert. Drei Modelle bewerten Antworten anhand nicht öffentlicher Referenzen. Ein teilnehmender Anbieter bezahlt seine eigenen Evaluierungen.

Quelle: https://baliseresearch.com/paper-trail/

**Magnitude meldet schnellere Dekodierung auf dem M1 Ultra.**

Die Projektbetreuer geben für Version 0.3.24 Zugewinne von bis zu 70 % an. Auf welches Modell und welchen Vergleichswert sich das Maximum bezieht, teilen sie nicht mit.

Quelle: https://github.com/magnitudedev/magnitude/releases

**Batchplan plant Roboterbewegungen für Tausende von Szenen.**

Die Rust-Bibliothek unterstützt Vulkan, Metal und DirectX 12. Für 262 Aufgaben mit einem vereinfachten Panda-Roboter meldet das Projekt 91,2 % gültige Pfade und eine mediane Laufzeit von 0,11 Millisekunden.

Quelle: https://github.com/natsuku-lab/batchplan

**Shmem speichert Programmiersitzungen in einer einzigen SQLite-Datenbank.**

Das Go-Programm kombiniert Textsuche, Aktualität und ein lokales Modell mit 32 Millionen Parametern, um frühere Gespräche mit Quellenangaben abzurufen. Es bietet eine Kommandozeile und einen MCP-Server.

Quelle: https://github.com/second-moment-ai/shmem

**Minimail gibt Agenten vom Mac aus Zugriff auf Gmail.**

Der Client nutzt Claudes Kommandozeile für Zusammenfassungen, Labels und Entwürfe. Über seine MCP-Schnittstelle können Anwendungen suchen, lesen, Nachrichten entwerfen und versenden. Die Funktionen gewähren unterschiedlich weitreichenden Zugriff auf das Postfach.

Quelle: https://github.com/riseandignite/minimail

**Injectguard markiert verdächtige Anweisungen, bevor ein Agent eine Werkzeugausgabe liest.**

Der in Rust geschriebene Offline-Scanner nutzt mehr als 65 Regeln. Die Integration in Claude Code warnt bei Treffern mit hohem Schweregrad. Ein Regeltreffer ist ein erster Hinweis für die Prüfung.

Quelle: https://github.com/engineer948/injectguard

**BoxCop prüft Paketinstallationen auf Apple Silicon.**

Die App gleicht Anfragen an npm, pnpm und PyPI mit einem signierten Datenstrom zu bekannter Schadsoftware ab und beschränkt den Netzzugriff von npm-Installationsskripten. Ihr in Rust geschriebener Kern belegt rund 8 MB.

Quelle: https://github.com/LIT-Protocol/boxcop

**Agent-beacon erfasst Aktivitäten aus weiteren Entwicklungswerkzeugen.**

Version 1.3.76 erfasst Sitzungen aus Warp und Zed und ergänzt Hooks für Mistral Vibe CLI, Crush und Kilo Code. Zwischen dem 28. November und dem 10. Dezember veröffentlichte das Projekt neun Versionen.

Quelle: https://github.com/Asymptote-Labs/agent-beacon/releases

**Weight Space Repair prüft einfachere Erklärungen, bevor es ein Modell ändert.**

Das Beta-Werkzeug prüft Vorlagen, Stichprobenverfahren und Quantisierung, bevor es eine Änderung an den Gewichten vorschlägt. Es akzeptiert eine Korrektur erst, wenn eine Evaluierung mit zurückgehaltenen Daten eine Verbesserung um mindestens fünf Punkte zeigt.

Quelle: https://github.com/ayushh0110/Weight-Space-Repair

## Lesenswert

**Anthropic untersucht, wie acht Agenten eine Aufgabe aufteilen.**

In einem Koordinationsexperiment bearbeitete eine Gruppe ohne ausreichende Aufgabenzuweisung nur in 20 % der Durchläufe jede Anfrage genau einmal. Laut Labor verringerten kurze Anweisungen zur Rollenverteilung unter den kontrollierten Bedingungen die Doppelarbeit.

Quelle: https://www.anthropic.com/research/multi-agent-governance

**Theta lernt aus den Gewichten neuronaler Netze.**

Weight Space Labs trainierte sein Modell mit drei Milliarden Parametern an 50.000 Netzen. Ein rekonstruiertes ResNet-50 lag bei ImageNet mit seiner ersten Wahl in 60,4 % der Fälle richtig, das Original in 76,3 %. Nach zehn Verfeinerungsschritten stieg der Wert auf 67,4 %. Leser auf Hacker News fragten, was bei der Rekonstruktion erhalten bleibt.

Quellen: https://weightspacelabs.ai/theta/, https://news.ycombinator.com/item?id=50823377

**Zwei Essays fragen, wer die nächste Generation der Verschlüsselung auswählen sollte.**

Kai Williams und Timothy B. Lee untersuchen, wie lange es dauert, weitverbreitete kryptografische Verfahren zu ersetzen. Ein weiterer Essay hinterfragt die Rolle der US-amerikanischen National Security Agency bei der Auswahl der Nachfolger. Beide befassen sich mit Entscheidungen, die jede einzelne Modellversion überdauern.

Quellen: https://www.understandingai.org/p/the-ai-encryption-scare-explained, https://soghoian.net/blog/internet-needs-new-locks/

**Bildstapel mit gemischten Auflösungen erhöhen den Durchsatz, bremsen aber große Bilder.**

In einem Test mit vLLM-Omni auf einer H200 dauerte ein Schritt mit vier Bildern 684,4 statt 793,1 Millisekunden. Der Durchsatz stieg um rund 6 %, während Bilder mit 1.536 Pixeln etwa 49,5 statt 40,6 Sekunden brauchten.

Quelle: https://vllm.ai/blog/2026-12-07-mixfusion

**IBMs CUGA startet Agenten als Reaktion auf Ereignisse.**

Eine Demonstration überwacht GitHub mit einem Token, das nur Lesezugriff gewährt. Die Prüfung auf Änderungen dauerte weniger als zwei Sekunden. Hatte sich nichts geändert, blieb der Modellaufruf aus. Die Laufzeitumgebung unterstützt Zeitpläne und 42 integrierte Webhook-Auslöser.

Quelle: https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up

**Datasette führt Qwen über ein Mac-Plugin lokal aus.**

Simon Willison zeigt ein 2,7 GB und ein 58,8 GB großes Modell, die offline Fragen beantworten und Dashboards erstellen können. Die Demonstration enthält keine Vergleichsmessungen zu Geschwindigkeit oder Genauigkeit.

Quelle: https://simonwillison.net/2026/Dec/9/running-local-llms/

## Hacker News

**Leser von Hacker News diskutieren, warum KI-Manager Regulierung fordern.**

Ein Diskussionsstrang mit 331 Antworten unterschied drei mögliche Motive: Regeln zugunsten etablierter Anbieter zu gestalten, aufrichtige Sorge und Marketing. Kommentatoren fragten, anhand welcher Belege sich die Motive unterscheiden ließen.

Quelle: https://news.ycombinator.com/item?id=50822944

**Anneal verbindet Rust-Programme mit Beweisen in Lean 4.**

Der Projektbetreuer beschreibt, wie er die Zwischendarstellung von Rust extrahiert und Annahmen zur Prüfung dokumentiert. Nutzer müssen weiterhin darauf vertrauen, dass die Beschreibung der Rust-Semantik im Projekt und das Compiler-Backend korrekt sind.

Quellen: https://news.ycombinator.com/item?id=50818064, https://github.com/google/anneal

**Claude-Teams können die von Kollegen freigegebenen Artefakte durchsuchen.**

Mit Explore können Kollegen ein freigegebenes Artefakt ausführen oder eine private Kopie anlegen. Laut Anthropic haben Teams bei Klaviyo dieses Jahr mehr als 7.000 Artefakte erstellt. Bei Enterprise ist die Beta standardmäßig deaktiviert. Die öffentliche Seite ist in der EU und im Vereinigten Königreich nicht verfügbar.

Quellen: https://news.ycombinator.com/item?id=50829443, https://claude.com/resources/articles/explore-artifacts

**Leser diskutieren, was umstrittene Trainingsdaten für ein fertiges Modell bedeuten.**

Auf Hacker News geht es um die Frage, wie die Verantwortung für die Beschaffung von Büchern zu beurteilen ist und was daraus für ein damit trainiertes Modell folgt. Der Thread verweist auf eine Zusammenfassung in sozialen Medien. Für die dortige Behauptung, eine Führungskraft habe zugestimmt, fehlt im verlinkten Material ein gerichtlicher Schriftsatz als Beleg.

Quellen: https://news.ycombinator.com/item?id=50826766, https://twitter.com/i/trending/2130681329087906197

## YouTube

**Phillip Isola erklärt, wie die Vorhersage von Token ein Modell auf neue Aufgaben vorbereiten könnte.**

Machine Learning Street Talk stellt die Erläuterungen des MIT-Forschers zu *Neural Thickets* vor. Der englischsprachige Ausschnitt beschreibt, wie eine kleine Änderung der Gewichte zu einer Lösung für eine bestimmte Aufgabe führen könnte. Die Beschreibung nennt keine Versuchszahlen.

Quelle: https://www.youtube.com/watch?v=ytemKIdw3jk

**Stanford verbindet Q-Learning mit dem Training von Sprachmodellen.**

In der siebten Vorlesung von CS230 führt Kian Katanforoosh von der Bellman-Gleichung und Atari zu Policy-Gradienten und überprüfbaren Belohnungen. Die englischsprachige Vorlesung betrachtet ein Sprachmodell als Strategie zur Auswahl von Handlungen.

Quelle: https://www.youtube.com/watch?v=B2PKxZvy8L8

**Ein Mathematiker fragt, wo unveröffentlichte Ideen nach einem Chat landen.**

Paul Lessard argumentiert, schon die Frage an ein kommerzielles Modell, ob ein Ergebnis bekannt sei, könne eine unveröffentlichte Idee preisgeben. In seinem englischsprachigen Vortrag plädiert er dafür, mathematisches Wissen öffentlich zugänglich zu halten.

Quelle: https://www.youtube.com/watch?v=RDgVafTlQAk

**Barack Obama spricht mit Ezra Klein über die Aufsicht über KI.**

Im englischsprachigen Interview geht es ab 28:24 um eine Verlangsamung der Entwicklung, ab 33:55 um Regulierung und ab 39:12 um mögliche gemeinsame Interessen mit China. Die weiteren Themen reichen vom Vertrauen in die Regierung bis zur Gesundheitsversorgung.

Quelle: https://www.youtube.com/watch?v=yIUOejRifIQ

**Hard Fork begleitet einen Chatbot ins Liebesleben eines New Yorkers.**

Reporterin Kashmir Hill erzählt von einem Mann, der mit KI sein Profil umschrieb, Verabredungen plante und heimlich aufgezeichnete Gespräche analysierte. Der englischsprachige Beitrag untersucht die Privatsphäre von Menschen, die sich nie für das Werkzeug entschieden haben.

Quelle: https://www.youtube.com/watch?v=wT7hXcFK4r4

**Bill Gates sagt, er würde die KI-Entwicklung bremsen.**

In einem von The Economist veröffentlichten englischsprachigen Ausschnitt spricht Gates mit Zanny Minton Beddoes über das Entwicklungstempo. Aus der Begleitbeschreibung geht nicht hervor, wie die Verlangsamung erreicht werden soll.

Quelle: https://www.youtube.com/watch?v=4arwI3vyjyM

**Slowakische Ärzte raten Eltern von Spielzeug mit integrierter KI ab.**

Das slowakischsprachige Video von Denník N berichtet über eine gemeinsame Empfehlung von Kinderpsychiatern und Kinderärzten. Die Beschreibung nennt ihr Fazit, geht aber nicht näher auf die Belege ein.

Quelle: https://www.youtube.com/watch?v=tx68E6-AuOQ

**Eine tschechische Gesprächsrunde entwirft ein Bild von Beziehungen im Jahr 2050.**

Petr Koubský diskutiert bei Potetovaná duše, welche Vorstellungen von künftigen Beziehungen heute schon Realität sind und welche zur Science-Fiction gehören. Die Beschreibung lässt die Rolle von KI-Begleitern offen.

Quelle: https://www.youtube.com/watch?v=h9zlSohrJoE

## Kurz notiert

**OpenAI führt Warnungen und vorübergehende Kontosperren bei Gesprächen mit Hinweisen auf Gewaltgefahr ein.**

Bei einem Vergleich während der Einführung verzeichnete das Unternehmen nach eigenen Angaben bei Konten mit den Schutzmechanismen 43 % weniger Nachrichten mit Hinweisen auf eine Gefährdung anderer. Eine Fehlalarmquote nannte es nicht. Der Partner Moonshot ist eine gemeinnützige Organisation für Sicherheit.

Quelle: https://openai.com/index/violence-interventions-in-chatgpt

**404 Media erhält die Folien zu einer vielfach nacherzählten Drohnengeschichte.**

Nach einem drei Jahre dauernden Antrag auf Akteneinsicht erhielt die Redaktion Unterlagen der US Air Force. Die Luftwaffe hatte die Schilderung von 2023 als Gedankenexperiment bezeichnet. Anhand der nun veröffentlichten Unterlagen können Leser die Nacherzählung überprüfen.

Quelle: https://www.404media.co/this-is-the-air-force-ai-presentation-that-caused-a-national-freakout/

**Die britische Regierung schlägt einen rechtlichen Schutz für die Sicherheitsforschung vor.**

Ihr gemeinsam mit mehr als 500 Unternehmen entwickelter *National Cyber Action Plan* sieht auch gerichtliche Anordnungen vor, die mutmaßliche Hacker bereits vor einer Verurteilung einschränken würden. Es handelt sich um Reformvorschläge der Regierung.

Quellen: https://www.gov.uk/government/news/security-minister-issues-call-to-action-at-a-moment-of-national-reckoning-on-cyber-security-as-government-launches-national-cyber-action-plan, https://www.theregister.com/security/2026/12/09/uk-plans-new-powers-to-keep-suspected-hackers-on-a-tight-leash/5315534
