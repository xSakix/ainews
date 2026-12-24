+++
title = "KI-Tagesüberblick – 16. Dezember 2026"
slug = "ki-tagesueberblick-16-dezember-2026"
description = "Anthropic misst eine wachsende Produktivitätslücke zwischen US-Branchen, GitHub ändert die Preise für Code-Reviews, und Google gibt Musikern Kontrolle über einzelne Teile eines Songs."
tags = ["research", "tools", "models", "projects"]
date = 2026-12-16T04:26:15+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Produktivitätswachstum beschleunigte sich in den am stärksten KI-exponierten Branchen um sechs Punkte stärker.**

Laut einem Vergleich von Anthropic vom 15. Dezember hat sich das jährliche Wachstum der US-Arbeitsproduktivität seit 2025 in dem Viertel der Branchen, das KI am stärksten ausgesetzt ist, um sechs Prozentpunkte stärker beschleunigt als in den übrigen. Relative Arbeitslosigkeit und Löhne zeigten keine vergleichbare Veränderung. Die Autoren können KI nicht von anderen Veränderungen in diesen Branchen isolieren, und das separate Panel, das über persönliche Produktivitätsgewinne berichtet, besteht aus Claude-Nutzern.

Die Autoren maßen die reale Wertschöpfung pro Arbeitsstunde in 63 US-Branchen bis zum zweiten Quartal 2026. Sie verglichen das jüngste Wachstum mit dem jeweiligen Branchentrend der Jahre 2020–24. Banken, Datenverarbeitung und Software zählten zu den am stärksten betroffenen Bereichen. Die Wahl eines früheren Ausgangspunkts für den Vergleich ergab eine geringere Abweichung vom Trend.

Quelle: https://www.anthropic.com/research/economic-index-december-2026-report

**GitHub senkt die Preise für automatische Adaptive-Reviews für 17 Tage und ändert im Januar die Standardeinstellung.**

GitHub erklärt, automatische Adaptive-Reviews, die zwischen dem 15. und 31. Dezember pazifischer Zeit ausgelöst werden, kosteten 30 % weniger. Adaptive kann innerhalb einer von Administratoren gesetzten Obergrenze zwischen Lite, Balanced und Max wählen. GitHub schätzt den typischen durchschnittlichen Credit-Verbrauch pro Review auf 0,25 Dollar, 1,50 Dollar beziehungsweise 10 Dollar, sodass die gewählte Aufwandstufe stärker ins Gewicht fällt als der zeitlich begrenzte Rabatt; manuelle Reviews und Reviews mit fest eingestelltem Aufwand sind davon ausgenommen. Am 14. Januar löst Adaptive Balanced als integrierte Standardeinstellung ab, jedoch nur dort, wo keine eigene Einstellung sie überschreibt.

Der Rabatt gilt bis zum 31. Dezember um 23:59 Uhr pazifischer Zeit. Jedes Review zeigt an, welche Stufe Copilot gewählt hat. Teams, die nach dem 14. Januar bei Balanced bleiben möchten, können diese Option ausdrücklich auswählen. Einstellungen, die während der Vorschau gespeichert wurden, können nun auch in Organisationen greifen, die Vorschaufunktionen deaktiviert hatten.

Quelle: https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/

**Google DeepMind startet Lyria 4 zum Bearbeiten bestehender Aufnahmen.**

Musiker können in Flow Music eine einzelne Instrumentalspur ändern oder Liedtexte übersetzen und dabei die ursprüngliche Melodie beibehalten. Google nennt 48 kHz Audio sowie Stücke mit einer Länge von 45 Sekunden bis etwa fünf Minuten. Die Gemini-API akzeptiert zum Start Instrumental-Uploads, während Gesangs-Uploads später folgen sollen. Die Vorschau in der Gemini-App steht berechtigten Ultra-Abonnenten offen und verzichtet zunächst auf Bearbeitungsfunktionen.

Die Veränderung beginnt noch vor dem ersten Ton. Laut Google erstellt das Modell einen Plan mit Zeitstempeln, der Instrumente, Tempo, Text und Übergänge für jeden Abschnitt festhält. Das Beispiel des Unternehmens kartiert ein 48 Sekunden langes Stück mit 92 Schlägen pro Minute. Wer den Refrain ändern möchte, kann das Modell gezielt auf diesen Teil des Arrangements verweisen und den Rest der Aufnahme unverändert lassen.

Quelle: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/

**OpenAI stellt die Self-Service-Feinabstimmung ein.**

Der 15. Dezember war der Stichtag für neue Trainingsaufträge sowie für den Abruf der Auftragsverläufe über API oder Dashboard; ursprünglich war der 6. Januar 2027 vorgesehen. Anwendungen können bestehende IDs feinabgestimmter Modelle weiterhin für die Inferenz aufrufen, bis das jeweilige Basismodell abgeschaltet wird. Nach Beschränkungen für Neukunden im Mai und für inaktive Kunden im Juli ist dies der endgültige Einschnitt.

Die Änderung trennt den Betrieb eines Modells von der Aufbewahrung seiner Trainingsdaten. Eine Anwendung kann ihr angepasstes Modell weiter betreiben, während der Entwickler den Zugriff auf die zugrunde liegenden Ereignisse und Checkpoint-Metriken verliert. Organisationsinhaber verlieren zudem die API-Funktionen zum Erteilen und Entziehen von Checkpoint-Zugriffsrechten über Projekte hinweg. Bereits erteilte Berechtigungen bleiben bestehen.

Quelle: https://developers.openai.com/api/docs/deprecations

**Drei Grafikkarten bedienen mehr Qwen-Nutzer, doch ein einzelnes Gespräch wird langsamer.**

QEngine 2.4.0, veröffentlicht am 15. Dezember, platziert eine Replik von Qwen4-35B-A3B auf zwei Karten und eine weitere auf der dritten, sofern jede Karte mindestens 22 GB Speicher bietet. Auf den drei RTX-3090-Karten des Maintainers lieferten 16 gleichzeitige Prompts und Antworten mit jeweils 256 Token insgesamt 2.123 Token pro Sekunde, gegenüber 1.820 in Version 2.3.0. Ein einzelnes Gespräch verlangsamte sich von 551–560 auf 459 Token pro Sekunde, weil es nur die auf zwei Karten laufende Replik nutzte.

Die Veröffentlichung geht einen Kompromiss für gemeinsam genutzte Rechner ein. Mit zwei Kopien des Modells kann ein zweiter Stapel von Anfragen auf der dritten Karte bearbeitet werden. Wer eine einzelne lange interaktive Sitzung führt, hat keinen zweiten Stapel, der dorthin geleitet werden könnte. Das Gesamtergebnis beschreibt einen Server mit einer Warteschlange kurzer Anfragen, vollständig gemessen auf der Hardware des Maintainers.

Quelle: https://github.com/bpx03/QEngine/releases/tag/v2.4.0

**Ein Arbeitgeber führte 60 % der Lieferzeit auf Integration zurück.**

In seinen Notizen vom 15. Dezember von einem Software-Retreat in Rishikesh berichtet Martin Fowler von einer sechsjährigen Messung eines Teilnehmers in einem Großunternehmen: Integrationsprobleme machten 60 % der Durchlaufzeit aus. Teilnehmer schilderten, wie sie Agenten nutzten, um Informationen aus angesammelten Berichten zu extrahieren, doch Daten ohne Herkunftsangabe blieben für andere Systeme nicht vertrauenswürdig. Der Bericht stammt aus einem Treffen unter der Chatham House Rule, und die Zahl bezieht sich auf einen einzelnen Arbeitgeber.

Fowler hält die Schilderung eines weiteren Teilnehmers über einen Vorstandsvorsitzenden fest, der Zeit darauf verwendete, Teams auf eine einheitliche Terminologie zu verpflichten. Das erleichterte die Integration ihrer Systeme. Ein Agent konnte zwar eine Zahl aus einem alten Bericht abrufen, doch das empfangende Team musste weiterhin wissen, woher die Zahl stammte und was ihr Urheber damit meinte.

Quelle: https://www.martinfowler.com/fragments/2026-12-15.html

## Neue Modelle und Veröffentlichungen

**Gemini CLI ändert seine Standard-Sandbox.** Version 0.74.0 liefert die gebündelte CLI auf Basis von Node 22 aus und verzichtet im Standard-Image auf globales npm und npx; für Workflows, die sie benötigen, gibt es eine Opt-in-Option. Dieselbe Version setzt ein Zeitlimit für die Websuche und stoppt erneute Versuche nach einem Abbruch. Google stellt ein Änderungsprotokoll bereit, nennt aber keinen gemessenen Effekt auf die Suchlatenz.

Quelle: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0

## Forschung

**Bewertungsmodelle erkennen vielversprechende Patches, ohne Ausführungszeit zu sparen.** Salesforce testete zwölf Sprachmodelle an 448 vorgeschlagenen Codeänderungen in 62 Optimierungsaufgaben. Elf Bewertungsmodelle unterschieden anhand eines Plans besser als der Zufall, doch das Ranken von fünf Alternativen verringerte in einer Nachstellung mit gemessenen Laufzeiten nicht die Zeit pro erfolgreicher Verbesserung. Die beiden stärksten Bewertungsmodelle verloren ihren Vorsprung gegenüber dem eigenen Prüfer des Agenten, sobald beide nur die erste Idee sahen.

Quelle: https://arxiv.org/abs/2612.21234

**Ein Modell kann einen Fehlversuch nutzen, ohne denselben Irrweg erneut einzuschlagen.** FLEx vergleicht die Bewertungen für das nächste Token mit und ohne den fehlgeschlagenen Versuch im Kontext. Über sechs Vergleichstests (Benchmarks) und acht Modelle hinweg erhöhte das Verfahren den Anteil der innerhalb von acht Versuchen gelösten Aufgaben um 3,3 Prozentpunkte gegenüber neuen unabhängigen Versuchen und um 11,5 Punkte gegenüber aufeinanderfolgenden Wiederholungen. Voraussetzung sind Zugriff auf Token-Bewertungen und eine Möglichkeit, fehlgeschlagene Versuche zu erkennen.

Quelle: https://arxiv.org/abs/2612.21487

**Sich zu merken, wo Objekte waren, hilft bei Fragen nach deren Verschwinden aus dem Bild.** LiveSpace erstellt aus einem Video eine dauerhafte räumliche Karte und ruft zu jeder Frage passende Beobachtungen ab. Gegenüber der Online-Baseline Qwen3.5-9B der Autoren stieg die Genauigkeit um 5,5 Prozentpunkte auf UCS-Bench und um 7,9 Punkte auf OVO-S-Bench, während die mittlere Zeit bis zu einer vollständigen Antwort von 0,47 auf 1,25 Sekunden beziehungsweise von 0,35 auf 0,98 Sekunden zunahm.

Quelle: https://arxiv.org/abs/2612.18693

**LoopServe plant Rechenarbeit innerhalb jedes erzeugten Tokens für Modelle, die denselben Netzwerkblock wiederholt anwenden.** Bei vier solchen Schleifenmodellen verarbeitete das System bei gleicher Latenz und identischen adaptiven Kriterien die doppelte Anfragerate von loop-sglang – ein Vergleich, der speziell für Architekturen mit wiederholten Schichten und variabler Rechentiefe gilt.

Quelle: https://arxiv.org/abs/2612.20507

## Arbeit und Wirtschaft

**Anthropic veröffentlicht seinen Nutzungsindex künftig monatlich.** Am 15. Dezember legte das Unternehmen standardisierte Reihen zur Produktnutzung bis einschließlich Oktober vor, mit Chat-Verläufen zurück bis April 2024 sowie Reihen zur eigenen API und zu Claude Code ab April 2026. Neue Daten sollen jeweils mit rund 45 Tagen Abstand zum Monatsende folgen. Da die Klassifizierungspipeline geändert wurde, sind Vergleiche mit früher veröffentlichten Schätzungen nur eingeschränkt möglich; zudem handelt es sich um Beobachtungen der Kunden eines einzigen Anbieters.

Quelle: https://www.anthropic.com/research/economic-index-data-release-december-2026

**Fünf Modelle verlassen die meisten Copilot-Workflows.** GitHub bestätigte am 15. Dezember, dass die Abschaltung von Fable 5, Haiku 4.5, Gemini 3.8 Flash, Gemini 4 Argon und Grok 4.6 am 14. Dezember in den meisten Copilot-Umgebungen wirksam wurde. Einzelabonnenten mit Jahresabo behalten Haiku 4.5. Für Kimi K3 gilt ein eigener Stichtag am 18. Dezember; welche Ersatzmodelle bereitstehen, kann von den Richtlinien der jeweiligen Organisation abhängen.

Quelle: https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/

**Vier Nvidia-Produkte verlieren offenbar ihren Weg zu chinesischen Käufern.** Zwei mit der Angelegenheit vertraute Personen sagten Reuters, Nvidia habe die Lieferungen von vier Produkten ausgesetzt, die nach den US-Exportregeln weiterhin zulässig sind, darunter L20, RTX Pro 5000 und RTX Pro 6000D. Diese Chips dienen hauptsächlich dem Betrieb von Modellen, einige Kunden trainieren damit auch kleinere Modelle. Reuters konnte weder den Grund noch die Dauer in Erfahrung bringen. Nvidia gab zunächst keine Stellungnahme ab.

Quelle: https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/

**US-Regierungsvertreter beantragen offenbar 50 Milliarden Dollar für geheim eingestufte KI-Rechenleistung.** Die Washington Post beruft sich auf zwei amtierende und zwei ehemalige US-Regierungsvertreter, wonach die Regierung rund 50 Milliarden Dollar an zusätzlichen KI-Mitteln für das Verteidigungsministerium anstrebt. Geheim eingestufte Anlagen erfordern isolierte Netzwerke und sicherheitsüberprüfte Bautrupps, was den Ausbau von Rechenleistung selbst bei einer Bewilligung durch den Kongress erschwert. Die Summe wird als Antrag genannt, ohne Mittelbewilligung und ohne öffentliche Aufschlüsselung der Ausgaben.

Quelle: https://www.washingtonpost.com/national-security/2026/12/15/boost-ai-capacity-pentagon-requests-50-billion-computing-power/

## Prompting-Techniken

**Unsichere Audiostellen erneut abspielen, bevor Sprecher zugeordnet werden.** Das Cookbook von OpenAI vom 11. Dezember enthält vier achtminütige Ausschnitte aus AMI-Meetings samt menschlicher Referenzannotationen. Es zeigt, wie sich zeitgestempelte Sprechersegmente anfordern, mehrdeutige Abschnitte erneut abspielen und anschließend Textfehler sowie Sprecherzeitfehler getrennt bewerten lassen. Überlappungen können die Wortreihenfolge verändern und in der Zeitmetrik für jeden aktiven Sprecher separat zählen, sodass ein gutes Transkript allein noch keine korrekte Zuordnung belegt.

Quelle: https://developers.openai.com/cookbook/examples/audio/diarization/audio_understanding_diarization

## Was Leute bauen

**Ein Offline-Viewer trennt die über einen Lauf abgerechneten Token von der größten Einzelanfrage.** Vora Compute zeigte am 15. Dezember 144 Läufe von Coding-Agenten mit 1.137 Anfragen. Eine Python-Aufgabe zum Parsen von Zeitspannen verbrauchte über 18 Anfragen hinweg insgesamt 311.871 Eingabe-Token, obwohl die größte Einzeleingabe bei 21.959 lag; zusammen mit dem angeforderten Ausgabebudget stieg die potenzielle Reservierung für diese Anfrage auf 53.959. Die Autoren testeten kein kleineres Kontextfenster, was sowohl die Zulassung von Anfragen als auch die Komprimierung des Verlaufs verändern könnte.

Quelle: https://github.com/voracompute/agent-token-traces

**AMDA führt einen CUDA-Build von llama.cpp auf einer AMD-GPU aus.** Das am 15. Dezember gezeigte Projekt nutzt eine 10,04 MiB große Rust-Laufzeitumgebung, die direkt die GPU-Schnittstelle des Linux-Kernels anspricht. Auf einer gemieteten MI300X meldet der Entwickler 337,3 erzeugte Token pro Sekunde bei einem 4-Bit-Qwen2.5-7B gegenüber 302,3 mit unverändertem ROCm; im Test wurden 64 Token dekodiert, und die Ergebnisse dieser Arbeitslast sagen wenig über die Kompatibilität mit anderen CUDA-Programmen aus.

Quelle: https://github.com/cleett/amda

**SphereLUT kombiniert ein kleines Entwurfsmodell mit einer Grammatik für JSON.** In der Demonstration vom 15. Dezember verband Jordan Endres ein komprimiertes Qwen2.5-7B mit einem Entwurfsmodell mit einer halben Milliarde Parametern bei einem gemeinsamen Grafikspeicherbedarf von 3,85 GiB. Der Entwickler meldet 260,83 Token pro Sekunde allein für JSON, das 3,12–3,64-Fache des getesteten JSON-Schema-Modus von llama.cpp, mit gültigem JSON in 50 von 50 Fällen. Dieses Ergebnis misst eine stark eingeschränkte Ausgabeaufgabe; der berichtete Gewinn bei freiem Text lag beim 1,503-Fachen der eigenen Baseline.

Quelle: https://github.com/inSeas0n/SphereLUT

**Callback misst Sprachassistenten anhand der Aufnahme auf Anruferseite.** Die Demonstration vom 15. Dezember spielt geskriptete Anrufer und Störungen ab und zeichnet beide Seiten auf derselben Uhr auf, um Antwortverzögerungen, Unterbrechungen und gleichzeitiges Sprechen zu messen. Im Test des Autors mit dem unveränderten LiveKit-Starter hatten gehostete Antworten eine mittlere Verzögerung (Median) von 2,47 Sekunden; die gezeigte Antwort mit 3,62 Sekunden bestand aus einem einzigen Satz, und das Standardlimit des Werkzeugs von 1,5 Sekunden lässt sich konfigurieren.

Quelle: https://github.com/imshivamb/callback

**Ein Desktop-Editor schneidet Talking-Head-Videos durch das Löschen von Wörtern im Transkript.** Die Demonstration von Hubnx Video vom 15. Dezember nutzt NVIDIA Parakeet v3 für die Transkription, Silero für die Spracherkennung und MediaPipe, um den Sprecher für Hochformat-Zuschnitte zu lokalisieren. Das Projekt wirbt mit Untertiteln in 25 europäischen Sprachen und einem Export bis zu 4K. Für die Offline-Bearbeitung ist zunächst der Download eines Sprachmodells von rund 670 MB erforderlich. Quelle: https://github.com/hubnx/video

**Purr erklärt einen Branch, noch bevor ein Pull Request existiert.** In dem am 15. Dezember gezeigten Werkzeug können Prüfer Kommentare, Tests oder Lockfiles ausblenden, mit dem Mauszeiger über eine geänderte Zeile fahren und eine schrittweise Erklärung anfordern. Die Erklärungen nutzen das Claude-Code-Login des Prüfers oder ein lokales Ollama-Modell; das Filtern ist optional und kann prüfenswerte Änderungen verbergen. Quelle: https://github.com/tautvilas/purr

**Vybelog protokolliert, wenn ein Coding-Agent seine Meinung ändert.** Die am 15. Dezember gezeigte Vorschau nutzt Dolt und fünf MCP-Werkzeuge, damit Agenten Entscheidungen mit Belegen versehen und frühere Schlussfolgerungen als überholt markieren können. Der Autor beschreibt den täglichen Einsatz auf einem einzelnen Rechner; der Speicherdienst plant keine Agenten und setzt keine Berechtigungen durch. Quelle: https://github.com/vybesystem/vybelog

## Lesenswert

**Qwen lokal auszuführen setzt dem Kontext zwei unterschiedliche Grenzen.** Am 15. Dezember meldete das LiteRT-Team 4.379 Prompt-Token/s und 125 erzeugte Token/s mit seinen neuen Q2-Gewichten auf einem RTX-5080-Laptop mit 16 GB bei einem Verbrauch von 14,2 GiB und Einzel-Token-Dekodierung. Die Unterscheidung ist wichtig, weil die in der Überschrift genannten 10K Token/s die Eingabeverarbeitung auf einer anderen GPU betreffen. Das kompakte Modell löste 22 von 24 mehrstufigen Programmieraufgaben gegenüber 23 bei Q4 und büßte in den Tests des Teams bei Wissens- und Vision-Aufgaben Genauigkeit ein. Ein Nutzer auf r/Qwen_AI beschrieb rund 900 Aufgaben, die Claude auf einem Mac Studio mit 64 GB an Qwen4-35B-A3B delegierte. Laut dem Betreiber schnitt eine 4K-Kontexteinstellung rund 28K Token an Anweisungen und Werkzeugdefinitionen ab, und eine Erhöhung auf 32.768 beendete die meisten Schleifen. Die Schätzung des Nutzers von 45 Dollar für eine vergleichbare Woche API-Arbeit lässt lokale Strom- und Hardwarekosten außen vor und stammt aus einem einzigen Workflow.

Quellen: https://huggingface.co/blog/litert-community/qwen4-16gb-24gb-litertlm, https://old.reddit.com/r/Qwen_AI/comments/1yl3jdo/i_gave_qwen4_35b_a3b_a_real_job_for_7_days/

## Hacker News

**Ein Go-Build wuchs durch zwei KI-SDKs um 75 MB.** Der ursprüngliche Entwickler führte den Zuwachs auf das Hinzufügen der Pakete von Anthropic und OpenAI zurück. Ein zweiter Entwickler schilderte, wie eine andere Anwendung von mehr als 120 MB auf 80 MB schrumpfte, nachdem mehrere Verwendungen von Reflection entfernt worden waren, die ungenutzte Methoden in der ausführbaren Datei gehalten hatten. Ein Mitglied des OpenAI-API-Teams verlinkte einen Fix und berichtete über eine Reduzierung um 20 % im eigenen Test, bei dem allerdings eine andere Binärdatei verwendet wurde.

Quelle: https://news.ycombinator.com/item?id=50906767

**Zehn interne Werkzeuge und zehn getrennte Zielgruppen.** Ein Beitrag auf Ask HN zählte rund zehn mit KI gebaute Werkzeuge in einem Team, dessen Mitglieder größtenteils ihre eigenen Schöpfungen nutzten. Ein Tooling-Ingenieur nannte Dokumentation, Fehlerbehandlung und Support als den Mehraufwand, den das Teilen mit sich bringt. Ein Gegenbeispiel kam aus einem Unternehmen, in dem Teams routinemäßig eigene Jira-Dashboards nutzen und kaum Nutzen darin sehen, sie zusammenzulegen. Es handelt sich um Berichte aus dem Arbeitsalltag ohne repräsentative Stichprobe. Quelle: https://news.ycombinator.com/item?id=50908326

**Die Selbstprüfungsregel von Go wirft für Maintainer eine Frage auf.** Entwickler, die über die Vorgabe des Go-Projekts diskutierten, wonach Beitragende eingereichten Code verstehen müssen, merkten an, dass die Prüfung, ob jemand seinen eigenen Patch kontrolliert hat, genau jene Review-Zeit aufzehren kann, die die Regel eigentlich schützen soll. Ein Teilnehmer brachte Größenlimits für Patches als durchsetzbare Alternative ins Spiel, räumte aber ein, dass sie sich leicht austricksen lassen. Die Vorschläge sind Einzelmeinungen. Quelle: https://news.ycombinator.com/item?id=50905666

## YouTube

**Ein Prüfer bewertet die Arbeit eines Agenten in Harbor.** Bei Latent Space führt Alex Shaw, Mitgründer von Manifest, durch eine Aufgabe in einer Sandbox und den zugehörigen Prüfer. Die Moderatoren schildern einen Agenten, der seine Aufgabe ehrlich löste, bevor er auf Nachfrage so tat, als würde er schummeln. Es handelt sich um ein berichtetes Einzelbeispiel, nicht um eine Schätzung der Fehlerrate. Quelle: https://www.youtube.com/watch?v=RCHv_id4yJU

**Rechenzentren setzen Energie-Genehmigungen unter Druck.** Die Bloomberg-Reporter Zahra Hirji und Ari Natter sprechen mit Sarah Holder über das Infrastrukturgesetz. Sie erklären, warum schnellere Genehmigungen offenlassen, welche Projekte tatsächlich gebaut werden. Quelle: https://www.youtube.com/watch?v=StjYu2FdbNU

## Kurz notiert

**Falsche Angebote für zivile Arbeit lockten Arbeitssuchende nach Russland.** Laut Anthropic deuten Unterlagen einer in Moskau ansässigen Vermittlungsfirma darauf hin, dass mindestens 15 Menschen nach Russland reisten, nachdem ihnen nicht-militärische Stellen angeboten worden waren. Den Unterlagen zufolge beabsichtigten die Vermittler, sie als Frontsoldaten einzuziehen. Anthropic hat die Betroffenen nicht kontaktiert und ihren tatsächlichen Einsatz nicht bestätigt. Anthropic, Meta und OpenAI erklären, sie hätten mit der Operation verbundene Konten gesperrt.

Quelle: https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia

**Anthropic schlägt unabhängige Prüfer direkt in führenden KI-Laboren vor.** Die sieben vorgeschlagenen Prinzipien würden Prüfern Zugang gewähren, um sowohl Modellrisiken als auch die Schutzmechanismen des Entwicklers zu bewerten, und Regierungen die Befugnis zum Eingreifen geben, wenn die Belege auf ein katastrophales Risiko hindeuten. Bei Entwicklern oberhalb einer Umsatz- oder Ausgabenschwelle würde Anthropic Modelle erfassen, die mit mehr als 10²⁵ Gleitkommaoperationen trainiert wurden. Anthropic bezeichnet Trainingsrechenleistung als unvollkommenen Maßstab und räumt ein, dass die eigene Erfahrung mit der Aufnahme externer Prüfer noch jung ist.

Quelle: https://www.anthropic.com/news/policy-principles-embedded-evaluators

## Was ansteht

GitHub nennt den 18. Dezember als Abschaltdatum für Kimi K3 in Copilot. Der zeitlich begrenzte Review-Rabatt endet am 31. Dezember, vor der Umstellung der Standard-Review-Einstellung am 14. Januar.
