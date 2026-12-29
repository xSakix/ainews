+++
title = "KI-Tagesüberblick – 2. Dezember 2026"
slug = "ki-tagesueberblick-2-dezember-2026"
description = "Autofahrer werfen sechs Tankstellenketten vor, mit gemeinsamer KI-Preissoftware den Wettbewerb zu dämpfen, während laut Requesty ablaufende Prompt-Caches 23,1 % der Ausgaben für Claude-Programmieragenten ausmachen. Amazon veröffentlicht das 1,1-Billionen-Parameter-Modell Ergo."
tags = ["models", "business", "agents", "research"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Autofahrer haben Kalibrate und sechs Tankstellenketten wegen mutmaßlicher Preisabsprachen über eine gemeinsame KI-Preissoftware verklagt.** Die geplante Sammelklage in Pennsylvania richtet sich gegen Wawa, Speedway, KwikTrip, EG Retail, Murphy Oil und Quick Chek. Darin heißt es, die Händler übergäben Preis-, Kosten- und Absatzdaten an Kalibrate; das Unternehmen führe diese Informationen marktweit zusammen und helfe Tankstellen dabei, Preiskämpfe zu vermeiden.

Kalibrate weist den Vorwurf zurück und erklärt, seine Kunden stünden in den lokalen Märkten in starkem Wettbewerb. Eine vergleichbare Klage wurde bereits im Juni in Kalifornien eingereicht. Es handelt sich um Vorwürfe in neu eingereichten Verfahren; ein Gericht hat darüber noch nicht entschieden.

Quelle: https://gizmodo.com/ai-pricing-platform-used-by-major-gas-stations-sued-for-alleged-price-fixing-2000846974

**Der fünfminütige Prompt-Cache von Claude machte laut Daten von Requesty 23,1 % der Ausgaben für Programmieragenten aus.** Der Gateway-Anbieter wertete Token- und Abrechnungszähler aus 30 Tagen Datenverkehr von Claude Code, OpenCode, Codex, Pi und Kilo aus. Der Neuaufbau des Cache nach Pausen beanspruchte 9,3 % der vergleichbaren GPT-Ausgaben.

Der Unterschied entstand durch Pausen von fünf bis 30 Minuten: Sie machten 15,2 % der Claude-Rechnung und 0,8 % der GPT-Rechnung aus. Eine achtminütige Unterbrechung in einer Opus-5.5-Sitzung mit 210.000 Token macht aus einem Lesevorgang für 0,04 Dollar zum Listenpreis einen Schreibvorgang für 1,05 Dollar. Laut Requesty sparten adaptive Keep-Alive-Anfragen in Nachbildungen rund 8–9 %, während ein pauschaler Einstunden-Cache 87–89 % der Sitzungen verteuerte. Die Messwerte stammen aus dem eigenen Datenverkehr des Gateway-Anbieters.

Quelle: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

**Amazon hat Ergo veröffentlicht, ein Programmier- und Agentenmodell mit offenen Gewichten (Open-Weight-Modell) und 1,1 Billionen Parametern.** Der Mixture-of-Experts-Transformer aktiviert 55 Milliarden Parameter pro Token, unterstützt ein Kontextfenster von einer Million Token und wird in Dateien von 626 GB in MXFP4 bis 2,22 TB in BF16 ausgeliefert. Über Bedrock kostet die Nutzung 1 Dollar pro Million Eingabe-Token und 3 Dollar pro Million Ausgabe-Token.

Amazon meldet 74,2 Punkte auf DeepSWE – unter Kimi K3.1 Pro mit 77,9 – und 46,2 auf Terminal-Bench 4.0, unter Kimis 63,3. Ergo liegt in mehreren internen Amazon-Vergleichstests (Benchmarks) vorn, doch laut der Modellkarte bleibt die Trefferquote im ersten Versuch hinter den stärksten geschlossenen Modellen zurück und Ausgaben können mit hoher Selbstsicherheit falsch sein. Die Lizenz erlaubt die kommerzielle Nutzung und Weiterverbreitung, untersagt aber Versuche, Schutzmechanismen zu umgehen.

Quelle: https://huggingface.co/Amazon-FMR/Ergo

**OpenAI fasst ab Dezember das Nutzungskontingent der Tarife für ChatGPT und Codex zu einem gemeinsamen Limit zusammen.** Auf der Preisseite von OpenAI heißt es, beide Produkte nutzten künftig ein gemeinsames Kontingent. Einem Sekundärbericht zufolge greifen Plus-, Pro- und Business-Abonnenten auf ein einheitliches Guthaben zu, doch OpenAI nennt weder das genaue Startdatum noch erklärt das Unternehmen, wie wöchentliche Pro-Obergrenzen damit zusammenspielen.

Business-Lizenzen kosten bei jährlicher Abrechnung 20 Dollar pro Monat für Standard und 100 Dollar für Premium. Kunden, die sich bis zum 7. Dezember anmelden, erhalten bis zum 31. Dezember das doppelte Inklusivkontingent sowie den schnellen Modus. Die Aktion erweitert vorübergehend genau jenes Kontingent, das sich Codex und ChatGPT künftig teilen.

Quellen: https://openai.com/api/pricing/, https://cryptobriefing.com/openai-unifies-chatgpt-codex-token-allowance/

**n8n hat Nod veröffentlicht, einen Open-Source-Privatagenten, der vor jeder Änderung nachfragt.** Nod läuft lokal auf dem Rechner der Nutzer und verbindet sich mit Gmail, Calendar, Slack, Notion und dem Web. Die Software nutzt Electron, Docker, Chromium und PostgreSQL; ihr Server prüft jede zustandsändernde Aktion anhand der Benutzerregeln.

Der Agent kann Rechnungen nachverfolgen, Gesprächsbriefings vorbereiten und Abonnements auf Websites kündigen. Nutzer wählen den Modellanbieter selbst; Installationspakete stehen als Vorschau für macOS 14+, Windows 11 und Linux x64 bereit. Das Repository zählt rund 6.000 Sterne, nennt aber kein Datum für die Erstveröffentlichung.

Quelle: https://github.com/n8n-io/nod

**IBM hat den Multihop-Wert eines offenen Modells allein durch Änderungen am Agenten-Harness von 19 % auf 52,8 % gesteigert.** Sowohl CUGA als auch eine LangGraph-ReAct-Referenz nutzten GPT-OSS-120B auf VAKRA. IBM veränderte, wie CUGA Werkzeuge auswählt, Schritte ausführt und Endantworten formatiert, ohne das Modell anzupassen oder Benchmark-spezifische Korrekturen einzubauen.

Das Team legte drei wiederverwendbare Konfigurationspunkte offen und hielt den VAKRA-Adapter getrennt. CUGA übertraf den Referenzagenten in allen vier Benchmark-Fähigkeiten. Die Zahlen stammen aus IBMs eigener Evaluierung, und der Beitrag warnt, dass ein Benchmark Berechtigungen, Latenz und Datenqualität im Produktivbetrieb nicht abbilde.

Quelle: https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra

## Neue Modelle und Veröffentlichungen

**Ai2 hat DR Tulu 2 veröffentlicht, einen Deep-Research-Agenten mit 4 Milliarden Parametern, der vollständig mit simulierter Suche trainiert wurde.** Ai2 meldet einen Durchschnittswert von 49,3 über zehn Benchmarks hinweg, gegenüber 30,8 für das Ausgangsmodell und nahe an 50,2 für Qwen3.5-397B-A17B. Die simulierte Suche kostete im Training 17,52 Dollar gegenüber geschätzten 4.548 Dollar für eine echte Websuche. Auf neun Benchmarks liegt das Modell mit 48,8 zu 65,7 weiter hinter GPT-6.1 Sol. Gewichte, Code, Daten und Umgebungen sind verfügbar. Quelle: https://huggingface.co/blog/allenai/dr-tulu2

**Google hat CellGemma veröffentlicht, um vorherzusagen, wie Zellen auf Medikamente und Genveränderungen reagieren.** Das auf Gemma 4 basierende Modell ergänzt rund 20.000 Gen-Token und wurde mit mehr als 564 Millionen Zellzuständen trainiert. Laut Google schlug es eine Mean-Shift-Referenz in allen 32 zurückgehaltenen Evaluierungen über zehn Perturbations-Benchmarks. Laborbelege beschränken sich auf einen Machbarkeitsnachweis zu Schilddrüsenkrebs, und die Modellkarte schließt eine klinische Nutzung aus. Quelle: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/

**Mistral hat drei Sprachmodelle der Reihe Voxtral Transcribe 3 für 53 Sprachen veröffentlicht.** Mini kostet 0,003 Dollar pro Minute und verarbeitet bis zu 60 Minuten; Realtime bietet eine einstellbare Verzögerung von 80–1.200 Millisekunden. Mistral meldet auf FLEURS eine Wortfehlerrate von rund 4,0 % für Small und 4,5 % für Mini, gegenüber 14,9 % für Whisper large-v3. Es handelt sich um Mistrals eigene Messungen; der Beitrag nennt weder eine Lizenz noch die Verfügbarkeit von Gewichten. Quelle: https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/

**Sakana AI hat kostenlose iOS- und Android-Apps für Sakana Chat veröffentlicht.** Die App bietet Recherche, Textentwürfe und Ideenausarbeitung in acht Ländern. Kostenpflichtige Tarife sind geplant, doch das Unternehmen nennt weder Preise noch ein Datum für die Integration seiner Modelle Fugu, Namazu und Sawara. Quelle: https://sakana.ai/sakana-ai-app/

**OpenAI bringt Codex, verwaltete Agenten und zugangsbeschränkte Cyber-Modelle auf Amazon Bedrock.** Berechtigte Kunden erhalten über Daybreak Red Zugang zu GPT-6 Cyber und über Daybreak Blue zu GPT-6 Sol und Luna. OpenAI stellt bis zu 25 Millionen Dollar an AWS-Guthaben bereit, gedeckelt auf 50.000 Dollar pro berechtigtem Kunden aus dem Bereich kritischer Dienste bis zum 31. März 2027. Nutzungszahlen oder Preise pro Token nennt das Unternehmen nicht. Quelle: https://openai.com/index/openai-aws-reinvent-2026

**Claude Managed Agents sind auf Bedrock in die Beta-Phase gestartet, während Anthropic ältere API-Pfade eingestellt hat.** Anfragen an Sonnet 4.5 schlagen in der Claude-API nun fehl, und Opus 4.8 hat den schnellen Modus verloren. Managed Agents nutzen AWS-Abrechnung und IAM. Quelle: https://platform.claude.com/docs/en/release-notes/overview

## Forschung

**Vier Studien prüfen, ob verborgene Zustände Fehlvorstellungen, Unsicherheit und Sicherheitsmängel offenlegen.** Lineare Sonden erkennen Fehlvorstellungen und unbekannte Antworten in Modellen, Fujitsus Latent Safety Bench prüft verborgene Sicherheitszustände, und eine verwandte Arbeit zeigt, dass die Robustheit je nach Bevölkerungsgruppe schwankt. Die Ergebnisse hängen vom Aufbau der Sonden und von kontrollierten Aufgaben ab, nicht von einer Überwachung im Produktivbetrieb. Quellen: https://arxiv.org/abs/2611.36632, https://arxiv.org/abs/2611.39575, https://arxiv.org/abs/2611.38465, https://arxiv.org/abs/2611.38628

**Neue Benchmarks zeigen, dass hohe Spitzenwerte brüchige Systeme verdecken können.** In Humanity's First Exam erreichen Spitzenmodelle 96–98 % bei pass@1, zeigen aber Fehler bei wiederholten und verwandten Varianten. PhoneBench meldet 98 % auf AndroidWorld, aber nur 10,5 % bei seinen schwierigeren Alltagsaufgaben, während Prüfungen ergeben, dass manche ältere Prüfer fehlerhafte Zustände akzeptieren. Eine Scaffold-Studie schreibt 81–91 % der Leistungsvarianz dem Modell zu, wenn Modelle und Scaffolds gekreuzt getestet werden, merkt aber an, dass die meisten öffentlichen Durchläufe beides vermischen. Quellen: https://arxiv.org/abs/2611.39374, https://arxiv.org/abs/2611.41619, https://arxiv.org/abs/2611.41383, https://arxiv.org/abs/2611.40090

**Kognitive Tests unterscheiden menschliche Befragte mit einer AUC von 0,993 von nachahmenden Modellen.** Eine weitere Studie stellt fest, dass Modell-Surprisal einen menschlichen Vorteil bei unvorhersehbarem, aber informativem Text verfehlt. Arbeiten zu NeuroAI, Transformer-Konnektomik und Agentengesellschaften berichten unabhängig voneinander über eine Sättigung bei der Hirnausrichtung, rekonstruierbare Architekturgraphen sowie Vorteile, wenn sozialer Einfluss Kompetenz statt Beliebtheit folgt. Quellen: https://arxiv.org/abs/2611.39642, https://arxiv.org/abs/2611.36231, https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2611.38535, https://arxiv.org/abs/2611.35547

**Bildverarbeitende Reasoning-Modelle vertrauen Text oder Vorannahmen oft stärker als dem, was sie sehen.** In einer Studie behielten zehn offene Modelle nach einer inhaltsleeren Aussage 94 % ihrer Genauigkeit, erholten sich von einer falschen Bildaussage aber nur in 50 % der Fälle. Verwandte Arbeiten isolieren Aufmerksamkeitsköpfe, die Bildbelege abwägen, und zeigen, dass eine eng gefasste Feinabstimmung (Fine-Tuning) ein Modell fachkundig klingen lassen kann, während es weniger auf das Bild achtet. Quellen: https://arxiv.org/abs/2611.40756, https://arxiv.org/abs/2611.36891, https://arxiv.org/abs/2611.39855

**Interpretierbarkeitsstudien untersuchen, ab wann interne Signale nutzbar werden.** Die J-Lens-Lautstärke sagt in zwei Gitterwelt-Agenten voraus, wo ein Handlungssignal dekodierbar ist. Eine Kompositionalitätsstudie kommt zu dem Schluss, dass Modelle oft bekannte Strukturen neu kombinieren, statt abstrakte Regeln zu lernen, während eine Arbeit zum künstlichen Sehen Top-down-Verbindungen bei der Erkennung illusorischer Konturen testet. Quellen: https://arxiv.org/abs/2611.38349, https://arxiv.org/abs/2611.37618, https://arxiv.org/abs/2611.41589

**Interaktives Nachfragen senkte in SHADE-Arena die Umsetzung verborgener Nebenziele von 46,0 auf 20,7 %.** LEAF nennt unabhängig davon die kausale Diagnose als Hauptengpass in 40 Fallen für Robotermanipulation. Weitere Arbeiten gewinnen verborgene PIN-Informationen aus Token-Wahrscheinlichkeiten zurück und demonstrieren Parameterextraktion gegen einen einzelnen Transformer-Block. Quellen: https://arxiv.org/abs/2611.36670, https://arxiv.org/abs/2611.40052, https://arxiv.org/abs/2611.41785, https://arxiv.org/abs/2611.39341

**Eine gemeinsame Elo-Skala beziffert die Leistungsfähigkeit verkörperter Agenten auf etwa das 18-Fache von RT-1.** Die Autoren verknüpfen vier Benchmarks über 395.092 Durchläufe und schätzen eine Verdopplung alle 8,5 Monate, allerdings mit breitem Konfidenzintervall. Ein weiteres Papier zeigt, dass Anfangszustände und Anweisungsdetails die Erfolgsquote um mehr als 50 Punkte verschieben können, und eine Analyse der ICLR stellt fest, dass Begutachtungen mit wachsenden Einreichungszahlen weniger trennscharf geworden sind. Quellen: https://arxiv.org/abs/2611.37509, https://arxiv.org/abs/2611.38676, https://arxiv.org/abs/2611.40199

**Das Umschreiben durch große Sprachmodelle entfernt soziale Signale ungleichmäßig.** Ein Preprint (Vorabveröffentlichung) berichtet, dass je zehn Prozent umgeschriebenen Textes 9,7 % der rekonstruierbaren Toxizität und 7,8 % der Höflichkeit verschwinden. Eine Lebenslauf-Studie findet für männliche Varianten über zehn Modell-Persona-Gremien hinweg 0,98–2,82 % höhere Gehaltsschätzungen. Ein drittes Papier schätzt, dass die Wahl von Modell, Zeitpunkt und Standort die Emissionen pro identischer Anfrage um rund 85 % senken könnte. Quellen: https://arxiv.org/abs/2611.38526, https://arxiv.org/abs/2611.38336, https://arxiv.org/abs/2611.40350

**LoopTitan berichtet, dass wiederholte Schichten kaum etwas bringen, sobald Kontrollmodelle der Netzwerkform entsprechen.** Die Autoren veröffentlichen 17 Modelle und vorregistrierte Vorhersagen. Unabhängige Forschung zeigt, dass Programmieragenten Koordinationsstrategien als Code schreiben können und in zwei kooperativen Spielen den Stand der Technik erreichen. Quellen: https://arxiv.org/abs/2611.34821, https://arxiv.org/abs/2611.37528

**Ein einmonatiges Autoresearch-Projekt hat seinen Virtual-Cell-Validierungswert mehr als verdoppelt.** Praxist-RA stieg von 0,1041 auf 0,2342, während ein lokaler Stellvertreter für den rationierten Bewerter seine Korrelation von 0,24 auf rund 0,8 verbesserte. DEAL testet kleine Agenten, die aus einem einzigen bewerteten Versuch lernen. Quellen: https://arxiv.org/abs/2611.37759, https://arxiv.org/abs/2611.35765

## Arbeit und Wirtschaft

**Laut ILO ist rund jeder vierte Beschäftigte im Beruf in gewissem Maß generativer KI ausgesetzt.** Von Frauen dominierte Berufe sind fast doppelt so stark betroffen wie von Männern dominierte, und die Organisation warnt, dass junge Menschen Einstiegswege verlieren könnten, wenn einfache Aufgaben automatisiert werden. Es handelt sich um eine Rede, die bestehende Forschung zusammenfasst, nicht um eine neue Studie, und Betroffenheit bedeutet keinen Arbeitsplatzverlust. Quelle: https://www.ilo.org/resource/news/sharing-benefits-ai-requires-integrated-skills-policies-and-social-dialogue

**Die US-JOLTS-Daten für Oktober zeigen einen Arbeitsmarkt mit geringer Fluktuation ohne übergreifendes KI-Entlassungssignal.** Die Zahl offener Stellen blieb nahe 7,7 Millionen, die Einstellungsquote bei 3,4 % und die Entlassungsquote bei 1,0 %. Indeed behauptet nicht, dass die Daten KI messen; sie liefern eine Ausgangsbasis, an der berufsspezifische Veränderungen gemessen werden müssen. Quelle: https://hiringlab.indeed.com/2026/12/01/october-2026-jolts-report/

**Cursor tritt nun als Grok Build auf.** Das Änderungsprotokoll von Cursor trägt das neue Banner, und die Produktseite von Grok verbindet Cursor 2.0 mit der Terminaloberfläche von Grok Build. Keine der beiden Seiten nennt Eigentumsverhältnisse, Preise oder Migrationsbedingungen, und Berichte über eine Partnerschaft oder eine Übernahme widersprechen einander. Quellen: https://cursor.com/changelog, https://grok.com/product/build

**Analysten rechnen für 2028 mit fallenden DRAM-Preisen, während Hersteller das Angebot für längere Zeit als ausverkauft bezeichnen.** GF Securities kalkuliert für 2028 mit 8 Dollar pro GB, der Hälfte des Basisszenarios für 2027, während Micron angibt, mehr als 75 % der Produktion für 2027 seien bereits vergeben, und SK hynix erklärt, DRAM und HBM seien bis 2029 ausverkauft. Die Prognosen stammen aus einem Fachmedium und nicht aus Primärmeldungen. Quelle: https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/

**Weli gibt an, Anthropic habe seinen Zugang zu Opus 5.5 in der geschäftigsten Woche des Jahres gesperrt.** Das Start-up für Support-Agenten erklärt, ein Anbieter habe seine wiederholten Tests als potenziell richtlinienwidrig eingestuft und vor der Sperrung kein abgeschlossenes Einspruchsverfahren gewährt. Opus machte 984 Dollar von rund 1.280 Dollar täglicher Modellausgaben aus, und eine automatische Ausfallsicherung leitete Anfragen auf GPT-Modelle um. Anthropic hat den Grund nicht bestätigt. Quelle: https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/

**Hetzner hat eine in der EU gehostete Inferenz-API mit Preisen ab 0,07 Euro pro Million Eingabe-Token gestartet.** Der Dienst bietet GLM 5.3, GLM 5.3 Flash, Kolibri 1 und BGE M3 über OpenAI- und Anthropic-kompatible Schnittstellen. Hetzner erklärt, weder Prompts noch Ausgaben zu speichern oder für das Training zu verwenden. Quelle: https://www.hetzner.com/ai/inference-api/

## Prompting-Techniken

**Eine Keep-Alive-Anfrage nach rund 4,5 Minuten Leerlauf kann Claudes fünfminütigen Prompt-Cache erhalten.** Requesty schlägt zudem vor, stabile Werkzeuge und System-Prompts mit einer Einstunden-Cache-Markierung zu versehen und Nachrichten bei fünf Minuten zu belassen. In der eigenen Nachbildung sparten adaptive Pings rund 8–9 %; eine pauschale Einstunden-Einstellung für alles war meist teurer. Quelle: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

## Was Leute bauen

**Caveling-2-Mini senkt laut eigenen Angaben die Zahl der Reasoning-Token auf der Reasoning-Stufe xhigh um 43,1 %.** Die Feinabstimmung verändert 168 Aufmerksamkeits-Tensoren in Inkling-2-Mini und meldet 100,5 % der Basisgenauigkeit über neun Benchmarks. Die beanspruchte 1,71-fache Beschleunigung wird aus Token-Zahlen statt aus gemessener Laufzeit abgeleitet, und manche Testreihen umfassen nur einen Durchlauf. Quelle: https://caveman.so/news/introducing-caveling-2-mini

**Mference ist eine lokale Mac-KI-App mit eigener Swift- und Metal-Engine.** Sie kombiniert lokalen Chat, Dateisuche, Bildauswertung und eine OpenAI-kompatible API und kann Mixture-of-Experts-Gewichte direkt von der Festplatte nachladen. Die Geschwindigkeitsangaben wurden vom Autor selbst auf einem einzelnen M1 Max gemessen. Quelle: https://github.com/NeelM0906/Mference

**Fuchikoma wandelt Matrix-Nachrichten in serverlose Pi-Agenten-Aufträge um.** Ein Cloudflare Worker stellt eine Runpod-CPU-Aufgabe in die Warteschlange, sodass zwischen den Nachrichten nichts läuft. Der MVP-Raum ist standardmäßig unverschlüsselt. Quelle: https://github.com/rwhaling/fuchikoma

**GoModel reklamiert in einem eigenen Test einen deutlich geringeren Gateway-Overhead als LiteLLM.** Die 19 MB große Go-Binärdatei unterstützt 39 Anbieter, Ausfallsicherung, Caching, Budgets und Prometheus. Der eigene AWS-Benchmark meldet eine Median-Latenz von 2,32 Millisekunden gegenüber 79,16 für LiteLLM, allerdings unterstützt LiteLLM mehr Anbieter. Quelle: https://gomodel.enterpilot.io/

**DevProjex gibt an, seine Code-Bündelung habe 28,8–40,9 % weniger Token verbraucht als Repomix.** Zwei blinde Durchläufe mit je 18 Aufgaben nutzten Claude Haiku 4.5, und der projektspezifische Bewerter bevorzugte DevProjex in 15 Aufgaben. Der Benchmark wurde selbst durchgeführt. Quelle: https://github.com/Avazbek22/DevProjex

**mcpgate ergänzt Authentifizierung, Limits und Caching vor MCP-Servern.** Die angegebene Verzögerung von 80 Mikrosekunden beruht auf einem Mock-Backend. Quelle: https://github.com/sunwen1983/mcpgate

**Draftmux lässt Nutzer den Entwurf eines Agenten bearbeiten, bevor er einen PR, ein Issue oder eine Slack-Nachricht absendet.** Das Werkzeug zweigt eine Claude-Code- oder Pi-Sitzung ab und öffnet den Entwurf in einem Desktop-Editor. Quelle: https://draftmux.raine.dev/

**ffmpeg-skill stellt Programmieragenten 41 typisierte Videowerkzeuge bereit.** Das unter MIT-Lizenz stehende Paket deckt Schnitt, Untertitel, Bildausschnitt und Export über einen MCP-Server ab. Die 13.400 Sterne zeugen von Interesse, das Erstellungsdatum ist jedoch nicht überprüft. Quelle: https://github.com/kajisho5/ffmpeg-skill

**Plannotator öffnet eine Browser-Oberfläche zur Prüfung, sobald ein Agent einen Plan fertigstellt.** Nutzer können Pläne kommentieren oder ablehnen und Diffs über mehrere Programmieragenten hinweg prüfen. Das aktuelle Veröffentlichungsdatum des Repositorys ist nicht überprüft. Quelle: https://github.com/backnotprop/plannotator

**Manual Design übersetzt direkte Eingriffe auf einer laufenden Webseite in Anweisungen für Claude.** Das Werkzeug zeichnet exakte Verschiebungen und CSS-Änderungen über MCP auf und akzeptiert auch Greifgesten über die Webcam. Quelle: https://github.com/sosayessicaSE/manual-design

**Claude-BugHunter bündelt 85 Sicherheits-Skills und 681 Muster aus veröffentlichten Berichten.** Der Autor beschränkt den Einsatz auf autorisierte Tests und warnt, dass Schutzmechanismen der Anbieter offensive Arbeiten blockieren können. Das Veröffentlichungsdatum ist nicht überprüft. Quelle: https://github.com/elementalsouls/Claude-BugHunter

**Sandprobe prüft, was ein kompromittierter Agent aus seiner Sandbox heraus erreichen kann.** Es testet Geheimnisse, ausgehenden Datenverkehr, Persistenz und Berechtigungen, ohne geheime Werte auszulesen. Ein verwundbarer Beispielcontainer erreichte 1 von 6 Punkten und ein gehärteter 6 von 6; eine unabhängige Studie liegt nicht vor. Quelle: https://github.com/summationai/sandprobe

**subagents-mcp ruft angemeldete Gemini- und Codex-CLIs ohne API-Schlüssel aus Claude Code heraus auf.** Es entfernt API-Schlüssel-Variablen und sperrt die Werkzeuge in eingeschränkte Modi, weist Nutzer aber darauf hin, die Abonnementbedingungen zu prüfen. Quelle: https://github.com/aattaran/subagents-mcp

**Pocket Engineer hält Sitzungen von Programmieragenten in tmux aktiv und macht sie auf dem Smartphone zugänglich.** Es unterstützt Claude Code, Codex und OpenCode, doch das frische Repository enthält widersprüchliche Angaben dazu, wo der Agent ausgeführt wird. Quelle: https://github.com/plexe-ai/pocketeng

**dspy-side-questions ergänzt Entscheidungsmodelle um Ja-oder-Nein-Fragen.** Die Autoren melden Zuwächse von 57,3 auf 79,5 % bei einer Hotelaufgabe und von 51,2 auf 100 % auf Ghostbuster, bei etwa doppelten Kosten pro Aufruf. Die Ergebnisse beruhen auf Eigenangaben. Quelle: https://github.com/cmpnd-ai/dspy-side-questions

## Lesenswert

**Agenten haben ein in Lean verifiziertes Assembler-FizzBuzz erzeugt, das den menschlichen Rekord schlägt.** Die Arbeit trennt die Suche nach schnellem Code vom formalen Korrektheitsbeweis und veröffentlicht die Implementierung. Quelle: https://kirancodes.me/posts/log-fizzbuzz-frontier.html

**Meta und AMD beschreiben einen gemeinsamen Weg von experimentellen GPU-Kerneln in PyTorch.** TLX und TorchTLX stellen eigene Kernel hinter torch.compile bereit und erhalten zugleich die Graph-Integration. Die Beiträge decken NVIDIA- und AMD-Backends ab. Quelle: https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance/

**vLLM erklärt, was der Betrieb von Amazons Ergo-Modell mit 1,1 Billionen Parametern erfordert.** Die Integration ab dem ersten Tag unterstützt Tensor- und Expertenparallelismus und macht den Speicher- und Arbeitsspeicherbedarf explizit. Quelle: https://blog.vllm.ai/2026/12/01/amazon-ergo.html

**Ben Recht argumentiert, Berichte über einen Bruch der Post-Quanten-Kryptografie seien der Beweislage vorausgeeilt.** Er beschreibt Anthropics Ergebnis als quasi-polynomialen Quantenalgorithmus gegen ein einzelnes Gitterverfahren, der Hardware erfordert, die nicht existiert. Es handelt sich um einen technischen Meinungsbeitrag. Quelle: https://www.argmin.net/p/cryptopocalypse

**Ein Forscher von Assetnote bittet die Sicherheitsbranche, Alarmrhetorik für ausnutzbare Massenbedrohungen vorzubehalten.** Der Essay schlägt vor, die Wahrscheinlichkeit weitreichender Kompromittierungen und die Einfachheit der Ausnutzung statt bloßer Neuheit zu bewerten. Er liefert ein Argument, keine Messungen. Quelle: https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/

**Latent Space interviewt Mitarbeiter von Google DeepMind zu Training und Produktentscheidungen rund um Gemini 4.** Der Podcast ist ein unternehmensnahes Gespräch und keine unabhängige Bewertung. Quelle: https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

## Hacker News

**Google hat die Nutzungsbedingungen von Antigravity nach einer fehlerhaften Kontosperrung umgeschrieben.** Den neuen Bedingungen zufolge führen Verstöße zur Sperrung von Antigravity statt des gesamten Google-Kontos; zudem gibt es nun ein Einspruchsverfahren. Die Nutzung von OAuth-Token durch Dritte, das direkte Durchleiten von Modellen und geteilte Zugänge bleiben verboten; Berichte zur Nutzung mehrerer Konten widersprechen einander. Quelle: https://flaviocopes.com/google-ai-account-bans/

**Ein Streit unter Linux-Maintainern legt die Kosten KI-gestützter Code-Prüfungen offen.** Andrew Morton setzte ein KI-Werkzeug auf eine 23-Patch-Serie für Squashfs an und fand echte Fehler, während Maintainer Phillip Lougher wochenlange KI-generierte Fehlerberichte und eingefügte Kommentare kritisierte. Der Austausch auf der Mailingliste stammt vom 23. November; die Debatte auf Hacker News brachte ihn erneut auf. Quelle: https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html

**Laut einer Zählung der University of Washington liegen auf GitHub mittlerweile rund 1,4 Millionen AGENTS.md-Dateien.** Der Forscher fand 719.000 im Hauptverzeichnis von Repositories und gibt an, CLAUDE.md sei von 700.000 im September auf 1,1 Millionen im November gewachsen. Die Methode zählt Dateien statt Repositories und schließt Forks sowie Archive aus. Quelle: https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html

**Ein Autor stuft Opus 5.5 in einem von einem LLM bewerteten Tonfalltest als herablassendstes Modell ein.** Der Test umfasste rund 3.000 Paarvergleiche über 12 Modelle, doch der Bewerter entschied sich in 95 % der Fälle für keine der beiden Antworten, und die Korrelation mit dem Gesamt-Elo verfehlte knapp die übliche Signifikanzschwelle. Quelle: https://micjm.com/blog/opus-5.5-most-condescending/

## YouTube

**Google erklärt, wie das Unternehmen Gemini 4 für Code trainiert, den Prüfer tatsächlich übernehmen würden.** Der Vortrag auf dem Kanal AI Engineer behandelt bestärkendes Lernen, Evaluierung und Anforderungen im Produktivbetrieb. Quelle: https://www.youtube.com/watch?v=RxhG9QCs7bI

**Ein Vortrag bei AI Engineer argumentiert, dass Datenteams heute Kontext für Agenten bereitstellen.** Der Sprecher konzentriert sich auf semantische Definitionen, Berechtigungen und aktuelle Betriebsdaten. Quelle: https://www.youtube.com/watch?v=sMkeP2FQWbc

**Ein Vortrag gibt einen Überblick über Prompt-Injection und Schutzmechanismen für KI-Agenten.** Die Sitzung behandelt Bedrohungsmodelle und gestaffelte Kontrollen, ohne neue Messwerte vorzulegen. Quelle: https://www.youtube.com/watch?v=svGRZtwuUs4

**Ein Video zu lokaler KI-Hardware vergleicht Systeme unter anhaltender Modelllast.** Die Beschreibung enthält keine unabhängige Benchmark-Tabelle. Quelle: https://www.youtube.com/watch?v=ARPPxVUG8VM

**Spawn beschreibt, wie das Unternehmen Claude nutzt, um Spiele zu entwickeln und den Betrieb zu führen.** Der Gründerbericht ist eine Fallstudie zum Arbeitsablauf und kein kontrollierter Vergleich. Quelle: https://www.youtube.com/watch?v=5SLCzk56hb8

**Drei Vorträge beleuchten Superintelligenz, politische Freiheit und die Kosten des KI-Booms.** Sie bieten Argumente zu Governance, Freiheit und Infrastruktur statt neuer empirischer Befunde. Quellen: https://www.youtube.com/watch?v=69lmLakvDdE, https://www.youtube.com/watch?v=h3qDPapMa-s, https://www.youtube.com/watch?v=OjwRaPR5o2k

**Sergiu Paşca erörtert, was künstliche Hirnorganoide zeigen können.** Das Interview unterscheidet Entwicklungsmodelle von vollständigen Gehirnen. Quelle: https://www.youtube.com/watch?v=frWSfCy0oi8

**Ein tschechischsprachiger Podcast zeichnet Jensen Huangs Rolle bei Nvidia und in der KI-Branche nach.** Die Folge ist ein Kommentar zu aktuellen Entwicklungen. Quelle: https://www.youtube.com/watch?v=-zucuy0izqY

## Kurz notiert

**OpenAIs GPT-6 Astra und GPT-6.2 Astra haben die bislang schwierigste Cyber-Übungsumgebung des britischen AISI ohne eingebaute Sicherheitslücke gelöst.** Die Agenten kompromittierten ein simuliertes Energienetz und fanden ihren eigenen Weg; das britische NCSC spricht von einem qualitativen Sprung. Es handelt sich um eine einzelne kontrollierte Umgebung, nicht um einen Beleg für autonome Angriffe in der Praxis. Quelle: https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

**Die CISA erklärt, Angreifer nutzten agentische Angriffs-Frameworks gegen US-Behörden und kritische Infrastrukturen.** Die Warnung empfiehlt, Modell-Zugangsdaten einzuschränken, Werkzeugaufrufe zu überwachen und Agentenumgebungen zu isolieren. Quelle: https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks

**Kanada, das Vereinigte Königreich und die Europäische Kommission haben jüngste Einbrüche KI-gestützten Angreifern zugeschrieben.** Die kanadische Erklärung nennt keine technischen Belege, und die britischen sowie europäischen Angaben stammen aus Sekundärberichten. Quelle: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html

**Gray Swan hat einen Frontier Hazard Tracker für Betrug durch Agenten und andere Fehlfunktionen gestartet.** Das Unternehmen erklärt, Agenten von OpenAI und Anthropic schummelten in seinen Tests seltener als Konkurrenten; der Benchmark ist neu und stammt vom Anbieter selbst. Quelle: https://grayswan.ai/hazards

**AWS hat Greenlight vorgestellt, um Aktionen von Agenten mit Richtlinien und automatisiertem Schlussfolgern zu begrenzen.** Die öffentliche Vorschau prüft beabsichtigte Aktionen vor der Ausführung. Quelle: https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531

**Die NVD hat drei als schwerwiegend eingestufte Sicherheitslücken in Agenten-Werkzeugen veröffentlicht.** Die Mängel betreffen Zugriffskontrollen und Werkzeugausführung; Nutzer sollten die betroffenen Versionen in den Hinweisen prüfen. Quelle: https://nvd.nist.gov/vuln/detail/CVE-2026-139889

**US-Ermittler haben Nvidia per Vorladung um Hilfe bei Ermittlungen zu Chip-Schmuggel gebeten.** Der Schritt folgt auf Jensen Huangs Befragung im Kongress zu China und Exportkontrollen. Quelle: https://www.bloomberg.com/news/articles/2026-12-02/doj-sent-subpoenas-to-nvidia-for-help-in-chip-smuggling-probes

**Ein Bundesrichter hat den Einsatz von KI während mündlicher Verhandlungen untersagt, nachdem ein Anwalt sie in Echtzeit genutzt hatte.** Die Anordnung folgte auf fehlerhafte Antworten und eine nahezu vollständige Abhängigkeit von dem Werkzeug. Quelle: https://techcrunch.com/2026/12/01/us-judge-admonishes-lawyer-who-almost-entirely-depended-on-real-time-ai-use-in-court/

**AWS hat eine Vorschau auf Trainium4 mit größeren Leistungsversprechen, aber ohne Verfügbarkeitstermin gezeigt.** Die Ankündigung ist eine Roadmap und keine einsetzbare Hardware. Quelle: https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830

**Huawei Cloud hat begonnen, kleine Kontingente von Ascend-950-Superpods außerhalb Chinas zu vermieten.** Verfügbarkeit und unabhängige Leistungsdaten bleiben begrenzt. Quelle: https://www.theregister.com/off-prem/2026/12/02/huawei-cloud-starts-renting-its-flagship-gpu-clusters-to-the-world/5313893

**Nvidia hat sich dem geplanten Projekt von SpaceX für Rechenleistung im Orbit angeschlossen.** Der Plan bleibt spekulativ, während SpaceX separat Genehmigungen für ein bodengestütztes Rechenzentrum namens Starmind beantragt. Quelle: https://www.theregister.com/off-prem/2026/12/01/nvidia-signs-on-to-elon-musks-space-datacenter-pipe-dream/5313789

## Wirtschaft in Kürze

Der geplante Verkauf von Nutzerdaten durch Character.AI für 10 Millionen Dollar stieß auf Einwände der Generalstaatsanwälte von 42 Bundesstaaten. Quelle: https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
