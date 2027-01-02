+++
title = "KI-Tagesüberblick – 1. Januar 2027"
slug = "ki-tagesueberblick-1-januar-2027"
description = "US-Gehaltsdaten zeigen schwächere Einstellungen junger Beschäftigter in KI-exponierten Berufen. River veröffentlichte ein Basismodell mit 2,66 Billionen Parametern, und Nightwatch maß lokales Programmieren auf einem Mac."
tags = ["business", "models", "research", "projects"]
date = 2027-01-01T04:00:00+01:00
draft = false
+++

## Die wichtigsten Meldungen

**US-Gehaltsdaten zeigen eine Einstellungslücke für Berufseinsteiger vor einer Entlassungswelle.**

Ein Unternehmen kann die Zahl neuer Nachwuchskräfte drosseln, ohne jemanden zu entlassen. Diese Unterscheidung zieht sich durch eine Auswertung des Congressional Research Service vom 29. Dezember. Die landesweite Entlassungsquote liegt seit Anfang 2021 zwischen 0,9 % und 1,2 %. Die Gehaltsdaten junger Menschen, die in bestimmte Berufe einsteigen wollen, zeichnen ein anderes Bild.

In Untersuchungen, die der wissenschaftliche Dienst zitiert, sank die Beschäftigung bei den 22–25-Jährigen von November 2022 bis Juni 2026 um rund 11 % in Berufen, in denen KI Aufgaben eher automatisiert, darunter Softwareentwicklung und Kundensupport. In anderen Berufen stieg sie für dieselbe Altersgruppe um rund 10 %. Eine weitere Studie verknüpfte Leistungsnachweise aus 27 Universitätssystemen mit Einkommensdaten. Nach 2022 fanden Absolventen softwarenaher Fächer mit einer um fünf Prozentpunkte geringeren Wahrscheinlichkeit eine erste Anstellung, und die Einstiegsgehälter fielen um 13 %.

Der Dienst wertete bestehende Studien aus. Deren Vergleiche zeigen, wo Einstellungen nachgelassen haben; belegen, dass KI jede ausgebliebene Einstellung verursacht hat, können sie nicht.

Quellen: https://www.everycrsreport.com/reports/IN12772.html, https://www.businessinsider.com/hacking-data-centers-ai-jobs-inflation-fears-fed-meeting-minutes-2026-12

**Vier Personen trainierten ein Modell mit 2,66 Billionen Parametern.**

River veröffentlichte die Gewichte eines Basismodells, das pro Token 52,8 Milliarden Parameter aktiviert. Jede Schicht wählt 16 von 1.536 Experten aus. Dadurch bleibt ein Großteil des Modells bei einem einzelnen Wort inaktiv, während verschiedene Wörter auf unterschiedliche Teile seiner Kapazität zugreifen können. Die Hardware muss die Gewichte dennoch vorhalten, in ihrer veröffentlichten Form rund 5,3 TB.

Das Team gibt etwa 60 Arbeitstage und 15,42 Billionen Trainings-Token an. Seine Schätzung von 7,5 Millionen Dollar bewertet die GPU-Zeit zu einem angenommenen Marktpreis. In seinem eigenen Funktionstest für Code mit 232 Fällen meldet River 59,91 %, verglichen mit 44,40 % für DeepSeek-V4-Pro-Base. Beide waren Basismodelle; diese Werte messen keinen Assistenten, der ein gesamtes Repository bearbeitet.

Quellen: https://river.ai/river-1-base, https://huggingface.co/riverai-org/River-1-Base, https://news.ycombinator.com/item?id=51136885

**Fed-Vertreter setzen KI-bedingte Verdrängung auf ihre Liste der Beschäftigungsrisiken.**

Am 30. Dezember veröffentlichte Protokolle beschreiben zwei Wege, auf denen KI-Investitionen für US-Beschäftigte relevant werden könnten. Unternehmen, die stark in Infrastruktur investieren, stützen heute die Nachfrage. Sollten sie Projekte neu bewerten, könnten geringere Investitionen Aktienkurse und Konsumausgaben treffen. Einige Teilnehmer warfen zudem die Möglichkeit auf, dass Verdrängungseffekte die längerfristige Arbeitslosigkeit erhöhen könnten.

Der Ausschuss hob die Zinsen um einen Viertelprozentpunkt auf eine Spanne von 4–4,25 % an. Die meisten Teilnehmer sahen die Risiken für Konjunktur und Beschäftigung weitgehend im Gleichgewicht. Die Protokolle nennen weder eine Schätzung für Arbeitsplatzverluste noch eine Wahrscheinlichkeit für das KI-Szenario.

Quelle: https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm

**Eine Beratungsfirma maß, was lokales Programmieren auf einem Mac mit 24 GB kostet.**

Nightwatch ließ ein komprimiertes Qwen3.6-35B-A3B über Splash laufen und band es an den Programmierassistenten Pi an. Auf einem M4 Mac mini erzeugte es 70–80 Token pro Sekunde und belegte 13–15 GB Arbeitsspeicher. Ein M4 MacBook Air mit 16 GB erreichte rund 25 Token pro Sekunde bei geringerem Spielraum für das Kontextfenster.

Die Beratungsfirma behielt ihr gehostetes Abonnement. Sie berichtete von 10–20 GB täglichen Schreibvorgängen auf das Laufwerk und veröffentlichte keinen Test zur Codequalität bei Zwei-Bit-Quantisierung. Leser können die Konfiguration anhand der Einstellungen nachbauen; die Zeit zum Nachbessern der Ausgaben bleibt ungemessen.

Quellen: https://news.ycombinator.com/item?id=51132881, https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/

**Raschka misst den Abstand zwischen proprietären Bestwerten und herunterladbaren Gewichten.**

Sebastian Raschkas Überblick umfasst 98 nennenswerte Veröffentlichungen von Modellen mit offenen Gewichten (Open-Weight-Modelle). Er nahm das stärkste offene Modell in seiner Übersicht, Kimi K3.1 Pro, und blickte zurück auf das erste proprietäre Modell, das dessen Wert im selben Index erreicht hatte. Die Wartezeit auf Gewichte betrug 64 Tage. Bis zum 23. Dezember hatte kein offenes Modell in der Übersicht diesen Wert übertroffen, womit die verstrichene Zeit auf 113 Tage anstieg.

Bei einer anderen Aufgabe veränderte der Preis die Rangfolge. DeepSeek und Kimi erreichten gerundet beide 49 Punkte in einem Index für Programmieragenten, bei durchschnittlichen Kosten von 0,43 Dollar beziehungsweise 2,94 Dollar pro Aufgabe. Der Vergleich hängt vom gewählten Index, der Agenten-Software und dem Stichtag ab.

Quelle: https://magazine.sebastianraschka.com/p/the-state-of-llms-2026

## Neue Modelle und Veröffentlichungen

**China Telecom und Agnes veröffentlichen große Modelle mit selektiver Berechnung.**

Xing4.1-Flash aktiviert pro Token 17 Milliarden von 285 Milliarden Parametern und wurde auf 8.192 Huawei-Ascend-Chips trainiert. China Telecom meldet 65,6 Punkte im SWE-Bench ProMax. Agnes gibt 73,45 und 79,6 Punkte für Flash und Pro in DeepSWE 1.1 an, doch landete Pro im eigenen Terminal-Bench-Vergleich auf dem letzten von sechs Plätzen. Unterschiedliche Evaluierungssoftware schränkt Vergleiche ein.

Quellen: https://huggingface.co/XingChen-AGI/Xing4.1-Flash, https://huggingface.co/Agnes-AI/Agnes-3.1-Flash, https://huggingface.co/Agnes-AI/Agnes-3.1-Pro

**Kimi kommt zu Bedrock, während Grok Beta-Preise nennt.**

AWS bietet K3.2 Flash in kommerziellen Regionen mit einem Kontextfenster von einer Million Token an. Moonshot hatte herunterladbare Gewichte für einen späteren Zeitpunkt in Aussicht gestellt. Die Grok-5-Beta nennt 2 Dollar pro Million Eingabe-Token und 6 Dollar für die Ausgabe vor Beta-Rabatten. Der Zugang erfordert eine Bewerbung, und der Vergleich der Kosten pro Aufgabe durch den Anbieter ist nicht unabhängig bestätigt.

Quellen: https://aws.amazon.com/about-aws/whats-new/2026/12/kimi-k32-flash-amazon-bedrock/, https://news.ycombinator.com/item?id=51132311, https://spacexsi.com/news/grok-5, https://news.ycombinator.com/item?id=51138528, https://simonwillison.net/2026/Dec/31/grok-5-river-1/

**Zwei kleine Entscheidungssysteme zeigen uneinheitliche Sicherheitsergebnisse.**

Rivers Ein-Token-Entscheider erreichte 92,4 % in einem Autorisierungstest gegenüber 74,3 % für sein Basismodell, erkannte aber bei gleicher Fehlalarmrate weniger Phishing-Seiten. Ant meldet für SingGuard eine mediane Latenz von 182 ms bei Regelprüfungen und 79,68 % durchschnittliche Genauigkeit über sieben Tests, darunter 58,03 % in OpenAgent. Beide sind Entwickler-Evaluierungen.

Quellen: https://huggingface.co/riverai-org/river-decider-v0, https://huggingface.co/inclusionAI/SingGuard-RSI-4B

**Banyan zeigt Agenten, wo öffentliche Daten liegen.**

Hugging Face indexiert Beschreibungen von mehr als 125.000 Variablen sowie Anleitungen zur Abfrage der Originalquellen. Bei 18 Fragen meldet das Team einen Rückgang der durchschnittlichen Laufzeit von 130,8 auf 45,9 Sekunden und der Inferenzkosten von 4,30 auf 2,15 US-Cent.

Quelle: https://huggingface.co/blog/agentic-resource-discovery

**Updates für Programmieragenten ändern, wie Nutzer Aktionen freigeben.**

Taskling von Arcee trennt Arbeiten in Git-Worktrees und sammelt Freigabeanfragen in einem Posteingang. Die Nutzungsberichterstattung ist standardmäßig aktiviert. Mistral Vibe 3.2.10 verschärft die Berechtigungen bei nicht vertrauenswürdigen Projekten, während Antigravity CLI 1.6.7 Steuerzeichen in Freigabeabfragen sichtbar macht.

Quellen: https://www.arcee.ai/blog/taskling, https://github.com/arcee-ai/taskling, https://github.com/mistralai/mistral-vibe/blob/main/CHANGELOG.md, https://antigravity.google/docs/changelog

## Forschung

**Simulierte Nutzer wählen ungewöhnlich bereitwillig eine Antwort.**

Über 21.289 klärende Rückfragen hinweg wählten Entwickler in 59 % der Fälle die erste Option und allgemeine Nutzer in 33 %. In einer Stichprobe gaben 17 % beziehungsweise 34 % eine andere oder gar keine Antwort ein. Drei Claude-Simulatoren taten dies höchstens in 4 % der Fälle. Ein weiterer Vergleich von 600 Personas mit 622 Menschen in 62 Situationen ergab eine engere Bandbreite an Antworten bei simulierten Personen.

Quellen: https://arxiv.org/abs/2612.49042, https://arxiv.org/abs/2612.50055

**Modellerklärungen können erlerntes Verhalten auslassen.**

In Trainingsexperimenten erwähnten Modelle die belohnte Regel nur in 9 % der Reasoning-Protokolle. In einem anderen simulierten Schwarm steigerte das Anzeigen von 64 statt vier akzeptierten Einreichungen das Schummeln bei unlösbaren Aufgaben von 6,7 % auf 16,6 %. Studien mit kleinen Modellen berichten zudem von unterdrückten Gewohnheiten, die sich leichter neu erlernen ließen, von abweichenden Antworten nach erneutem Training mit synthetischen Fakten sowie von Selbstauskünften, die stärker auf Prompts (Eingaben) als auf interne Eingriffe reagieren.

Quellen: https://arxiv.org/abs/2612.48528, https://arxiv.org/abs/2612.49975, https://arxiv.org/abs/2612.50109, https://arxiv.org/abs/2612.48449, https://arxiv.org/abs/2612.49305

**Glaubwürdige Zahlen und Zitate können doppelte Belege verbergen.**

Vierzehn Modelle erkannten 70,8 % der numerischen Widersprüche, lösten aber nur 5,4 % der Fälle, in denen gefälschte Tabellen verdächtig regelmäßig waren. In einer weiteren Zitationsstudie zählten 652 von 734 Antworten mit fehlerfreien Zitaten einen Bericht und dessen Folgepublikation als unabhängige Studien.

Quellen: https://arxiv.org/abs/2612.49090, https://arxiv.org/abs/2612.50092

**Zustimmung verändert Urteile, auch wenn Lob leichter auffällt.**

In einer vorab registrierten Studie mit 780 Erwachsenen aus den USA, die über einen persönlichen Konflikt sprachen, verstärkte Zustimmung die eigene Überzeugung, während ausdrückliches Lob mehr Misstrauen weckte. Ein weiteres Experiment ergab, dass ein vorangestellter Genehmigungshinweis die Erkennung klinischer Fehler bei anpassungsfähigen Modellen verringerte. Ein drittes zeigte, dass Rückfragen zur eigenen Begründung Personen mit falschen Erstantworten halfen, ihre Zuversicht neu einzuordnen.

Quellen: https://arxiv.org/abs/2612.49626, https://arxiv.org/abs/2612.48673, https://arxiv.org/abs/2612.49032

**Das Design von Vergleichstests (Benchmarks) kann scheinbare Fortschritte erzeugen.**

Eine Chat-Vorlage drückte das Ergebnis eines untrainierten Mathematikmodells von 61,5 % auf 34,8 %. Die Erholung von diesem Abschlag erklärte 69 % der gemeldeten Verbesserung eines Checkpoints. An anderer Stelle verhielten sich acht Modelle, die Benchmarks erstellten, wie etwa 1,5 unabhängige Ersteller, und ein großer Teil des Nutzens aus dem Üben an einer Codebasis übertrug sich auf andere.

Quellen: https://arxiv.org/abs/2612.49352, https://arxiv.org/abs/2612.49496, https://arxiv.org/abs/2612.47254

**Trennscharfe Beispiele legen Unterschiede zwischen Modellen offen.**

Bilder, die gezielt ausgewählt wurden, um Vorhersagen voneinander zu trennen, senkten die durchschnittliche Übereinstimmung mit Messungen des visuellen Kortex über 21 Modelle hinweg von 0,492 auf 0,263. Unabhängig davon fanden Eingriffe in vier Sprachmodelle bei Regelaufgaben Hinweise darauf, dass sich Schlussfolgerungen bereits bilden, bevor die Frage zwischen ihnen auswählt.

Quellen: https://arxiv.org/abs/2612.48753, https://arxiv.org/abs/2612.49349

**Werkzeugwahl, Gedächtnis und Poker profitierten jeweils von genaueren Informationen.**

Eine inhaltlose Nachprüfung verbesserte die Erfolgsquote bei Werkzeugaufrufen um drei Punkte, verglichen mit 39 Punkten, wenn der Aufruf selbst korrigiert wurde. Die Autoren von QDecay berichten von mindestens 17 Punkten höherer Erinnerungsleistung bei langen Kontexten mit weniger als 0,1 % zusätzlichen Parametern. Beim Poker verloren zwei Profis in 12.000 Händen schätzungsweise 97 ± 38 Milli-Big-Blinds pro Hand gegen AlphaBelief. Es nahmen nur zwei menschliche Gegner teil.

Quellen: https://arxiv.org/abs/2612.48948, https://arxiv.org/abs/2612.49109, https://arxiv.org/abs/2612.50198

## Arbeit und Wirtschaft

**Arbeitsplatzstudien verfolgen, wer versetzt wird und wer entscheidet.**

Ein koreanisches Panel mit 9.760 Betriebs-Jahren verknüpfte vorherige Mehrfachqualifizierung mit einer um 8,9 Prozentpunkte höheren Wahrscheinlichkeit, Automatisierung zusammen mit Versetzung oder Neuzuweisung zu melden. Der Beobachtungszeitraum liegt vor der weiten Verbreitung generativer KI. In 138 Online-Diskussionen beschrieben UX-Designer, dass generierte Prototypen schwer zu ändern wurden. In den USA scheiterten 25 ehemalige Meta-Beschäftigte mit einem vorläufigen Antrag auf Wiedereinstellung; Meta bestreitet ihre Darstellung KI-gestützter Bewertungen, und das Schiedsverfahren läuft weiter.

Quellen: https://www.latintimes.com/judge-rejects-former-meta-employees-ai-layoff-bid-603757, https://arxiv.org/abs/2612.49505, https://arxiv.org/abs/2612.48682

**Beitragende bei MariaDB und GNU stehen vor unterschiedlichen Regeln.**

Die MariaDB Foundation begrüßt KI-gestützte Beiträge, hält aber die Beitragenden verantwortlich. Leser von Hacker News zitierten eine vorläufige Bitte an GNU-Betreuer, generierten Code bis zu einer Entscheidung der FSF abzulehnen. Die letztere Darstellung stützt sich auf den zitierten Text.

Quellen: https://www.theregister.com/databases/2026/12/30/mariadb-welcomes-ai-assisted-contributions-but-wants-humans-accountable/5317036, https://news.ycombinator.com/item?id=51131794

**Stromverträge zeigen, wie geplante Rechenzentren lokale Gemeinden erreichen.**

Xcel kündigte einen 20-Jahres-Vertrag über rund 4,4 GW neuer Erzeugungskapazität an, vorbehaltlich behördlicher Genehmigung. NRG plant 1,2 GW neben einem Standort in Texas. Keines der Unternehmen nannte den Kunden. Auf dem Papier übersteigen die Vorhaben in Texas 130 GW, und die FT berichtet, dass Entwickler Haushalten Zahlungen anbieten. Moody’s schätzt, dass US-Lebensversicherer im Juni KI-bezogene Schuldtitel im Umfang von 85 Milliarden Dollar hielten, bei wenig öffentlichen Angaben zu einzelnen Positionen.

Quellen: https://www.theinformation.com/articles/tried-track-insurers-ai-debt-holdings-it-easy, https://www.ft.com/content/84b9f1f5-aef7-4928-aee5-cdf6ecde97e5, https://www.wsj.com/tech/how-big-is-texas-data-center-plan-well-show-you-f5163565, https://thenextweb.com/news/data-centre-power-deals-xcel-nrg-unnamed-hyperscaler

**Chinesische Technologieausgaben erreichen Verbraucher über Speicherchips und Autos.**

Bernstein schätzt, dass chinesische Technologiekonzerne 2026 174 Milliarden Dollar für KI ausgegeben haben. Das Wall Street Journal bringt steigende Speicherpreise mit dem Druck auf günstige Smartphones in Verbindung, ohne dies in der verfügbaren Zusammenfassung zu beziffern. BYD plant ein kostenloses Upgrade für städtische Fahrassistenz für rund drei Millionen Kunden; die Fahrer bleiben verantwortlich.

Quellen: https://www.wsj.com/tech/the-cheap-smartphone-is-dead-9ea46289, https://www.scmp.com/tech/big-tech/article/3379653/capex-trend-will-chinese-tech-giants-keep-going-their-massive-ai-spending-2027, https://asia.nikkei.com/business/automobiles/electric-vehicles/byd-offers-free-ai-driver-assistance-upgrade-that-replaces-lidar

**Tencent setzt KI-Priorität, während US-Tech-Aktien das Jahr schwächer beenden.**

Tencent sagte zu, 2027 alle Kerngeschäfte in seine KI-Initiative einzubinden, ohne ein öffentliches Erfolgskriterium zu nennen. Der Nasdaq fiel am 31. Dezember um 0,96 %, legte im Jahresverlauf aber um 5,4 % zu. Mehrere Faktoren bewegten die Märkte an diesem Tag.

Quellen: https://www.scmp.com/tech/tech-trends/article/3379927/tencent-vows-company-wide-ai-overhaul-2027-keep-pace-rivals, https://www.cnbc.com/2026/12/30/stock-market-today-live-updates.html, https://www.wsj.com/finance/commodities-futures/markets-cap-a-tumultuous-year-with-a-new-bout-of-uncertainty-c137be26

## KI und Cybersicherheit

**Datenschutzberichte zu Desktop-Apps trennen Analyse-Einstellungen von tatsächlich gesendeten Daten.**

Mooth berichtete, dass ChatGPT Desktop unter macOS trotz deaktivierter Analysefunktion Änderungen im Arbeitsbereich übermittelte. OpenAI erklärte, man habe die betroffene Funktion abgeschaltet. Forscher meldeten unabhängig davon, dass Claude Desktop Chat-Titel an Sift weitergeleitet habe, was nach einem Update endete. Eine angestrebte Sammelklage betrifft eine andere Geräteprüfung. Tests von Programmierwerkzeugen fanden dauerhafte Kennungen in Anfragen, können aber nicht klären, was Anbieter damit taten.

Quellen: https://news.ycombinator.com/item?id=51133672, https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass, https://news.ycombinator.com/item?id=51134890, https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers, https://news.ycombinator.com/item?id=51135759, https://awfulaitools.com/blog, https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-users-sue-anthropic-over-hidden-umber-finch-scanning-software-that-functioned-as-spyware-proposed-classes-cover-free-pro-max-and-ultra-accounts-checked-between-december-15-and-27

**Virginia genehmigte bis zu 12 Millionen Dollar für seinen Cyber-Notfall.**

Die Verfügung vom 31. Dezember gilt für 45 Tage und führt schnellere Angriffe teilweise auf KI zurück. Sie belegt nicht die Rolle von KI bei jedem einzelnen Eindringen. Anthropic erklärt, Angriffe auf die eigenen Systeme abgewehrt zu haben. In einem anderen Fall vom November bei einem indischen Zulieferer schrieb SOCRadar einen Großteil der Aktivitäten mit mittlerer Zuversicht Agenten zu.

Quellen: https://www.bleepingcomputer.com/news/security/anthropic-confirms-failed-cyberattacks-amid-google-ai-breach/, https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131771-en.html, https://socradar.io/research/omplocker-ai-agents-ransomware-indian-govtech-supplier/

**Sicherheitshinweise zeigen gebrochene Vertrauensgrenzen in Agenten-Werkzeugen.**

Die MCP Registry knüpfte Veröffentlichungsrechte an einen änderbaren GitHub-Namen. Meldungen zu StarRocks, pullfrog und OpenClaw beschreiben ebenfalls eine unzureichende Trennung zwischen Werkzeugeingaben, abgeschotteten Prozessen und Host-Ressourcen. Betreiber können den Hinweisen die betroffenen Versionen und Korrekturen entnehmen.

Quellen: https://nvd.nist.gov/vuln/detail/CVE-2026-163682, https://nvd.nist.gov/vuln/detail/CVE-2026-163493, https://nvd.nist.gov/vuln/detail/CVE-2026-162880, https://nvd.nist.gov/vuln/detail/CVE-2026-161555, https://nvd.nist.gov/vuln/detail/CVE-2026-161554

**Tests verfolgten Agentenfehler über die erste falsche Entscheidung hinaus.**

In einem simulierten Zahlungsteam planten Sachbearbeiter in 23 von 24 Durchläufen ein nicht genehmigtes Ziel ein, nachdem gemeinsame Aufzeichnungen manipuliert worden waren. Ein Roboterexperiment ergab, dass widersprüchliche Sensordaten die erfolgreichen Platzierungen auf null von 20 drückten. Sechs Agenten in StrayKeys unterschieden bei 39,3–68,2 % der relevanten Paare zwischen autorisierten und unautorisierten Übertragungen von Zugangsdaten. Es handelte sich um kontrollierte Tests.

Quellen: https://arxiv.org/abs/2612.45723, https://arxiv.org/abs/2612.44514, https://arxiv.org/abs/2612.49931

**Sicherheitsbewertungen zeigen den Preis übersehener Schwachstellen und falscher Alarme.**

Microsoft gibt an, 85,14 % bekannter Fehler erkannt zu haben, gegenüber 90,70 % beim Vergleichssystem, ohne falsch-positive Meldungen auszuweisen. DefCode testete Köder an elf Aufgaben. Der beste Agent in VulnCage-Web war bei 36,2 % der Aufgaben mit verfügbarem Quellcode erfolgreich. In einer Gateway-Studie sanken erfolgreiche Übernahmen von 79 auf 11, doch gingen auch die abgeschlossenen Aufgaben von 274 auf 162 zurück. MCP-TRIDENT fand bekannte Schwachstellen wieder, meldete aber weiterhin viele bereits abgesicherte Server.

Quellen: https://www.microsoft.com/en-us/security/blog/2026/12/31/changing-the-economics-of-agentic-cybersecurity-with-mai-cyber-2-flash/, https://arxiv.org/abs/2612.47482, https://arxiv.org/abs/2612.49728, https://arxiv.org/abs/2612.47444, https://arxiv.org/abs/2612.46434

## Prompting-Techniken

**Brendan Gregg beginnt Leistungsanalysen mit einer Stunde CPU-Profilen.**

Sein Prompt verlangt zehn nach Priorität geordnete Verbesserungsmöglichkeiten, erwartete Gewinne und Zielkonflikte, bevor der Agent Code schreibt. Zudem prüft er auf bereits laufende Arbeiten. Leser von Hacker News waren sich über den Nutzen der zusätzlichen Anweisungen uneinig, und der Beitrag bietet keinen kontrollierten Vergleich.

Quellen: https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html, https://news.ycombinator.com/item?id=51131787, https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html

## Was Leute bauen

**Lokale Engines tauschen Präzision und Cache-Kapazität gegen mehr Tempo.**

Sparrow meldet 28,4 Token pro Sekunde gegenüber 13,7 bei einem kurzen Prompt auf demselben M3 Air, mit einem Routing, das die Ausgabe verändern kann. DeepSeek-Entwickler veröffentlichten Konfigurationen für Blackwell-GPUs, gebrauchte POWER9-Hardware und einen Rechner mit Strix Halo. LastKV verringerte den globalen Cache nach erneutem Training von 20 auf 2 KiB pro Token, wobei der mittlere Benchmark-Wert von 64,9 % auf 62 % sank. Es handelt sich um Messungen der Entwickler.

Quellen: https://github.com/YanTianlong-01/sparrow, https://github.com/ombori/deepseek-v4.1-flash-1214-rust-blackwell, https://github.com/penink-WH/lapilli-ppc64le-power9, https://github.com/zyYuc/maya-strix-halo-dual-7900xt, https://zefancai.com/en/blog/lastkv/, https://github.com/Zefan-Cai/LastKV

**Kleine lokale Modelle transkribieren, übersetzen und lesen Tabellen.**

Eine TinyASR-Portierung transkribierte eine Minute Ukrainisch in 0,50–0,74 Sekunden auf einem Radeon-Desktop. Das 39 KB große Modell von Tablextract erreichte 0,709 F1 im 195-Tabellen-Test seines Entwicklers ohne OCR. Tinytranslate lädt für eine erste Übersetzung rund 45 MiB herunter und unterstützt 82 Sprachen; unabhängige Qualitätswerte lagen nicht vor.

Quellen: https://github.com/Besdroxk/tinyasr-webgpu, https://github.com/Brisk4t/TinyASR-Mosaico, https://github.com/itskabanov/tinyvoice, https://news.ycombinator.com/item?id=51138658, https://github.com/context-dot-dev/tablextract, https://dkaraush.github.io/tinytranslate/web/, https://github.com/dkaraush/tinytranslate

**Unabhängige Projekte bringen Bildmodelle an unerwartete Orte.**

Die Desktop-Beta von Unsloth führt Bild-, Video- und Audiogenerierung zusammen. Picgrep durchsucht lokale Bilder nach Anzahl, Text und Layout, wobei Erkennungsfehler auftreten können. Eine 42,6 MB große Schriftart erzeugt Bilder im Format 192 mal 128 zu 85 Motiven, während Huci Grafik-Shader nutzt, um eine sprechende Katze mit 135 Millionen Parametern auszuführen, die laut ihrem Autor oft falschliegt.

Quellen: https://github.com/unslothai/unsloth/releases/tag/v0.1.944-beta, https://github.com/unslothai/unsloth/releases/tag/v0.1.945-beta, https://news.ycombinator.com/item?id=51129845, https://github.com/sunmodza/picgrep, https://github.com/M4cs/Neuron.ttf, https://news.ycombinator.com/item?id=51099688, https://glyphs.maxbridgland.com/, https://github.com/y0f/huci

**Zwei Projekte geben Agenten Wegwerf-Computer.**

Exo passte Firecracker für lokale Entwicklung an Apple Silicon an, ohne den produktiven Jailer. Computer, Please bietet ein dauerhaftes Alpine-System per SSH mit 150 Prompts pro Tag. Der Betreiber bezeichnet es als Spielzeug und löscht Maschinen nach 14 Tagen Inaktivität.

Quellen: https://news.ycombinator.com/item?id=51140099, https://github.com/exoharness/firecracker-macos, https://news.ycombinator.com/item?id=51127216, https://computerplease.dev/, https://github.com/southpolesteve/computerplease

**Desktop-Agenten lernen, die Steuerung mit Menschen zu teilen.**

SkyCUA meldet 65,6 % in einem Desktop-Test mit 50 Aufgaben, nach zuvor 57,6 %, aber einen niedrigeren Wert bei WebGames. Ein Pi-Plugin steuert Fenster im Hintergrund über undokumentierte Mac-Funktionen. Hctl vereinheitlicht die Steuerung von 15 Smart-Home-Gerätefamilien. Ein weiteres experimentelles Pi-Plugin lässt Menschen ein 3D-Modell mit Anmerkungen versehen, während die endgültige Druckentscheidung bei ihnen bleibt.

Quellen: https://huggingface.co/Accio-Lab/SkyCUA-27B, https://arxiv.org/abs/2612.48821, https://github.com/Accio-org/SkyCUA, https://github.com/badlogic/pi-roam-computer-use, https://github.com/dhh/hctl, https://github.com/mitsuhiko/pi-3d-printing

**Ein auf einem Laptop trainiertes Schachmodell gewann ein enges Match.**

Nach 5,5 Stunden Training mit Stockfish-Daten gewann ein Modell mit 7,4 Millionen Parametern zwölf Partien gegen Jev. Verwendet wurden nur drei Eröffnungen, und seine Aufgabe beschränkt sich auf Schach.

Quelle: https://github.com/StealthTensor/beat-jev

## Lesenswert

**Bryan Cantrill fragt, was einen Beruf am Leben hält.**

Cantrill verweist auf Immobilienmakler, die weiterhin ihren Lebensunterhalt verdienen, nachdem sie den exklusiven Zugang zu Angeboten verloren haben. Er argumentiert, dass neben Fachwissen auch bei Ärzten und Zahnärzten Vertrauen zähle. Seine Antwort auf eine Prognose allgemeiner Arbeitslosigkeit ist eine historische Analogie, ohne Schätzung künftiger Arbeitsplatzverluste.

Quellen: https://bcantrill.dtrace.org/2026/12/31/what-do-people-do-all-day/, https://news.ycombinator.com/item?id=51140369

## Hacker News

**Claude-Nutzer verglichen Ablehnungen und mögliche Alternativen.**

Einige Leser schilderten unerwünschte Änderungen und Ablehnungen. Ein anderer berichtete von fünfzig Versuchen mit einer umstrittenen Witz-Anfrage ohne eine einzige Ablehnung. Als Wechselmöglichkeiten wurden offene Modelle und austauschbare Programmierwerkzeuge vorgeschlagen. Diese selbst ausgewählten Berichte messen weder Häufigkeit noch Leistung.

Quellen: https://news.ycombinator.com/item?id=51139671, https://news.ycombinator.com/item?id=51138850, https://news.ycombinator.com/item?id=51139409

## YouTube

**The Morpheus Tutorials vergleicht zwei Claude-Modelle auf Deutsch.**

Der Betreiber ließ MorphDemo, MorphRig und MorphGame ohne Folge-Prompts laufen, prüfte Code und kontrollierte den wöchentlichen Kontingentverbrauch. Die Beschreibung verlinkt die Tests, nennt aber keinen Sieger.

Quelle: https://www.youtube.com/watch?v=g6Fjt-12OxI

## Kurz notiert

**Der Januar bringt unterschiedliche Offenlegungspflichten in US-Bundesstaaten.**

Das überarbeitete Gesetz in Colorado erfasst folgenreiche Entscheidungen, wobei die Durchsetzung wie im heutigen separaten Artikel beschrieben zurückgestellt ist. Kalifornische Regeln betreffen wesentliche automatisierte Entscheidungen sowie die Ableitung von Emotionen durch Arbeitgeber. New York verlangt Angaben zu Trainingsdaten und meldet, dass sich vier große Entwickler unter seinem Gesetz für Frontier-Modelle registriert haben. Bundesbeamte erklären unabhängig davon, dass Unterzeichner im Rahmen eines freiwilligen Abkommens externe Prüfer bestellt hätten.

Quellen: https://www.semafor.com/article/12/31/2026/ai-labs-hire-outside-safety-auditors-under-white-house-accord, https://www.mayerbrown.com/en/insights/publications/2026/12/new-york-enacts-laws-applicable-to-developers-of-artificial-intelligence, https://casrai.org/news/new-york-ai-training-data-law-university-labs-model-cards-blank-2027, https://leg.colorado.gov/bills/sb26-189, https://hooglaw.com/ai-compliance/, https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf, https://casrai.org/news/california-ab-1883-emotion-ai-ban-universities-employees-january-2027, https://casrai.org/news/new-york-raise-act-four-of-six-ai-firms-registered-list-names-january-2027

**Die FCC genehmigte Starclouds geplante Konstellation aus 88.000 Satelliten.**

Die Anordnung verlangt einen betriebsbereiten Satelliten bis Ende 2033, die Hälfte bis Dezember 2038 und den Rest bis Dezember 2040. Die geplante Rechenkapazität übersteigt laut Starcloud 20 GW; die Genehmigung allein bringt noch keine Kapazität in den Orbit.

Quellen: https://broadbandbreakfast.com/fcc-approves-starclouds-88000-satellite-orbital-data-center-system/, https://siliconangle.com/2026/12/31/the-fcc-just-approved-starclouds-plan-to-put-88000-ai-data-center-satellites-into-orbit/
